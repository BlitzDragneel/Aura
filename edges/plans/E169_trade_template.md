# E169 Trade template redesign on the Signal Lab's own setups (owner, 20 Dec: "redesign the trade template")
Why: E165 showed direction at the lab's triggers is a coin flip and the losses come from the template (stop, targets,
exits). Earlier exit tests (E80, E151, E155) were on other rules or one tweak at a time. Here: one fixed menu of
templates on every lab signal, compared with the SAME template on random direction at the same moments.
Data: the bots' 15m memory (seed + live bars to 20 Dec 2026): BTC 2022-06 ->, gold 2025-12 ->, silver 2026-01 ->.
NAS100/US30: 60 days only - reported, not used for pass/fail. Signals: unchanged lab.detect/lab.make replayed bar by
bar, one per setup per market per day (as live). Entry: next 15m open. Unit: the lab's R (its stop distance) at entry.
Path scoring on 15m bars; when stop and target are inside the same bar the stop is taken first (conservative).
Costs per side: BTC 0.07%, gold 0.02%, silver 0.04%, indices 0.01%.
Templates (fixed now): T0 current lab ladder (core.score, fifths, stop to entry after TP1); T1 stop 1R / target 2R;
T2 stop 1R / target 3R; T3 stop 1.5R / target 1.5R; T4 stop 2R, chandelier trail 2R; T5 stop 1R, break-even at +1R then
trail 1R; T6 stop 2R, exit after 4h; T7 stop 3R, exit after 24h; T8 stop 1R, half off at +1R, rest trails 1.5R.
All exits at 24h at the latest. Result per trade in lab-R after costs.
Periods: BTC discovery 2022-07..2024-12, validation 2025-01..2025-09, final 2025-10..2026-12-20; gold/silver
discovery 2026-01..2026-06, validation 2026-07..2026-09, final 2026-10..2026-12-20.
Choice on DISCOVERY only: the best template per setup (pooled BTC/gold/silver, week-clustered t), and the best overall.
Pass (per setup x template chosen): FINAL avg > 0 with week-clustered t >= 2, VALIDATION avg > 0, and FINAL beats the
same template on random direction (seed 7) by > 0. A pass replaces the lab's plan template for that setup (plans still
need the core-market forward record). Failing everything: the template stays, result reported.
