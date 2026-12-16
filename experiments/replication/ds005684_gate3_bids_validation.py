#!/usr/bin/env python3
"""Execute ds005684 Gate 3 against a fully staged BIDS dataset.

This tool intentionally refuses annex pointers/missing payloads. It does not
download data, alter the source tree, or claim a PASS from metadata alone.
Requires: nibabel, pandas, and the pinned official bids-validator executable.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, os, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

EXPECTED_RUNS = 140
ENTITY_RE = re.compile(r"^(sub-[^_]+)_ses-([^_]+)_task-([^_]+)_run-([^_]+)_bold\.nii\.gz$")

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bids-root", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--expected-count", type=int, default=EXPECTED_RUNS)
    ap.add_argument("--validator-version", required=True,
                    help="Pinned official BIDS Validator version expected by this run")
    args = ap.parse_args()
    root = args.bids_root.resolve()
    out = args.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    report = {"gate": 3, "status": "BLOCKED", "started_at": started,
              "bids_root": str(root), "expected_runs": args.expected_count,
              "checks": {}, "errors": [], "warnings": []}

    if not (root / "dataset_description.json").is_file():
        report["errors"].append("dataset_description.json missing; root is not a BIDS dataset")
        return finish(report, out, 2)
    if not (root / "participants.tsv").is_file():
        report["errors"].append("participants.tsv missing")
    bolds = sorted(root.glob("sub-*/ses-*/func/*_bold.nii.gz"))
    if len(bolds) != args.expected_count:
        report["errors"].append(f"Expected {args.expected_count} BOLD files, found {len(bolds)}")

    try:
        import nibabel as nib
        import pandas as pd
    except Exception as e:
        report["errors"].append(f"Required Python dependency unavailable: {e}")
        return finish(report, out, 2)

    rows, seen = [], set()
    for nii_path in bolds:
        name = nii_path.name
        m = ENTITY_RE.match(name)
        row = {"bold": str(nii_path.relative_to(root)), "exists": nii_path.is_file()}
        if not m:
            row.update(status="ERROR", error="Unexpected BOLD filename/entity pattern")
            rows.append(row); report["errors"].append(row["error"] + ": " + name); continue
        sub, ses, task, run = m.groups()
        key = (sub, ses, task, run)
        row.update(subject=sub, session=ses, task=task, run=run)
        if key in seen:
            row.update(status="ERROR", error="Duplicate BIDS entity key")
            report["errors"].append(f"Duplicate entity key: {key}")
            rows.append(row); continue
        seen.add(key)
        stem = name[:-len("_bold.nii.gz")]
        func_dir = nii_path.parent
        events = func_dir / f"{stem}_events.tsv"
        sidecar = func_dir / f"{stem}_bold.json"
        row.update(events=str(events.relative_to(root)), events_exists=events.is_file(),
                   sidecar=str(sidecar.relative_to(root)), sidecar_exists=sidecar.is_file())
        try:
            img = nib.load(str(nii_path))
            hdr = img.header
            shape = list(img.shape)
            zooms = list(hdr.get_zooms())
            affine = img.affine.tolist()
            row.update(nifti_readable=True, shape=shape, zooms=zooms,
                       affine=affine, datatype=str(hdr.get_data_dtype()),
                       nifti_sha256=sha256(nii_path), nifti_bytes=nii_path.stat().st_size)
            if len(shape) != 4:
                row["error"] = f"Expected 4D BOLD, got shape {shape}"
            tr_header = float(zooms[3]) if len(zooms) > 3 else None
            units = hdr.get_xyzt_units()[1]
            tr_seconds = tr_header
            if units == "msec" and tr_header is not None: tr_seconds = tr_header / 1000.0
            elif units == "usec" and tr_header is not None: tr_seconds = tr_header / 1e6
            row.update(tr_header=tr_header, temporal_unit=units, tr_seconds=tr_seconds)
        except Exception as e:
            row.update(nifti_readable=False, error=f"NIfTI read failed: {e}")
        try:
            meta = json.loads(sidecar.read_text()) if sidecar.is_file() else {}
            row["json_repetition_time"] = meta.get("RepetitionTime")
            row["json_task_name"] = meta.get("TaskName")
            if not sidecar.is_file(): row["error"] = "Missing BOLD JSON sidecar"
            elif meta.get("RepetitionTime") is None: row["error"] = "JSON RepetitionTime missing"
            elif row.get("tr_seconds") is not None and abs(float(meta["RepetitionTime"]) - row["tr_seconds"]) > 1e-4:
                row["error"] = "NIfTI temporal spacing disagrees with JSON RepetitionTime"
        except Exception as e:
            row["error"] = f"JSON sidecar invalid: {e}"
        try:
            if not events.is_file():
                row["events_rows"] = None
                row["error"] = "Missing events TSV"
            else:
                df = pd.read_csv(events, sep="\t")
                row["events_rows"] = int(len(df))
                required = {"onset", "duration"}
                missing = sorted(required - set(df.columns))
                if missing: row["error"] = f"Events columns missing: {missing}"
                else:
                    onset = pd.to_numeric(df["onset"], errors="coerce")
                    duration = pd.to_numeric(df["duration"], errors="coerce")
                    if onset.isna().any() or duration.isna().any():
                        row["error"] = "Non-numeric/NaN event onset or duration"
                    elif (onset < 0).any() or (duration < 0).any():
                        row["error"] = "Negative event onset or duration"
                    elif row.get("tr_seconds") and len(row.get("shape", [])) == 4:
                        scan_s = row["shape"][3] * row["tr_seconds"]
                        if ((onset + duration) > scan_s + row["tr_seconds"]).any():
                            row["error"] = "Event extends beyond scan duration tolerance"
        except Exception as e:
            row["error"] = f"Events TSV parse failed: {e}"
        row["status"] = "PASS" if not row.get("error") and row.get("nifti_readable") else "ERROR"
        if row["status"] == "ERROR": report["errors"].append(f"{key}: {row.get('error','validation failure')}")
        rows.append(row)

    # Run official validator. Version is checked explicitly; no unpinned fallback.
    try:
        ver = subprocess.run(["bids-validator", "--version"], text=True,
                             capture_output=True, check=True)
        version_text = (ver.stdout + ver.stderr).strip()
        if args.validator_version not in version_text:
            report["errors"].append(f"Validator version mismatch: expected {args.validator_version}, got {version_text}")
        val = subprocess.run(["bids-validator", "--json", str(root)],
                             text=True, capture_output=True)
        (out / "bids-validator-stdout.txt").write_text(val.stdout)
        (out / "bids-validator-stderr.txt").write_text(val.stderr)
        (out / "bids-validator-version.txt").write_text(version_text + "\n")
        report["checks"]["validator"] = {"version": version_text, "exit_code": val.returncode}
        try:
            validator_json = json.loads(val.stdout)
            (out / "bids-validator-report.json").write_text(json.dumps(validator_json, indent=2))
            issues = validator_json.get("issues", {})
            report["checks"]["validator"]["issues"] = issues
            if issues.get("errors"): report["errors"].append(f"BIDS Validator reported {len(issues['errors'])} errors")
            if issues.get("warnings"): report["warnings"].append(f"BIDS Validator reported {len(issues['warnings'])} warnings; adjudication required")
        except Exception as e:
            report["errors"].append(f"Could not parse validator JSON stdout: {e}")
    except Exception as e:
        report["errors"].append(f"Official bids-validator unavailable or failed: {e}")

    with (out / "run-pairing-audit.csv").open("w", newline="") as f:
        fields = sorted({k for r in rows for k in r})
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    report["checks"]["run_pairing"] = {"bold_count": len(bolds), "unique_entity_keys": len(seen),
                                       "rows": len(rows), "run_errors": sum(r.get("status") != "PASS" for r in rows)}
    report["checks"]["dataset_description"] = json.loads((root / "dataset_description.json").read_text())
    report["completed_at"] = datetime.now(timezone.utc).isoformat()
    if not report["errors"] and not report["warnings"] and len(rows) == args.expected_count and all(r.get("status") == "PASS" for r in rows):
        report["status"] = "PASS"
    elif report["errors"]: report["status"] = "FAIL"
    else: report["status"] = "PARTIAL"
    return finish(report, out, 0 if report["status"] == "PASS" else 1)

def finish(report, out, code):
    report["artifact_sha256"] = {}
    for p in sorted(out.glob("*")):
        if p.is_file() and p.name not in {"gate3-report.json", "gate3-report.md"}:
            report["artifact_sha256"][p.name] = sha256(p)
    (out / "gate3-report.json").write_text(json.dumps(report, indent=2))
    md = ["# ds005684 Gate 3 execution report", "", f"**Status: {report['status']}**", "",
          f"- BIDS root: `{report.get('bids_root','')}`",
          f"- Expected runs: {report.get('expected_runs')}",
          f"- Errors: {len(report.get('errors',[]))}",
          f"- Warnings: {len(report.get('warnings',[]))}", "",
          "## Errors"] + [f"- {x}" for x in report.get("errors",[])] + ["", "## Warnings"] + [f"- {x}" for x in report.get("warnings",[])]
    (out / "gate3-report.md").write_text("\n".join(md) + "\n")
    print(json.dumps({"status": report["status"], "errors": len(report.get("errors",[])),
                      "warnings": len(report.get("warnings",[])), "out_dir": str(out)}, indent=2))
    return code

if __name__ == "__main__":
    raise SystemExit(main())
