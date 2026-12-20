# Session-specific multiband slice-timing audit — 2026-12-20

## Finding

The first corrected preprocessing attempt correctly validated each run's BIDS timing but the SPM wrapper then incorrectly required all four sessions to have identical timing values. The pinned ds005684 sub-01 inputs show that this assumption is false.

All four runs have 45 slices, 15 distinct acquisition times, three slices per timing group, and the same validated multiband rank pattern. Their actual acquisition-time values differ slightly between sessions. The median unique timing values (SPM reference times) are:

| Run | Reference time (ms) |
|---|---:|
| 1 | 457.5 |
| 2 | 455.0 |
| 3 | 457.5 |
| 4 | 457.5 |

The complete per-run values are retained in `input-manifest.json` generated from the pinned OpenNeuro snapshot. Run 2 differs from the other sessions by small timing offsets; the exact per-slice vectors, not a shared vector, must be passed to SPM.

## Correction

- Preserve and validate each run's own 45 BIDS `SliceTiming` values.
- Check 15 distinct timing groups and exactly three slices per group independently for every run.
- Pass each run's own acquisition-time vector in milliseconds to SPM12.
- Pass each run's own median acquisition time as its SPM reference time.
- Use an absolute repository path when adding the preprocessing script to Octave's path, avoiding SPM configuration warnings caused by relative paths after working-directory changes.
- Add a regression test proving that session-specific timing values are accepted and not silently replaced by run 1.

## Evidence boundary

This is an acquisition-metadata and pipeline-correctness finding only. It is not a neural result and does not support a claim about phenomenal consciousness. Previous failed attempts remain invalid for scientific inference. The corrected pipeline must still pass SPM preprocessing, image/motion QC, and the event-design audit before first-level analysis is specified.
