#!/usr/bin/env python3
"""Probe exact annex object URLs for the four ds005684 source-code payloads.

Downloads only these small, pinned code objects. Every successful response is
checked against the SHA256E digest encoded in its annex key. No credentials,
dataset-wide downloads, or NIfTI payloads are used.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import urllib.error
import urllib.request

BASE = "https://s3.amazonaws.com/openneuro.org/ds005684"
OBJECTS = [
    {
        "path": "code/fmri_analysis/job_preprocess_ColSim_verXXXX.m",
        "shard": "Pz/zv",
        "key": "SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m",
        "size": 13264,
        "sha256": "a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c",
    },
    {
        "path": "code/fmri_analysis/set_general_info_ColSim.m",
        "shard": "vV/Fj",
        "key": "SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m",
        "size": 4954,
        "sha256": "79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c",
    },
    {
        "path": "code/task/task_0212_block1_CB1.sce",
        "shard": "vW/m3",
        "key": "SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce",
        "size": 31631,
        "sha256": "b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f",
    },
    {
        "path": "code/task/task_0212_block1_CB2.sce",
        "shard": "5q/w8",
        "key": "SHA256E-s31636--e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0.sce",
        "size": 31636,
        "sha256": "e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0",
    },
]

def object_url(item: dict) -> str:
    # Use exact object shards from symlink targets in the pinned upstream tree.
    return BASE + "/" + item["shard"] + "/" + item["key"] + "/" + item["key"]

def main() -> int:
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "annex-probe-output")
    out.mkdir(parents=True, exist_ok=True)
    results = []
    for item in OBJECTS:
        url = object_url(item)
        record = {**item, "url": url, "status": "NOT_ACQUIRED"}
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "ds005684-annex-probe/1.0"})
            with urllib.request.urlopen(request, timeout=30) as response:
                data = response.read(item["size"] + 1)
                record["http_status"] = response.status
                record["content_type"] = response.headers.get("Content-Type")
            actual_size = len(data)
            actual_hash = hashlib.sha256(data).hexdigest()
            record["actual_size"] = actual_size
            record["actual_sha256"] = actual_hash
            if actual_size == item["size"] and actual_hash == item["sha256"]:
                target = out / pathlib.Path(item["path"]).name
                target.write_bytes(data)
                record["status"] = "ACQUIRED_AND_HASH_VERIFIED"
                record["output_file"] = str(target)
            else:
                record["status"] = "RESPONSE_RECEIVED_BUT_HASH_OR_SIZE_MISMATCH"
        except urllib.error.HTTPError as exc:
            record["http_status"] = exc.code
            record["error"] = str(exc)
        except Exception as exc:
            record["error"] = f"{type(exc).__name__}: {exc}"
        results.append(record)
        print(json.dumps(record, sort_keys=True))
    summary = {
        "dataset_commit": "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0",
        "source": "git-annex branch remote.log S3-PUBLIC endpoint",
        "attempted_objects": len(results),
        "verified_objects": sum(x["status"] == "ACQUIRED_AND_HASH_VERIFIED" for x in results),
        "results": results,
    }
    (out / "annex-probe-report.json").write_text(json.dumps(summary, indent=2) + "\n")
    return 0 if summary["verified_objects"] == len(results) else 2

if __name__ == "__main__":
    raise SystemExit(main())
