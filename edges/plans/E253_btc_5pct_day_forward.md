# E253 UpScout after Bitcoin's own 5% day, forward only (locked 28 Dec 2026)
Why: UpScout trades after such days showed +4.47% each, but on 25 weeks and seen afterwards. Those trades are spent and are not used here.
The note behind the idea does not say up or down, so both count: a "5% day" = the last completed UTC day of BTCUSDT closed 5% or more above or below the close before it.
Rule: UpScout paper trades (`upscout_watch`) entered on a UTC day that directly follows a 5% day. All other UpScout paper trades are the comparison.
Sample: entries from 29 Dec 2026 00:00 UTC. Nothing earlier, no other threshold, no split into up and down for the verdict.
One score: at 20 separate entry days after 5% days, or on 31 Dec 2027, whichever comes first. No looks before.
PASS: mean net after the paper book's own costs > 0 with t >= 2 (each entry day counts once), and better than the other UpScout trades with t >= 2. Fewer than 20 entry days by 31 Dec 2027 = no verdict.
A pass earns a paper rule of its own, nothing more.
