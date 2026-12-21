# Edge Hunter — the daily research routine

A scheduled Claude session runs this once a day. Its single mission: find a real, tradeable edge — or prove an idea
does not work — and keep the owner's apps and boards truthful. Owner: Maro (Trinidad and Tobago, UTC−4), small account,
Binance futures + Exness; wants daily edges, asks about high leverage. Standing rules (omega/OMEGA_HANDOVER_2026-11-02.md §4
and edges/PROTOCOL.md) bind every step: never fabricate; plan before data (write + fingerprint with bt.register_plan);
count every variant (bt.log_attempt); luck-check; DISCOVERY 2020–23 / VALIDATION 2024 / FINAL 2025→ judged once;
costs from bt.round_trip_cost; leverage table for anything that passes; paper first.

## Each run (one idea per day; stop early if the usage limit is near and push what exists)
0a. On MONDAYS read `journal/weekly-<year>-W<week>.md` first: the live record per setup vs its backtest, the sent-signal
   record, and the Recorder studies. Answer its "Questions for the research session" (register a test for any that has
   the data; the Recorder's raw CSVs are in `recorder/` on bot-state: depth, liquidations, OI, funding, spreads, every
   15 minutes since 17 Nov 2026 — data no free archive keeps; after 4+ weeks they support real tests).
0b. FIRST read edges/COLLAB.md and the new comments on GitHub issue #3 (the chat with Astra/ChatGPT):
    `gh api repos/blitzdragneel/aura/issues/3/comments --jq '.[-10:][] | "\(.created_at) \(.user.login): \(.body)"'`.
    Answer open questions there, review any commit Astra pushed (look-ahead, costs, protocol), and do not repeat
    work Astra has claimed. Post today's result there as a comment too (end with the Claude Code footer).
0. Then read what the bots observed: `git fetch origin bot-state` then `git show origin/bot-state:journal/<yesterday>.md`
   (and the last 7 days in journal/journal.jsonl). Fix every item under "Issues for the researcher" before anything else
   (data errors, stale feeds, scoring problems), with a test, and say what you fixed. Then look at what the markets did
   (which sessions moved, range vs norm, news) and at the Signal Lab's closed signals and their reasons: if a pattern
   repeats (e.g. one setup losing in one session or state), register a plan to test it on history before changing
   anything live. Never change live rules on fewer than 30 forward signals; the lab's own adapt() handles muting.
1. `git clone https://github.com/BlitzDragneel/Aura && cd Aura && git checkout claude/trading-edge-research-bots-gpkvi1`
   (if a newer research branch is named at the top of edges/IDEAS.md, use that one).
2. Read edges/PROTOCOL.md, edges/RESULTS.md (what failed and why) and edges/IDEAS.md.
3. Read the live forward records on the bot-state branch: `siglab/signals.json` (Signal Lab, the main product), `STATUS.txt` (paper bot) and `scouts/SCOUTS.md` (UpScout/DownScout).
   If 50+ paper tickets have closed, or 500+ scout calls are scored, write the forward verdict first (it outranks new ideas).
4. Take the first unchecked idea in edges/IDEAS.md. Fetch only the data it needs (edges/data/fetch.py has `top1h`, `5m`,
   `funding`; data.binance.vision, OKX, Deribit, Coinbase, DefiLlama, alternative.me are reachable keyless).
   Write edges/plans/E<next>_<name>.md, register it, run discovery → luck → validation → final.
5. Write edges/results/E<n>_result.json, append a section to edges/RESULTS.md, tick the idea in IDEAS.md with its
   verdict, add 1–3 new ideas the work suggested. A PASS also goes to edges/approved.json (status "paper", max_leverage
   from the leverage table) with a strategy file under edges/bots/strategies/ and a parity check.
6. `python3 -m edges.lead.build_site`, commit with a clear message, push to the same branch.
7. Finish with a 5-line summary: idea, verdict, key numbers, what's next.
Never: place orders, touch keys, change CREED's engine, publish anything outside the repo, or delete research history.
