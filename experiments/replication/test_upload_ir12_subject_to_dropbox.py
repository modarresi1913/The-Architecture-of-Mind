import hashlib
from pathlib import Path

import upload_ir12_subject_to_dropbox as uploader


def test_streaming_sink_uses_session_and_preserves_offsets(monkeypatch):
    calls = []

    def fake_api(endpoint, data, token, arg=None):
        calls.append((endpoint, bytes(data), arg))
        if endpoint.endswith("/start"):
            return {"session_id": "session-1"}
        if endpoint.endswith("/finish"):
            return {"id": "id:archive", "size": sum(len(x[1]) for x in calls)}
        return {}

    monkeypatch.setattr(uploader, "api_post", fake_api)
    monkeypatch.setattr(uploader, "CHUNK_SIZE", 4)
    sink = uploader.DropboxTarStream("not-a-real-token", "/IR1.2-ds005684/sub-03/archive.tar")
    sink.write(b"abc")
    sink.write(b"defgh")
    result = sink.finish()

    assert result["id"] == "id:archive"
    assert [c[0] for c in calls] == [
        "files/upload_session/start",
        "files/upload_session/append_v2",
        "files/upload_session/finish",
    ]
    assert calls[0][1] == b"abcd"
    assert calls[1][1] == b"efgh"
    assert calls[1][2]["cursor"]["offset"] == 4
    assert calls[2][1] == b""
    assert calls[2][2]["cursor"]["offset"] == 8
    assert sink.total == 8
    assert sink.archive_hash.hexdigest() == hashlib.sha256(b"abcdefgh").hexdigest()


def test_small_stream_finishes_with_single_session(monkeypatch):
    calls = []

    def fake_api(endpoint, data, token, arg=None):
        calls.append((endpoint, bytes(data), arg))
        if endpoint.endswith("/start"):
            return {"session_id": "small-session"}
        if endpoint.endswith("/finish"):
            return {"id": "id:small", "size": 3}
        return {}

    monkeypatch.setattr(uploader, "api_post", fake_api)
    monkeypatch.setattr(uploader, "CHUNK_SIZE", 8)
    sink = uploader.DropboxTarStream("fake", "/small.tar")
    sink.write(b"xyz")
    result = sink.finish()

    assert result["id"] == "id:small"
    assert [c[0] for c in calls] == [
        "files/upload_session/start",
        "files/upload_session/finish",
    ]
    assert calls[0][1] == b"xyz"
    assert calls[1][1] == b""


def test_sha256_file(tmp_path: Path):
    path = tmp_path / "sample.bin"
    path.write_bytes(b"payload")
    assert uploader.sha256_file(path) == hashlib.sha256(b"payload").hexdigest()

def test_ensure_folder_accepts_only_existing_folder_conflict(monkeypatch):
    class Response:
        def __enter__(self): return self
        def __exit__(self, *args): return False
    def conflict_folder(request, timeout=60):
        import urllib.error
        payload = b'{"error":{".tag":"path","path":{".tag":"conflict","conflict":{".tag":"folder"}}}}'
        raise urllib.error.HTTPError(request.full_url, 409, "conflict", {}, __import__("io").BytesIO(payload))
    monkeypatch.setattr(uploader.urllib.request, "urlopen", conflict_folder)
    uploader.ensure_dropbox_folder("fake-token", "/IR1.2-ds005684/sub-03")


def test_ensure_folder_does_not_suppress_file_conflict(monkeypatch):
    import io
    import urllib.error
    def conflict_file(request, timeout=60):
        payload = b'{"error":{".tag":"path","path":{".tag":"conflict","conflict":{".tag":"file"}}}}'
        raise urllib.error.HTTPError(request.full_url, 409, "conflict", {}, io.BytesIO(payload))
    monkeypatch.setattr(uploader.urllib.request, "urlopen", conflict_file)
    import pytest
    with pytest.raises(RuntimeError, match="folder creation failed"):
        uploader.ensure_dropbox_folder("fake-token", "/IR1.2-ds005684/sub-03")

def test_verify_dropbox_download_checks_size_and_sha256(monkeypatch):
    import hashlib
    import io

    class FakeResponse:
        def __init__(self, payload):
            self.payload = io.BytesIO(payload)
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def read(self, size=-1): return self.payload.read(size)

    monkeypatch.setattr(
        uploader.urllib.request,
        "urlopen",
        lambda request, timeout=300: FakeResponse(b"archive-bytes"),
    )
    expected = hashlib.sha256(b"archive-bytes").hexdigest()
    result = uploader.verify_dropbox_download(
        "fake-token", "/IR1.2-ds005684/sub-03/archive.tar", 13, expected
    )
    assert result["downloaded_bytes"] == 13
    assert result["downloaded_sha256"] == expected
    assert result["byte_for_byte_verified"] is True


def test_verify_dropbox_download_rejects_hash_mismatch(monkeypatch):
    import io
    import pytest

    class FakeResponse:
        def __init__(self):
            self.payload = io.BytesIO(b"archive-bytes")
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def read(self, size=-1): return self.payload.read(size)

    monkeypatch.setattr(
        uploader.urllib.request,
        "urlopen",
        lambda request, timeout=300: FakeResponse(),
    )
    with pytest.raises(RuntimeError, match="SHA-256 mismatch"):
        uploader.verify_dropbox_download(
            "fake-token", "/archive.tar", 13, "0" * 64
        )



def test_get_dropbox_access_token_uses_refresh_credentials(monkeypatch):
    import io
    import json

    captured = {}
    class FakeResponse:
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def read(self): return json.dumps({"access_token": "fresh-token"}).encode()

    def fake_urlopen(request, timeout=60):
        captured["url"] = request.full_url
        captured["headers"] = request.headers
        captured["body"] = request.data.decode()
        return FakeResponse()

    monkeypatch.setattr(uploader.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setenv("DROPBOX_APP_KEY", "test-app-key")
    monkeypatch.setenv("DROPBOX_APP_SECRET", "test-app-secret")
    monkeypatch.setenv("DROPBOX_REFRESH_TOKEN", "test-refresh-token")
    monkeypatch.setenv("DROPBOX_ACCESS_TOKEN", "expired-token")

    assert uploader.get_dropbox_access_token() == "fresh-token"
    assert captured["url"] == "https://api.dropbox.com/oauth2/token"
    assert "grant_type=refresh_token" in captured["body"]
    assert "refresh_token=test-refresh-token" in captured["body"]
    assert captured["headers"]["Authorization"].startswith("Basic ")


def test_get_dropbox_access_token_falls_back_to_access_token(monkeypatch):
    monkeypatch.delenv("DROPBOX_APP_KEY", raising=False)
    monkeypatch.delenv("DROPBOX_APP_SECRET", raising=False)
    monkeypatch.delenv("DROPBOX_REFRESH_TOKEN", raising=False)
    monkeypatch.setenv("DROPBOX_ACCESS_TOKEN", "temporary-token")
    assert uploader.get_dropbox_access_token() == "temporary-token"
