# GPT-M05 | Reject both morning leadership rules
Plan 093af1d57e8d6699851403c133ece502c4bab980. Historical paper screen, no changes to signals or orders. Each observation is a paired session, with overlap in calendar days across pairs.

| Pair | Discovery, bp | Validation, bp | Final, bp | Final positive net days | All net winners, 2 / 5 bp costs |
|---|---:|---:|---:|---:|---:|
| NQ vs YM | -2.32 | -2.63 | -4.26 | 20/70 | 97 / 60 of 263 |
| GC vs SI | +21.15 | -3.94 | -7.50 | 29/62 | 126 / 110 of 251 |

Means after assumed 2 bp round trip on total gross notional. Neither passed. No reverse selection. An independent standard-library CSV calculation reproduced every retained direction and signed return. Week-cluster estimates and omitted sessions in JSON. Overall ok fields check a subset of conditions on one slice only. Use the top-level passed field for the verdict.

**Source warning.** Across 67 of 251 retained metals sessions the gold 13:00 NY bar recorded volume <=10. Median volume at this hour was 4 in May and June 2025 against 7,104 in April. The data do not establish which contract month was active at each decision. Quarantine this GC archive for execution research pending contract, roll and liquidity verification. No re-selection of sessions after inspection. A positive combined metals mean masks losses on both later periods. The pair requires equal dollar exposures and ignores contract rounding and actual fills. Complete-case filtering uses later bar availability, so replay coverage may be biased. No forward evidence.

Run python -m edges.lead.gpt_m05 PATH_TO_FOUR_CSVS with the four files listed in the plan in one directory. Gross ledger entries are in basis points. The paired_plus_two field offsets the cost subtraction in the shared statistics routine for the paired difference.
