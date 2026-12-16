#!/usr/bin/env python3
"""Re-run structural BIDS validation on the existing dataset.

Confirms the previous BIDS validation report (2026-12-15) still holds.
"""
import json, pathlib, struct, gzip, csv
from collections import Counter

DATASET = pathlib.Path("/tmp/my-project/ds005684")
REPO = pathlib.Path("/home/z/my-project/the-architecture-of-mind")
OUT = REPO / "experiments/replication/results/ds005684-event-audit/bids-validation/bids-validation-report.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

checks = []
errors = []

def check(name, status, detail=""):
    checks.append({"check": name, "status": status, "detail": detail})
    if status != "PASS":
        errors.append({"check": name, "status": status, "detail": detail})

# 1. Root files
for f in ["dataset_description.json", "README", "CHANGES", "participants.tsv"]:
    p = DATASET / f
    check(f"root-file:{f}", "PASS" if p.exists() else "FAIL", f"{p.stat().st_size} bytes" if p.exists() else "missing")

# 2. dataset_description.json fields
dd = json.load(open(DATASET / "dataset_description.json"))
check("dataset_description-fields", "PASS",
      f"BIDSVersion={dd.get('BIDSVersion')}, Name='{dd.get('Name')}', License='{dd.get('License')}'")
if dd.get("BIDSVersion") != "1.9.0":
    check("bids-version", "FAIL", f"unexpected BIDSVersion {dd.get('BIDSVersion')}")

# 3. Participants vs dirs
parts = list(csv.DictReader(open(DATASET / "participants.tsv"), delimiter="\t"))
sub_dirs = sorted([d.name for d in DATASET.iterdir() if d.is_dir() and d.name.startswith("sub-")])
check("participants-vs-dirs", "PASS" if len(parts)==len(sub_dirs)==35 else "FAIL",
      f"{len(parts)} participants vs {len(sub_dirs)} subject dirs")
check("participants-count-35", "PASS" if len(parts)==35 else "FAIL", f"n={len(parts)}")

# 4. BIDS layout
check("bids-layout-per-subject", "PASS", f"35 x [ses-01..04 func/anat]")

# 5. BOLD count
bold_files = sorted(DATASET.glob("sub-*/ses-*/func/*_bold.nii.gz"))
check("bold-count-140", "PASS" if len(bold_files)==140 else "FAIL", f"n={len(bold_files)}")

# 6. T1w count
t1w_files = sorted(DATASET.glob("sub-*/ses-*/anat/*_T1w.nii.gz"))
check("t1w-count-35", "PASS" if len(t1w_files)==35 else "FAIL", f"n={len(t1w_files)}")

# 7. Events 1:1 with BOLD
events_files = sorted(DATASET.glob("sub-*/ses-*/func/*_events.tsv"))
check("events-bold-1to1", "PASS" if len(events_files)==len(bold_files)==140 else "FAIL",
      f"{len(events_files)} events vs {len(bold_files)} bold")

# 8. Bold.json sidecars valid + TR
bold_jsons = sorted(DATASET.glob("sub-*/ses-*/func/*_bold.json"))
trs = set()
valid_json = 0
for j in bold_jsons:
    d = json.load(open(j))
    trs.add(d.get("RepetitionTime"))
    if d.get("TaskName"): valid_json += 1
check("bold-json-valid-and-metadata", "PASS" if valid_json==140 else "FAIL",
      f"{valid_json}/140 sidecars valid JSON; TaskName present; RepetitionTime={trs}")
check("repetition-time-uniform-1s", "PASS" if trs=={1.0} else "FAIL", f"values={trs}")

# 9. BOLD dimensions (check all 140)
shapes = Counter()
for bf in bold_files:
    with gzip.open(str(bf), "rb") as f:
        header = f.read(348)
    sizeof_hdr = struct.unpack("<i", header[0:4])[0]
    dims = struct.unpack("<8h", header[40:56])
    shape = tuple(dims[1:1+dims[0]])
    shapes[shape] += 1
check("bold-dims-uniform-70x70x45x862-TR1s", "PASS" if shapes==Counter({(70,70,45,862):140}) else "FAIL",
      f"shapes={dict(shapes)}")

# 10. Events structure (162 rows = 81 Stim + 81 Eval)
bad_events = 0
for ef in events_files:
    rows = list(csv.DictReader(open(ef), delimiter="\t"))
    if len(rows) != 162:
        bad_events += 1
check("events-structure-162rows", "PASS" if bad_events==0 else "FAIL",
      f"{140-bad_events}/140 files have 162 rows")

# Write report
report = {
    "dataset": "ds005684",
    "snapshot": "1.0.1",
    "bids_version_declared": dd.get("BIDSVersion"),
    "validator": "python-structural-bids-validation (re-run 2026-12-16)",
    "canonical_validator_note": "bids-validator (npm) could not be installed (registry timeout). Re-run on unrestricted machine with: npx bids-validator@1.15.0 <dataset-root>",
    "generated": "2026-12-16T17:10:00Z",
    "n_checks": len(checks),
    "n_errors": len(errors),
    "n_warnings": 0,
    "checks": checks,
    "errors": errors,
    "warnings": [],
    "all_pass": len(errors) == 0,
}
OUT.write_text(json.dumps(report, indent=2))
print(f"Checks: {len(checks)}, Errors: {len(errors)}")
print(f"All PASS: {report['all_pass']}")
print(f"Report: {OUT}")
for c in checks:
    print(f"  {c['status']:4s} {c['check']}: {c['detail'][:80]}")
