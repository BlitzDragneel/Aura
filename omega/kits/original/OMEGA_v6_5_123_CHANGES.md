# OMEGA v6.5.123: bugs found by using it on a market that hangs, fails and answers partly

Every fault below was made to happen first; `s123_test.js` fails on v6.5.122 and passes here. CREED's engine is byte-identical.

| # | What went wrong | Now |
|---|---|---|
| 1 | One price request that never got an answer stopped every watching job, the paper trades included, until the app was reopened, while the page still said "Watching" (3 of 8 single dead requests did it) | A read gives up after 60 seconds; a job not finished in 30 minutes (downloads: 2 hours) is reported and the others go on |
| 2 | Blank screen on a weak signal: the page waited for fonts and a chart library on other sites | The chart library ships with the app; nothing from another site holds up the page |
| 3 | The installed app waited for the network although a copy was on the phone; a missing file was answered with the app page | The kept copy opens after 6 seconds, the update is used from the next open |
| 4 | With Binance out of reach, an old month of gold or silver history could be stored with today's prices and marked complete | That span is fetched from OKX, or the download fails; months holding other months' bars are fetched again |
| 5 | One bad candle in a page ended a month's download early, marked complete | It reads to the end of the month |
| 6 | Three kinds of save waited for ever when the phone was full | They end |
| 7 | "Websocket live" for a connection that had gone silent | Silent for a minute is not live; it reconnects after 90 seconds |
| 8 | The Autopilot's paper balance forgot trades older than the last 300 | Their totals are carried |
| 9 | "Crowded undefined", "-0.00" | Fixed |

Test sets changed with it: s107 and s113 accept the chart library shipping with the app (unpkg, pinned by its hash, is the fallback); s122's
pretend OKX now serves older spans as the real one does.

Going back: redeploy `omega-board` at commit 97e10f1e3 (v6.5.121).
