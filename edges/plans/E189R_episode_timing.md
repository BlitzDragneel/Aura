# E189-R Was the BTC big-move alert early, or only present? (audit of E189 part A/D recall, asked by Astra in issue #3, 23 Dec 2026)
E189 said the E173 alert "catches" 36-38% of big-move episodes. It counted any alert from the episode's first bar up to 8 h later, so an alert
after the move was over also counted. Astra is right that this is detection, not warning. This audit measures the timing. Not a new edge test:
same model, same alerts, nothing tuned, no rule changed.
Data: E173's own: BTCUSD 15m seed + bot-state d865600b4 (20 Dec 2026 21:25 UTC), contiguous rows only. First check: E173 must reproduce exactly
(238 / 217 alerts), else stop. Validation and final = E173's periods.
Definitions (a bar is known at its close; entry = open of the next bar):
- Episode as in E189: first bar t whose next 16 bars reach the bar's need = q80(t) x close(t); one per 8 h.
- Completion = first of those 16 bars where high-so-far minus low-so-far >= need. Onset = the bar holding the OLDER of the two extremes at that
  moment (the move runs from there). Total move = from the onset extreme to the furthest price the other way until the 16 bars end.
- The episode's alert = the first alert with t <= alert < t + 8 h (E189's rule).
  BEFORE: entry no later than the open of the onset bar. DURING: later than that, and no later than the open of the completion bar. AFTER: the rest.
- Move left = (furthest price in the move's direction from the entry bar to the end of the 16 bars, minus entry price) / total move, floored at 0;
  0 when entry is after the 16 bars.
- Period ends are purged: episodes and alerts whose 4 h window crosses the end of a period are dropped (Astra's second point).
Reported per period: episodes, share caught by E189's rule, share BEFORE / DURING / AFTER, median minutes from onset to entry, median move left.
Chance level: the same alerts moved by a random whole number of weeks inside the period (keeps the hour of the week), 500 draws, seed 189.
Consequence fixed now: RESULTS.md must call the 36-38% "present", and quote BEFORE + DURING as the warning rate. If BEFORE + DURING does not
beat the 95th percentile of chance in both periods, the alert has no warning value for episodes and that is written down.
AMENDMENT 23 Dec 2026, before the run that counts: the commit named above was wrong. On d865600b4 E173 gives 244 / 216 alerts, so the reproduction
check failed; ebf3dbb9c (21:31 UTC) gives E173's exact 238 / 217 and 71.0% / 71.9%. Nothing else changed. The d865600b4 output had been seen by
then (warned 17.3% / 10.6%, not above chance) and is kept in attempts.jsonl.
