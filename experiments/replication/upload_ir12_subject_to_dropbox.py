#!/usr/bin/env python3
"""Stream a subject's retained IR1.2 derivatives to Dropbox as one tar archive.

The archive is built as a streaming tar (no second multi-GB local copy). Dropbox
upload sessions receive fixed-size chunks. The script never prints the access
token and verifies the returned Dropbox file size against the streamed byte
count. Prefer DROPBOX_APP_KEY, DROPBOX_APP_SECRET, and DROPBOX_REFRESH_TOKEN as
secure CI secrets. A short-lived DROPBOX_ACCESS_TOKEN is supported only as a
temporary fallback.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import tarfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://content.dropboxapi.com/2"
RPC_API = "https://api.dropboxapi.com/2"
CHUNK_SIZE = 8 * 1024 * 1024


def get_dropbox_access_token() -> str:
    """Return a fresh Dropbox access token, refreshing with offline OAuth credentials."""
    app_key = os.environ.get("DROPBOX_APP_KEY")
    app_secret = os.environ.get("DROPBOX_APP_SECRET")
    refresh_token = os.environ.get("DROPBOX_REFRESH_TOKEN")
    if app_key and app_secret and refresh_token:
        credentials = base64.b64encode(f"{app_key}:{app_secret}".encode()).decode()
        body = urllib.parse.urlencode({
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        }).encode()
        request = urllib.request.Request(
            "https://api.dropbox.com/oauth2/token",
            data=body,
            headers={
                "Authorization": f"Basic {credentials}",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:1000]
            raise RuntimeError(
                f"Dropbox OAuth refresh failed ({exc.code}); verify the app key, "
                f"app secret, refresh token, and offline access configuration: {detail}"
            ) from exc
        token = payload.get("access_token")
        if not token:
            raise RuntimeError("Dropbox OAuth refresh response did not contain an access_token")
        return token

    # Compatibility fallback for a manually supplied short-lived token.
    token = os.environ.get("DROPBOX_ACCESS_TOKEN")
    if token:
        return token
    raise RuntimeError(
        "Configure DROPBOX_APP_KEY, DROPBOX_APP_SECRET, and DROPBOX_REFRESH_TOKEN "
        "as GitHub Actions secrets (preferred), or temporarily set DROPBOX_ACCESS_TOKEN"
    )


def api_post(endpoint: str, data: bytes, token: str, arg: dict | None = None) -> dict:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/octet-stream",
    }
    if arg is not None:
        headers["Dropbox-API-Arg"] = json.dumps(arg, separators=(",", ":"))
    req = urllib.request.Request(f"{API}/{endpoint}", data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            payload = response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:2000]
        raise RuntimeError(f"Dropbox API {endpoint} failed ({exc.code}): {detail}") from exc
    return json.loads(payload) if payload else {}


def ensure_dropbox_folder(token: str, path: str) -> None:
    """Create the subject folder; accept only the exact existing-folder conflict."""
    payload = json.dumps({"path": path, "autorename": False}, separators=(",", ":")).encode()
    request = urllib.request.Request(
        f"{RPC_API}/files/create_folder_v2",
        data=payload,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60):
            return
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        # Dropbox reports an existing folder as a structured path/conflict/folder.
        # Do not suppress file conflicts, permission errors, or other failures.
        try:
            error = json.loads(detail).get("error", {})
            path_error = error.get("path", {})
            if exc.code == 409 and path_error.get(".tag") == "conflict" and path_error.get("conflict", {}).get(".tag") == "folder":
                return
        except (ValueError, AttributeError):
            pass
        raise RuntimeError(f"Dropbox folder creation failed ({exc.code}): {detail[:1000]}") from exc


class DropboxTarStream:
    """File-like tar sink that streams chunks into one Dropbox upload session."""
    def __init__(self, token: str, destination: str):
        self.token = token
        self.destination = destination
        self.buffer = bytearray()
        self.session_id: str | None = None
        self.offset = 0
        self.total = 0
        self.archive_hash = hashlib.sha256()
        self.result: dict | None = None

    def write(self, data: bytes) -> int:
        if not data:
            return 0
        raw = bytes(data)
        self.archive_hash.update(raw)
        self.total += len(raw)
        self.buffer.extend(raw)
        while len(self.buffer) >= CHUNK_SIZE:
            chunk = bytes(self.buffer[:CHUNK_SIZE])
            del self.buffer[:CHUNK_SIZE]
            self._send_nonfinal(chunk)
        return len(raw)

    def _send_nonfinal(self, chunk: bytes) -> None:
        if self.session_id is None:
            result = api_post("files/upload_session/start", chunk, self.token, {"close": False})
            self.session_id = result["session_id"]
        else:
            api_post(
                "files/upload_session/append_v2",
                chunk,
                self.token,
                {"cursor": {"session_id": self.session_id, "offset": self.offset}, "close": False},
            )
        self.offset += len(chunk)

    def finish(self) -> dict:
        if self.session_id is None:
            # Small archive: the tar stream never filled a full chunk.
            self._send_nonfinal(bytes(self.buffer))
            self.buffer.clear()
        if self.session_id is None:
            raise RuntimeError("No Dropbox upload session was created")
        result = api_post(
            "files/upload_session/finish",
            bytes(self.buffer),
            self.token,
            {
                "cursor": {"session_id": self.session_id, "offset": self.offset},
                "commit": {
                    "path": self.destination,
                    "mode": "add",
                    "autorename": False,
                    "mute": True,
                    "strict_conflict": True,
                },
            },
        )
        self.offset += len(self.buffer)
        self.buffer.clear()
        self.result = result
        return result



def verify_dropbox_download(token: str, path: str, expected_size: int, expected_sha256: str) -> dict:
    """Download the committed archive and verify byte count and SHA-256."""
    request = urllib.request.Request(
        f"{API}/files/download",
        data=b"",
        headers={
            "Authorization": f"Bearer {token}",
            "Dropbox-API-Arg": json.dumps({"path": path}, separators=(",", ":")),
        },
        method="POST",
    )
    digest = hashlib.sha256()
    total = 0
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            while True:
                block = response.read(4 * 1024 * 1024)
                if not block:
                    break
                digest.update(block)
                total += len(block)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:2000]
        raise RuntimeError(f"Dropbox download verification failed ({exc.code}): {detail}") from exc
    actual_hash = digest.hexdigest()
    if total != expected_size:
        raise RuntimeError(f"Dropbox retrieval size mismatch: downloaded {total}, expected {expected_size}")
    if actual_hash != expected_sha256:
        raise RuntimeError(f"Dropbox retrieval SHA-256 mismatch: downloaded {actual_hash}, expected {expected_sha256}")
    return {"downloaded_bytes": total, "downloaded_sha256": actual_hash, "byte_for_byte_verified": True}

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def collect_files(work: Path) -> list[Path]:
    files: list[Path] = []
    for run in range(1, 5):
        run_dir = work / "EPIs" / str(run)
        files.extend(sorted(run_dir.glob("swar*.nii")))
        files.extend(sorted(run_dir.glob("rp_*.txt")))
    files.extend(p for p in [
        work / "3D" / "wBrainmask.nii",
        work / "input-manifest.json",
        work / "preprocessing-qc.json",
        work / "spm-preprocessing.log",
    ] if p.is_file())
    design_dir = work / "design-with-motion"
    if design_dir.is_dir():
        files.extend(sorted(p for p in design_dir.rglob("*") if p.is_file()))
    unique = sorted(set(p.resolve() for p in files))
    if not unique:
        raise RuntimeError(f"No expected derivative/evidence files found under {work}")
    for path in unique:
        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError(f"Missing or empty archive input: {path}")
    for run in range(1, 5):
        names = [p.name for p in unique if p.parent == (work / "EPIs" / str(run)).resolve() and p.name.startswith("swar")]
        expected = [f"swar{v:04d}.nii" for v in range(31, 863)]
        if names != expected:
            raise RuntimeError(f"Run {run}: expected 832 exact smoothed files, found {len(names)}")
    return unique


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--work-root", type=Path, required=True)
    parser.add_argument("--subject", required=True, help="Two-digit BIDS subject label")
    parser.add_argument("--destination-root", default="/IR1.2-ds005684")
    args = parser.parse_args()
    if len(args.subject) != 2 or not args.subject.isdigit():
        parser.error("--subject must be a two-digit label")
    token = get_dropbox_access_token()
    work = args.work_root.resolve()
    files = collect_files(work)
    manifest = {
        "subject": f"sub-{args.subject}",
        "archive_format": "tar (streamed; uncompressed)",
        "files": [
            {
                "path": str(path.relative_to(work)),
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
            for path in files
        ],
        "file_count": len(files),
        "smoothed_bold_volumes_expected": 4 * 832,
        "outcome_blind": True,
        "note": "Manifest hashes cover every included input file; archive hash is reported after upload.",
    }
    manifest_path = work / "dropbox-upload-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    files.append(manifest_path)

    subject_folder = f"{args.destination_root.rstrip('/')}/sub-{args.subject}"
    ensure_dropbox_folder(token, subject_folder)
    destination = f"{subject_folder}/sub-{args.subject}-ir12-derivatives.tar"
    sink = DropboxTarStream(token, destination)
    with tarfile.open(fileobj=sink, mode="w|") as archive:
        for path in files:
            archive.add(path, arcname=str(path.relative_to(work)), recursive=False)
    result = sink.finish()
    expected_size = sink.total
    actual_size = result.get("size")
    if actual_size is not None and int(actual_size) != expected_size:
        raise RuntimeError(f"Dropbox size mismatch: uploaded {actual_size}, streamed {expected_size}")
    retrieval = verify_dropbox_download(token, result.get("path_lower", destination), expected_size, sink.archive_hash.hexdigest())
    print(json.dumps({
        "status": "uploaded_and_retrieved_verified",
        "destination": result.get("path_display", destination),
        "file_id": result.get("id"),
        "archive_bytes": expected_size,
        "archive_sha256": sink.archive_hash.hexdigest(),
        "manifest_file_count": len(files),
        "dropbox_size_verified": actual_size is None or int(actual_size) == expected_size,
        "retrieval_verification": retrieval,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
