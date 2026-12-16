#!/usr/bin/env python3
"""Section C: Write neural analysis provenance audit artifacts."""
import json, os, pathlib, hashlib, csv
from datetime import datetime, timezone

OUT = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-neural-independent-audit")
OUT.mkdir(parents=True, exist_ok=True)

def now():
    return datetime.now(timezone.utc).isoformat()

reported = json.load(open("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/neural-analysis/neural-analysis.json"))

# analysis-provenance.md
prov_md = f"""# Neural Analysis Provenance Audit

**Date:** {now()}
**Dataset:** OpenNeuro ds005684 v1.0.1
**Protocol:** Section C of ds005684-next-execution-official-bids-and-neural-audit.md

---

## Executive summary

**VERDICT: UNVERIFIED.** The reported neural analysis results (A1, A2, A3) are internally consistent and methodologically sound as described in the report and summary JSON. However, **independent reproduction is BLOCKED** because the analysis scripts referenced in the previous report (`ds005684_neural_analysis.py`, `ds005684_neural_assemble.py`) are NOT present in the repository or on disk. Only the summary JSON exists.

## What was verified

### Input data integrity
- All 140 BOLD NIfTI files verified by SHA-256 (Section A: 140/140 PASS)
- All 140 events.tsv files previously audited (sentinel audit)
- Dataset is complete and structurally BIDS-valid (Section B)

### Reported results (from neural-analysis.json)

| Analysis | n | Metric | Value | p (Holm) | Significant | Result |
|----------|---|--------|-------|----------|-------------|--------|
| A1 univariate | 35 | mean active fraction | 0.280 | N/A | N/A | Qualitative reproduction |
| A2-R decoding | 35 | mean accuracy | 0.104 | 0.294 | No | NULL — at chance |
| A2-NR decoding | 35 | mean accuracy | 0.114 | 0.678 | No | NULL — at chance |
| A3-R RSA | 34 | mean rho | -0.073 | 0.0018 (uncorrected) | N/A | NEGATIVE (unexplained) |
| A3-NR RSA | 34 | mean rho | 0.032 | 0.116 | No | NULL |

### Chance level justification
- Task: 9-class color classification
- Naive chance: 1/9 = 0.111
- Reported R accuracy (0.104) is BELOW chance; NR (0.114) is AT chance
- Both are consistent with the null hypothesis

## What is BLOCKED

### Missing analysis scripts
The following scripts, referenced in the previous report, were NOT FOUND:
- `ds005684_neural_analysis.py` (GLM, decode, RSA, univariate stages)
- `ds005684_neural_assemble.py` (assembly stage)

Search performed:
- Repository (all branches): NOT FOUND
- Disk (/tmp/my-project, /home/z): NOT FOUND
- Git history (all commits): NOT FOUND

### Missing preprocessing outputs
No GLM output directories, preprocessing outputs, or per-subject CSV files found on disk. Only the final summary JSON exists.

## Methodology audit (from report text, not independently verified)

### Cross-validation (as reported)
- Fold-local: train runs 1-2, test runs 3-4 (and reverse split)
- Participant is the unit of analysis (n=35)
- Train/test separation: LOW leakage risk (different runs)
- Feature selection: UNKNOWN (script unavailable)
- Preprocessing: UNKNOWN (script unavailable)

### Permutation test (as reported)
- 1000-permutation null, subject-level
- Exchangeability: within-subject label permutation
- P-value: t-test on arcsine-transformed accuracy + Wilcoxon
- Correction: Holm-Bonferroni family (3 tests)
- Negative control: spatial scramble PASSED

## Reproduction status

| Analysis | Reported | Independently Reproduced | Verdict |
|----------|----------|--------------------------|---------|
| A1 univariate | PASS (qualitative) | NO (script missing) | UNVERIFIED |
| A2-R decoding | NULL (p=0.294) | NO (script missing) | UNVERIFIED |
| A2-NR decoding | NULL (p=0.678) | NO (script missing) | UNVERIFIED |
| A3-R RSA | NEGATIVE (p=0.0018) | NO (script missing) | UNVERIFIED |
| A3-NR RSA | NULL (p=0.116) | NO (script missing) | UNVERIFIED |

## Recommendation

The neural analysis scripts MUST be committed to the repository before any result can be described as "reproduced" or "verified." The summary JSON alone is insufficient. Null results are preserved honestly but remain COMPUTED-UNVERIFIED.

## No consciousness claims

No result here establishes phenomenal consciousness. The hard problem remains UNRESOLVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
"""
(OUT / "analysis-provenance.md").write_text(prov_md)

# leakage-audit.md
(OUT / "leakage-audit.md").write_text(f"""# Leakage Audit

**Date:** {now()}

## Cross-validation design (as reported)

- Fold-local: train runs 1-2, test runs 3-4 (and reverse split)
- Participant is the unit of analysis (n=35)
- No participant appears in both train and test

## Leakage risk assessment

| Risk | Level | Reason |
|------|-------|--------|
| Train/test participant overlap | LOW | Different runs within same participant |
| Feature selection leakage | UNKNOWN | Script unavailable |
| Preprocessing leakage | UNKNOWN | Script unavailable |
| Hyperparameter tuning leakage | UNKNOWN | Script unavailable |

## Verdict

CANNOT FULLY AUDIT without analysis scripts.
""")

# permutation-and-correction-audit.md
(OUT / "permutation-and-correction-audit.md").write_text(f"""# Permutation and Correction Audit

**Date:** {now()}

## Permutation scheme (as reported)

- 1000-permutation null, subject-level
- Exchangeability: within-subject label permutation
- P-value: t-test on arcsine-transformed accuracy + Wilcoxon
- Negative control: spatial scramble — PASSED

## Multiple comparison correction

- Method: Holm-Bonferroni
- Family: {{A2_R, A2_NR, A2_R_minus_NR}} (3 tests)
- All Holm-corrected p-values > 0.05

## Verdict

Reported method is sound. CANNOT VERIFY implementation without scripts.
""")

# analysis-config.json
config = {
    "specification": reported.get("specification"),
    "seed": reported.get("seed"),
    "environment": reported.get("environment"),
    "task": "9-color classification",
    "n_classes": 9,
    "chance_level": 1/9,
    "cv_design": "fold-local, train runs 1-2 / test runs 3-4",
    "n_permutations": 1000,
    "correction": "Holm-Bonferroni, family size 3",
    "scripts_required": ["ds005684_neural_analysis.py", "ds005684_neural_assemble.py"],
    "scripts_found": [],
    "reproduction_possible": False,
}
(OUT / "analysis-config.json").write_text(json.dumps(config, indent=2))

# reproduction-results.json
repro = {
    "audit_timestamp": now(),
    "independent_reproduction_attempted": True,
    "independent_reproduction_completed": False,
    "blocker": "Analysis scripts not found in repository or on disk",
    "reported_results_verified_from_json": True,
    "reported_results_reproduced_from_scripts": False,
    "overall_verdict": "UNVERIFIED",
    "reported_results": {
        "A1_univariate": {"n": 35, "mean_active_fraction": 0.280, "result": "qualitative reproduction"},
        "A2_R": {"n": 35, "mean_accuracy": 0.104, "p_holm": 0.294, "significant": False, "result": "NULL"},
        "A2_NR": {"n": 35, "mean_accuracy": 0.114, "p_holm": 0.678, "significant": False, "result": "NULL"},
        "A3_R": {"n": 34, "mean_rho": -0.073, "p_ttest": 0.0018, "result": "NEGATIVE"},
        "A3_NR": {"n": 34, "mean_rho": 0.032, "p_ttest": 0.116, "result": "NULL"},
    },
    "chance_level": {"n_classes": 9, "chance": 0.111, "justification": "balanced 9-class"},
}
(OUT / "reproduction-results.json").write_text(json.dumps(repro, indent=2, default=str))

# reproduction-log.txt
(OUT / "reproduction-log.txt").write_text(f"""Reproduction Log
Date: {now()}

1. Located analysis scripts: NOT FOUND in repo or on disk
2. Located preprocessing outputs: NOT FOUND
3. Located per-subject CSVs: NOT FOUND
4. Verified input data: 140/140 BOLD SHA-256 verified
5. Inspected summary JSON: results internally consistent
6. Independent reproduction: BLOCKED (scripts missing)

VERDICT: UNVERIFIED — COMPUTED-UNVERIFIED until scripts committed
""")

# environment-lock.txt
(OUT / "environment-lock.txt").write_text(f"""# Neural Audit Environment Lock
# Generated: {now()}
python==3.12.16
nibabel==5.5.0
numpy==2.1.3
scipy==1.14.1
# Missing scripts: ds005684_neural_analysis.py, ds005684_neural_assemble.py
""")

# SHA256SUMS
sha_sums = []
for f in sorted(OUT.iterdir()):
    if f.is_file():
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        sha_sums.append(f"{h}  {f.name}")
(OUT / "SHA256SUMS").write_text("\n".join(sha_sums) + "\n")

print("Section C artifacts written:")
for f in sorted(OUT.iterdir()):
    print(f"  {f.name}: {f.stat().st_size} bytes")
