# GPT-M04 | Historical NAS100 reversal check fell short
Frozen plan ebd20e2144110a251c1360434e3826b72cb5db5e. Separate earlier sample, never added to M03 forward results. Jan 20 lacked opening bars. 59/60 sessions met QA. 17 setups over 11 weeks, below 25 over 12. No live change.

| NQ proxy | Winners after 2 bp | Mean net 2 bp | Mean net 5 bp | Weekly t at 2 bp |
|---|---:|---:|---:|---:|
| 10:30 theoretical to 11:30 | 5/17 | -3.49 | -6.49 | -0.39 |
| 11:00 delayed to 11:30 | 8/17 | +1.96 | -1.04 | 0.47 |

Both variants turned negative in the later segment. The split cannot establish a daylight-saving effect. The later entry's small full-sample gain disappears under cost stress. Prices are bar opens, with no simulated fills. The same supplier's 5m bars separately reproduced the 59 decisions and all 17 entry, delayed and exit prices. This checks aggregation, not independent data quality. Archive contract handling and real broker costs remain unverified.

Run python -m edges.lead.gpt_m04 PATH_TO_NQ from the repo root with pandas and numpy using the pinned archive in the plan. The JSON contains raw signed markouts before costs for each signal and summaries net of costs. post_lock_bp denotes the historical delayed comparison, with no real-time lock in this replay.
