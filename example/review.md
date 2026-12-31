# Which delivery rate belongs in the last row?

**Fictional review · DEMO · 30 December 2026**

All records, events and dates in this exercise are illustrative. No real study, institution or individual is involved.

[Bulletin](bulletin.tsv) · [Correction notice](notice.txt) · [Source inventory](sources.tsv) · [Findings register](findings.tsv)

## Question and decision rule

The same **70%** appears twice in a signal bulletin. Does each value follow from its row label? We chose this example because unequal station sizes let us distinguish two weighting rules. We examined both station rows, both summaries and the sole notice supplied with the exercise.

Treat the counts as exact, the two stations as disjoint and every scheduled signal as eligible. Use the nearest whole percentage point, rounding halves upward. Start with the bulletin alone. Use the correction notice only after calculating both rates from the counts.

**Controls.** West gives 9/10 = 90% and East gives 15/30 = 50%. Both match the bulletin. If West had received 8 signals instead of 9, the overall rate would be 23/40 = 57.5%, rounded to 58%. A check that still accepted 60% would miss this change.

## DEMO-01

**Consistent · False alarm resolved.** A first pass compared the station mean with 24/40 and flagged a ten-point difference. The label in row 4 gives each station one vote. The arithmetic mean is (90% + 50%) / 2 = **70%**. We withdrew the alert. The different numbers of scheduled signals explain why the pooled rate differs.

## DEMO-02

**Discrepancy · Original bulletin.** Row 5 gives the rate for all scheduled signals. The counts sum to 9 + 15 = 24 received out of 10 + 30 = 40 scheduled. That gives **60%**. The printed value is **10 percentage points higher**. Weighting the individual rates by their schedules gives the same answer, (10 × 90% + 30 × 50%) / 40 = 60%.

The printed value equals the station mean. This makes a weighting mix-up plausible. We would need the original worksheet to determine how the value was produced.

## DEMO-03

**Published correction · Simulated notice.** Lines 3–5 of the [notice](notice.txt) change only the overall rate to 60%. Both revised summaries now agree with the counts. We retain DEMO-02 to identify the problem in version 1.

## DEMO-04

**Open question · Historical decision.** Under the rule in lines 7–8, a delivery rate below 65% triggers a flag. Applying that rule to 60% triggers it. Applying it to 70% does not. A dated decision log with the input value would tell us what happened. Repeating the arithmetic cannot answer that question.

## Replay

From the repository root run `python3 -B verify.py` with Python 3.10 or later. The [script](../verify.py) checks source hashes, table structure, station counts, the two aggregation rules, the altered-count control and the threshold comparison. It uses exact fractions. The two formulas use the same source counts. Their agreement cannot verify the underlying observations.

AI assisted with the fictional materials, code and explanation. The arithmetic is shown above for independent inspection. No external review or correspondence occurred.

## Revision history

The [machine-readable history](history.tsv) preserves the initial error and the revised assessment. The [exercise](worksheet.md) demonstrates why a mean of rates should be held for separate review.

| Illustrative date | ID | Change and reason |
|---|---|---|
| 2026-12-28 | DEMO-01 | Initial alert after applying the pooled denominator to both rows. |
| 2026-12-29 | DEMO-01, DEMO-02 | Withdrew the first alert after rereading the row labels. Retained the discrepancy in the last row. |
| 2026-12-30 | DEMO-03, DEMO-04 | Added the notice and separated the effect of the rule from the unknown historical decision. |
