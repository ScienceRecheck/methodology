# Why we withdrew the station alert

**DEMO-01 · 29 December 2026 · Fictional example**

The first reviewer compared the 70% in [row 4](bulletin.tsv) with the pooled rate of 60%. The decisive question is what receives equal weight. If the heading specifies stations, an average of two station rates should reproduce the printed number.

| Explanation | Test | Evidence |
|---|---|---|
| Shifted cell or repeated percentage | Read both row labels and inspect where the counts appear. | Rows 4 and 5 both show 70%. Only row 5 has counts. |
| Different weights | Compute once per station and once per scheduled signal. | (90% + 50%)/2 = 70%. Weighting by 10 and 30 gives 60%. |
| Rounding | Repeat both calculations with the exact fractions. | Both are exact whole percentages. Rounding cannot explain ten points. |
| Statistical convention | Check for sampling uncertainty or a fitted estimate. | The exercise defines a descriptive rate over all scheduled signals. A sampling test does not apply. |
| Different version | Check the version first, then compare the later [notice](notice.txt). | The notice retains the station mean and changes only the signal rate. |
| Reviewer error | Change the West count to 8. | The station mean becomes 65%. The pooled fraction becomes 57.5%. The rules remain distinguishable. |

We withdrew the original alert on row 4 and retained a separate discrepancy on row 5. The [event history](history.tsv) preserves both decisions. The notice supports this interpretation. We cannot infer how the original value was entered or which value informed a decision.

This is a teaching case. The simulated readings demonstrate a data-entry workflow. An independent person has not reviewed the example.
