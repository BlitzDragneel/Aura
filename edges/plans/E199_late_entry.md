# E199 What a late entry or exit costs on the live dip signal (D3, NAS100, 3-ATR stop from the signal close). Description, not a new rule
A. Daily bars 2005-2026, the same trades: enter at the signal close / next open / next close; and leave at the exit close / next open.
   Index opens are built from first trades and can lag the true open, so B checks them.
B. NQ futures 1h, Aug 2024+ (about 21 trades, small): entry at 16:00, 17:00, 19:00 (one hour after the reopen), 10:00 next day, exits at 17:00.
Same signals and same exit days for every column, costs as in E193. Use: only to word the message ("if you missed it"). The rule and its test record do not change.
Wording fixed now: next open counts as "still fine" only if it keeps at least 75% of the average in BOTH 2005-15 and 2016-26; otherwise the message says to skip.
