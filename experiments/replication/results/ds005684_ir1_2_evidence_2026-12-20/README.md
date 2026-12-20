# ds005684 IR1.2 — immutable derived evidence

**Pinned dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`

This directory preserves derived, outcome-blind evidence from three completed GitHub Actions runs. It contains no raw BOLD or T1w payloads.

- [Full 140-run geometry acquisition and audit](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010): 140 BOLD payload hashes and per-run header/geometry records; primary geometry cohort n=31, four participants blocked pending validated resampling.
- [Task timing and corrected event-design screen](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50629824769): 140-run Stim/Eval reconciliation and 280 corrected event-design matrices; all matrices full rank.\n- [Session-01 T1w provenance](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630776866): 35/35 anatomical inputs retrieved, hashed and header-audited.

## Contents

- `geometry/cohort-summary.json`: cohort-level status and participant inclusion/geometry disposition.
- `geometry/cohort-evidence/`: per-participant NIfTI header JSON, run-level CSV, subject-level JSON, and SHA-256 manifests for all 140 BOLD files.
- `timing/task-timing-reconciliation.json` and `.md`: dataset-wide event timing reconciliation.
- `timing/corrected-design/`: per-run corrected design metrics and summary.
- `t1w/`: session-01 T1w provenance/header manifest and SHA-256 for all 35 subjects (35/35 pass).

The audit reads NIfTI headers and complete-file hashes only. It does not contain neural outcome analyses and does not establish a consciousness claim.
