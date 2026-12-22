# E182 The live Signal Lab's seven setups on NAS100 / US30, clean 1-minute replay (Claude's index lane)
Why: the forward record (2026-11-18..12-18) showed NAS100 +0.13R (82), US30 +0.11R (86), but it is contaminated: the
bars were partial (delayed Yahoo feed), the futures->cash basis moved between issue and scoring, some fills were beyond
the stop, and no signal could fire on Mon/Tue. Known before this plan; the archive below was used in M04 (one opening
rule) and at 1h in E179/E180, never for the lab's setups.
Data: TopstepX NQ and YM 1-minute, 2026-01-20..2026-04-15, axb0306/cme-futures-ohlc @60abd3fb. Futures prices, no basis.
Code: edges/siglab/replay.py with the live lab.detect/make and core.score, unchanged; owner spread (1.5 / 2.0 points).
All setups S1-S7, no selection. R = ladder result (as live).
Variants: D0 = fill at the bar close minute (as the lab scores); D15 = fill 15 minutes later (what a person can get from
the 15-minute alert loop), skipping signals whose stop or first target has already been passed. D15 is the primary.
Pass: D15 pooled over both indices mean R > 0 with t >= 2 on daily sums, and each index mean R > 0. Per-setup numbers are
information only (14 cells: one or two look good by luck). Pass -> practice account + Astra replication, not a channel change.
