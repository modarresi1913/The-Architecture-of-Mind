# IR1.2 Task Timing Reconciliation

**Status:** PASS

- Runs audited: 140 / 140
- Runs passing: 140
- Paired trials: 11340
- Expected Stim-to-reminder offset: 7.3 s
- Nominal reminder events: 11339
- Delayed reminder events: 1
- Observed offsets: {"n": 11340, "min_seconds": 7.323486000000003, "p05_seconds": 7.324379000000022, "median_seconds": 7.3328135, "mean_seconds": 7.3370914470899455, "p95_seconds": 7.366145999999958, "max_seconds": 8.324513999999965}

## Interpretation

- **BIDS_Stim:** Target color presentation; task source specifies 300 ms physical display.
- **BIDS_Eval:** Timing is consistent with the post-evaluation reminder (PicAfEval), not the onset of the rating screen. The task source timing decomposition is 0.3 s target + 1.0 s post-color fixation + 4.0 s rating window + 2.0 s ISI = 7.3 s to reminder.
- **rating_screen_onset:** Inferred at Stim onset + 1.3 s from the task sequence; not directly represented as an event row in the BIDS TSV.
- **button_selection_onset:** Not present in the BIDS events.tsv; exact response-selection timing cannot be reconstructed from these files.
- **timing_deviation:** Offsets outside the nominal 7.3 +/- 0.25 s window but within 7.0-8.5 s are retained as delayed reminders. Their cause cannot be resolved from BIDS events.tsv alone. Use the observed per-trial Eval timestamp, not a fixed 7.3-s generated onset.
- **consequence:** Do not model BIDS timing_type=Eval as the Judge/rating-screen onset. It is a reminder event. The prior five-column Stim-only LSS screen is a numerical feasibility screen, not a sufficient final nuisance model.
