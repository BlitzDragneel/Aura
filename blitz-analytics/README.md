# Blitz Analytics
Download index.html and open locally. BlitzSample.pdf is a fictional sales example for a TT$100 review of up to 50 settled results. No server, account or network requests.

Paste or import headerless UTF-8 CSV in settlement order, one currency per report. Example

    Crypto,30,2
    Forex,-10,1

Columns are category, signed result before costs, nonnegative costs. For bets subtract stake from total payout first. For already-net statements select net mode and use zero costs. Use up to two decimal places, no quoted fields or embedded commas. Convert exchange-specific exports first. Limit 5000 rows and 500 KB. Reconcile totals manually. Never commit customer records.

Run node test.cjs for calculation and simulated input checks. Browser printing depends on device support.
