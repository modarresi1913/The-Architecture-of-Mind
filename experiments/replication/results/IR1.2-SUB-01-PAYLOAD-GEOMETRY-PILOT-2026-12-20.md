# IR1.2 — Real BOLD Payload Geometry Pilot (sub-01)

**Date:** 2026-12-20  
**Status:** PASS — four real BOLD payloads acquired and header-audited  
**Workflow run:** https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50627367139  
**Research-repository commit used by the run:** `3974c0e2ded346216abc22c24cab61ea9038efcd`  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned dataset commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Dataset DOI:** `doi:10.18112/openneuro.ds005684.v1.0.1`

## Result

The acquisition and audit path was executed end-to-end on GitHub-hosted compute:

1. Installed DataLad and git-annex.
2. Cloned the OpenNeuro mirror and checked out the exact pinned dataset commit.
3. Verified `DatasetDOI` and `BIDSVersion=1.9.0`.
4. Retrieved all four BOLD payloads for `sub-01` from the public S3-PUBLIC annex remote.
5. Materialized the annex symlinks into an isolated audit BIDS root.
6. Verified NIfTI headers and within-participant run-grid consistency.

**Outcome: PASS.** The audit reported 4/4 expected runs, 1/1 expected participant, exact session/run inventory, all headers passing, within-subject grid consistency passing, and zero errors.

## Verified payload manifest

| Run | Bytes | SHA-256 |
|---|---:|---|
| ses-01 / run-01 | 271,385,760 | `1808d342f55771b95643c67fe1db5bce52380fd8bc6b00991f1b3a95c4066abb` |
| ses-02 / run-02 | 270,355,961 | `fcf955b3c974b5dff2626902789fc9890ad2f7de004128720ca3cd11ab6bd136` |
| ses-03 / run-03 | 270,431,923 | `7399de9a69d8753c9e64e8f2aa2e353c2af174c73e9ea83f84f519f7fa5d413b` |
| ses-04 / run-04 | 270,648,674 | `d1db1bdc0f04ee8c9deae3f09fa89050b1a3c5cf805c2cf8c2fb70f5623d27bd` |

All four headers reported shape `70 × 70 × 45 × 862`, voxel sizes `3.2 × 3.2 × 3.2 mm`, and `TR = 1.0 s`. Coded qform/sform matrices were mutually consistent within the declared tolerance. The four run grids were consistent within sub-01.

## Interpretation and limits

This is the first successful real-payload result in IR1.2. It establishes that the pinned snapshot can be acquired on hosted compute and that sub-01's four raw BOLD headers pass the current geometry gate.

It does **not** establish that the full 35-participant cohort passes. It does not authorize or report neural decoding, RSA, or any outcome analysis. No voxel values or neural outcomes were examined by this header-only audit. The raw payloads were not committed to this repository; only their byte sizes, hashes, and derived geometry evidence are retained in the workflow artifact.

## Next execution

The full-cohort matrix workflow is configured to repeat this exact per-participant acquisition and audit for all 35 participants, then aggregate the 35 subject reports. Cohort status remains pending until that workflow completes.
