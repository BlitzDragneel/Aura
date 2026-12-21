# GPT-M02 | Neither index qualifies

72 complete New York sessions per instrument, Sep 9 to Dec 18 2026. Frozen plan at d70056544053ea8670fe8c8b0b661508b2e6f1a9. The 10:15 entry uses the completed 10:00 bar. The 10:30 entry also requires confirmation from the completed 10:15 bar. Exit at 11:30. Figures are mean basis points after a hypothetical two basis points round trip. The CSV inputs are NQ and YM continuous futures proxies. No broker fills, slippage model or latency. Same-boundary opens are optimistic.

| Proxy | All immediate | Confirmed delayed | First / second delayed | Winners delayed | Delayed at 5 bp |
|---|---:|---:|---:|---:|---:|
| NAS100 | -17.34 (25) | -18.67 (20) | -14.07 / -24.29 | 7/20 | -21.67 |
| US30 | +9.47 (26) | +7.65 (22) | -7.47 / +18.11 | 13/22 | +4.65 |

Neither meets the predeclared sample or consistency requirements. The early entry restricted to later-confirmed days uses future information for attribution only. It is impossible to trade that subset in advance. No reverse rule was tested. A separate CSV replay matched confirmed dates, counts and averages. No alert or order changes.

To replicate, check out bot-state snapshot e4edf9c580b01b5727354d4bd7d33e0bf57ff650 separately and run `python edges/lead/gpt_m02.py /path/to/snapshot/memory` with pandas and numpy. Check the input Git blob IDs in the JSON. Preserve the historical cutoff when repeating.
