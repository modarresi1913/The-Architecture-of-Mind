# ds005684 Gate 3 — BIDS and metadata validation

**Status: READY TO EXECUTE — NOT YET RUN.**  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source snapshot:** OpenNeuro DOI 10.18112/openneuro.ds005684.v1.0.1; source Git commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`.  
**Verification evidence:** commit `e7a0e6b` records 140/140 download–verify–delete checks. These checks do not retain the NIfTI payloads. Gate 3 therefore requires a fresh complete BIDS working tree (or a validated immutable copy) and must not infer that the files are locally present.

## 1. Purpose and pass criteria

Gate 3 establishes that the frozen dataset is a structurally valid BIDS dataset and that each functional image is correctly paired with its events and metadata. It is not a neural analysis and does not establish anything about phenomenal consciousness.

Gate 3 may be marked **PASS** only when all of the following are archived:

1. Exact source snapshot identity and a complete file inventory.
2. A complete BIDS Validator report from a pinned validator release, including command, version, configuration, exit code, and full JSON output.
3. No unresolved validator errors. Warnings must be listed and adjudicated individually; warnings must not be silently suppressed.
4. Exactly 140 expected functional BOLD files, 140 matching events TSV files, and 140 applicable JSON sidecars, joined by exact BIDS entities (subject, session, task, run).
5. For every run, image dimensions, voxel sizes, affine, datatype, and repetition time (TR) extracted from the actual NIfTI header and compared with the relevant JSON metadata. Any discrepancy is a documented failure or justified exception, never silently normalized.
6. All referenced files exist and are readable. Annex pointers or broken symlinks do not count as acquired files.
7. Machine-readable per-run audit (CSV/JSON), environment record, full logs, and report committed to the research branch.

If the validator cannot run against the full payload tree, report **BLOCKED / NOT RUN**. Do not label a metadata-only or pointer-only check as a complete BIDS validation.

## 2. Data staging and provenance

- Use the exact v1.0.1 snapshot above; do not silently follow a moving `main` or `latest` reference.
- Stage the complete dataset in an environment with adequate persistent storage (recommend at least 50 GiB free before acquisition, plus room for reports and temporary files).
- Preserve the original dataset tree. Do not rename, rewrite, repair, or regenerate source files in place.
- Use the existing 140-row verification manifest as the expected BOLD inventory, but independently verify that every staged payload exists and that its SHA-256 equals the corresponding annex-key digest.
- Record the dataset tree hash / source commit, acquisition timestamps, storage location class, operating system, Python/Node/container versions, and validator image or package digest.
- Do not commit the 36+ GiB imaging payloads to this Git repository.

## 3. BIDS Validator execution

Use the official BIDS Validator distribution. Before execution, identify the exact stable release from its official release page, pin that exact version (and container digest where available), and record it. Do not use an unpinned `latest` tag.

Run the validator on the root directory containing `dataset_description.json`, with JSON output saved as an immutable artifact. Capture stdout, stderr, exit code, validator version, configuration, and the exact command. Do not use ignore rules to hide errors. If a rule must be ignored, justify it in a separate adjudication table with rule ID, affected files, rationale, and impact.

Example execution shape (replace the image tag with the verified pinned release and record its digest):

```bash
bids-validator --version
bids-validator --json <BIDS_ROOT> > bids-validator-report.json
```

If using a container, mount the dataset read-only and save output outside the dataset tree. The validator must see real files, not annex pointer placeholders.

## 4. Run-level pairing and image metadata audit

Build an exact entity join across the BOLD NIfTI, events TSV, and JSON sidecar. Reject duplicate entity keys, missing partners, unexpected extra runs, and subject/session/run mismatches.

For each of the 140 runs, record at minimum:

- BIDS entity key and relative paths for BOLD, events, and JSON;
- file existence, byte size, and SHA-256;
- NIfTI readability and dimensions;
- voxel sizes, affine, datatype, and temporal spacing;
- JSON `RepetitionTime` and other applicable acquisition fields;
- number of event rows and required columns;
- first/last event onset and duration bounds against the scan duration;
- whether all event onsets/durations are finite and non-negative;
- whether any event extends beyond the available acquisition, with exact affected rows.

Do not assume TR from the previously reported header value. Read it from each actual file and compare NIfTI temporal units and JSON `RepetitionTime`. Convert units explicitly and document the conversion.

The expected shape `[70, 70, 45, 862]` is a verification target from the current acquisition record, not a substitute for inspecting every file. If the dataset contains justified variation, report it rather than forcing the expected value.

## 5. Event-count reconciliation — important clarification

The reported 22,680 event rows / 11,340 two-row trial pairs are raw totals before the first-trial-per-run exclusion. With 140 runs and one initial trial excluded per run, the expected reduction is 140 trials = 280 rows, yielding 22,400 rows / 11,200 pairs for the post-exclusion behavioral analysis (assuming exactly two rows per trial).

Therefore, 22,680 versus 11,200 is not by itself a contradiction: these figures refer to different analysis populations. Gate 3 must independently confirm row/trial structure per file and record both raw and post-exclusion counts. Do not discard rows during BIDS validation; the exclusion belongs to the separately specified behavioral estimand.

## 6. Required outputs

Write outputs to:

`experiments/replication/results/ds005684-bids-validation/`

Required artifacts:

- `bids-validator-report.json`
- `bids-validator-stdout.txt`
- `bids-validator-stderr.txt`
- `bids-validator-version.txt`
- `run-pairing-audit.csv` (exactly 140 rows if complete)
- `run-pairing-audit.json`
- `event-structure-summary.json`
- `environment-record.json`
- `gate3-report.md`

The report must state counts of PASS / WARNING / ERROR / NOT CHECKED for each validation family. Include all exceptions and failed files. Hash every output artifact and record the hashes in the report.

## 7. Decision rule

- **PASS:** all seven criteria in Section 1 satisfied, with artifacts archived.
- **FAIL:** actual BIDS or metadata violations remain unresolved.
- **BLOCKED:** payload tree, validator, or required provenance unavailable.
- **PARTIAL:** only a clearly enumerated subset completed; never present PARTIAL as PASS.

Do not start preprocessing (Gate 6) or neural model fitting (Gate 7) until Gate 3 is PASS and the event/behavioral estimands have been locked independently.

## 8. Scientific firewall

BIDS compliance is a data-organization and metadata-quality result. It is not evidence for a neural correlate of consciousness, phenomenal presence, qualitative character, subject unity, or a physical–phenomenal bridge principle. All such questions remain open until separately tested.
