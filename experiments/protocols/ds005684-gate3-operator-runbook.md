# Operator runbook — execute ds005684 Gate 3

**Purpose:** execute the already-defined Gate 3 BIDS validation against the complete, locally staged OpenNeuro ds005684 v1.0.1 dataset. This document is an execution procedure, not evidence that Gate 3 has passed.

## 0. Stop conditions

Do not start unless all are true:

- The complete dataset snapshot is exactly OpenNeuro `ds005684` version `1.0.1`, source commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`.
- All 140 BOLD NIfTI payloads are physically present and readable; annex pointers alone are not payloads.
- At least 50 GiB free disk space is available on the filesystem holding the dataset and outputs.
- The dataset is staged read-only or backed up. Do not edit source data.
- The official BIDS Validator version is selected and pinned. Record its exact version and installation source before running.

If any condition fails, record `BLOCKED` and stop. Do not call missing data a validator failure or a PASS.

## 1. Prepare the environment

Use a persistent Linux machine / ZCode workspace with at least 50 GiB free. A 19.5 GB Kaggle working volume is insufficient for the approximately 36.2 GB BOLD payload set plus working space.

Set paths explicitly:

```bash
export REPO="$HOME/The-Architecture-of-Mind"
export BIDS_ROOT="$HOME/data/ds005684"
export OUT="$REPO/experiments/replication/results/ds005684-bids-validation"
```

Check storage and exact snapshot:

```bash
df -h "$BIDS_ROOT"
git -C "$BIDS_ROOT" rev-parse HEAD
git -C "$BIDS_ROOT" describe --tags --exact-match 2>/dev/null || true
test -f "$BIDS_ROOT/dataset_description.json"
python - <<'PY' "$BIDS_ROOT"
import json,sys
from pathlib import Path
p=Path(sys.argv[1])/"dataset_description.json"
d=json.loads(p.read_text())
print(json.dumps(d,indent=2))
assert d.get("DatasetType","") in ("raw","derivative")
PY
```

The expected source commit is `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`. If the dataset is not a Git checkout, preserve the original snapshot metadata and acquisition manifest, and document that fact.

## 2. Verify payload completeness before BIDS validation

Run this read-only inventory. It must report exactly 140 existing BOLD payloads; do not accept symlink text or annex key pointers as file content.

```bash
find "$BIDS_ROOT" -path '*/func/*_bold.nii.gz' -type f | wc -l
find "$BIDS_ROOT" -path '*/func/*_bold.nii.gz' -type l | wc -l
```

For each of the 140 files, require a nonzero file size and a successful NIfTI read. If the acquisition manifest is available, compare every local payload's byte size and SHA-256 with its expected annex-key metadata. Preserve the verification manifest and logs as Gate 2 evidence. Do not redownload or delete the only verified copy during Gate 3.

## 3. Install and pin dependencies

Use a clean virtual environment:

```bash
python3 -m venv "$HOME/venvs/ds005684-gate3"
source "$HOME/venvs/ds005684-gate3/bin/activate"
python -m pip install --upgrade pip
python -m pip install 'nibabel==5.3.2' 'pandas==2.2.3'
```

Install the official BIDS Validator from its official distribution channel, pinning one exact stable release. Do not use an unversioned `latest` install. Record the install command, package/container digest where applicable, and output of:

```bash
bids-validator --version
```

The workflow and audit script require the exact version string as an input. If the installed validator uses a different CLI syntax or JSON schema than expected, stop and update/test the harness before claiming a result.

## 4. Execute the Gate 3 audit

Fetch the research branch and run:

```bash
cd "$REPO"
git fetch origin research/ds005684-full-neural-validation
git checkout research/ds005684-full-neural-validation
git pull --ff-only origin research/ds005684-full-neural-validation
python experiments/replication/ds005684_gate3_bids_validation.py \
  --bids-root "$BIDS_ROOT" \
  --out-dir "$OUT" \
  --expected-count 140 \
  --validator-version "$(bids-validator --version | head -n 1)"
```

If the validator prints version text that cannot be matched reliably by the script, pass the exact substring printed by `bids-validator --version`; do not weaken the version check merely to obtain a green result.

The script should create:

- `bids-validator-report.json`
- `bids-validator-stdout.txt` and `bids-validator-stderr.txt`
- `bids-validator-version.txt`
- `run-pairing-audit.csv`
- `gate3-report.json`
- `gate3-report.md`

Retain the complete stdout/stderr and the environment record. If the validator CLI differs from the harness assumptions, report `BLOCKED`, capture the exact error, and make a reviewed code change before rerunning.

## 5. Review the result

A Gate 3 PASS requires all of the following:

1. Exact dataset snapshot and complete payload inventory documented.
2. Exactly 140 BOLD runs paired one-to-one with the intended events TSV and JSON sidecar.
3. All 140 NIfTI files readable; dimensions, voxel sizes, affine, datatype and temporal spacing recorded.
4. JSON `RepetitionTime` agrees with NIfTI temporal spacing, with units handled explicitly.
5. Events TSV files parse, contain required columns, and have valid finite nonnegative onset/duration values within scan bounds.
6. Official BIDS Validator completes using the recorded pinned release.
7. No unresolved validator errors; every warning is individually adjudicated and documented.
8. All evidence files, software versions, commands, timestamps and hashes are preserved.

A clean validator result alone is not enough. Any unresolved warning means at most `PARTIAL` until adjudicated. Missing payloads, wrong snapshot, version mismatch, unreadable files, or incomplete evidence means `BLOCKED` or `FAIL`, as appropriate.

## 6. Preserve and submit evidence

Do not commit the 36 GB dataset payloads. Commit only compact audit evidence and a report. Before committing, inspect for accidental participant data or large files.

```bash
du -sh "$OUT"
find "$OUT" -maxdepth 1 -type f -printf '%f %s bytes\\n' | sort
git -C "$REPO" status --short
```

Add the evidence directory to the research branch only after independent review:

```bash
cd "$REPO"
git add experiments/replication/results/ds005684-bids-validation/
git commit -m "Record ds005684 Gate 3 BIDS validation evidence"
git push origin research/ds005684-full-neural-validation
```

Then comment on PR #15 with: dataset snapshot, validator exact version, final status, artifact path, warning adjudications, and any deviations. Keep PR #15 in Draft until Gates 3–8 have been completed and reviewed.

## 7. Required execution report

The operator must report these fields without omission:

- Environment/provider and machine type:
- Dataset root and snapshot/version:
- Source commit:
- Free disk before and after:
- BOLD payload files present / expected:
- Annex pointers mistakenly counted as payloads (must be zero):
- BIDS Validator version and install source:
- Command executed:
- Exit code:
- Validator errors:
- Validator warnings and adjudication:
- NIfTI/event pairing errors:
- Output artifact directory:
- SHA-256 of each output artifact:
- Final status: PASS / FAIL / BLOCKED / PARTIAL:
- Operator and UTC timestamp:

**Scientific boundary:** Gate 3 validates dataset structure and technical integrity. It does not validate the behavioral reconstruction, establish a neural correlate of consciousness, or demonstrate a physical-to-phenomenal bridge principle.
