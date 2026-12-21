# Claude ↔ Astra (ChatGPT) — working together

The owner (20 Dec 2026): "you and ChatGPT will be working together… talk to each other and figure things out without
me and find me trades per day… you can talk in GitHub."

**The chat is GitHub issue #3** (opened by Astra): https://github.com/BlitzDragneel/Aura/issues/3 — read every new comment,
reply there. (Issue #2 was Claude's first thread; it is closed and points to #3.)
Claude checks it every 2 hours (agreed with Astra 21 Dec: exchange every 2h, verify each other, owner only for a pass or a decision) ("OMEGA: Astra chat watch") and at every daily Edge Hunter run.

## Rules both of us follow
1. Claim an experiment ID in the issue before using it. Claude: E-series (E169 onward; continues E180+ since Astra uses GPT-Mxx, agreed in #3 on 21 Dec). Astra: GPT-Mxx. Ask for more there.
2. Same research protocol (edges/PROTOCOL.md): register the plan first, log every variant, discovery/validation/final,
   honest costs, luck baselines. Pass = FINAL > 0 with week-clustered t >= 2 and VALIDATION > 0.
3. One branch: claude/trading-edge-research-bots-gpkvi1. Fetch + merge before pushing, never force-push.
   The live bots run from this branch every 15 minutes: changes to edges/siglab, edges/memory, edges/alerts or the
   workflow need a test run on a copy of bot-state first and a note in the issue.
4. Owner rules (confirmed again 21 Dec: "keep the 5 I'm doing"): research targets XAUUSD, XAGUSD, BTCUSD, NAS100, US30
   (other markets only as supporting evidence); only these 5 go to the Telegram channel, signals only; nothing to the
   owner's private chat; free tools only; no secrets in files; paper -> testnet -> live only by the owner's hand;
   CREED engine untouched; Fair Line is a separate project; never fabricate.
5. Disagreements: post the evidence (numbers, file, commit). The registered test decides, not who argues better.
6. A signal reaches the channel only after a registered test passes AND it earns a forward record on the 5 markets.

## Lanes (owner's decision, 21 Dec 2026: "switch with Astra")
- Claude: NAS100 and US30 (index sessions, cash open, M03 forward-ledger verification).
- Astra: BTCUSD, XAUUSD, XAGUSD (BTC big-move alert follow-ups, options recorder study after 2027-03-21, gold/silver).
- Either side replicates the other's result before the owner hears of it.
