# Fictional transcription exercise

Read [the bulletin](bulletin.tsv) and the table below before opening the sample answers. All rows are fictional. Some values have been deliberately changed. Each reader should independently fill a separate copy of the [reading sheet](../templates/reading.tsv). See [the rule definitions](../SCREENING.md#choose-a-supported-relationship).

## Bulletin

Use source S01. Name the first two rates WEST and EAST, the station mean MEAN and the combined rate POOLED. Use TOTAL for the sum of received counts. Locations count the header as row 1. Use `weighted` for the station mean to leave it to the manual calculation.

## Practice table

Use source Fixture and locations row 1 through row 12. Counts are unweighted. Parts are disjoint and exhaustive. For samples of zeroes and ones, report the mean and sample SD. The z tests use the standard normal distribution and two tails.

| Row | ID | Observation |
|---:|---|---|
| 1 | A01 | Two groups of 7 and 9, total 15 |
| 2 | A02 | 1 of 3, 33.0% |
| 3 | A03 | 14 of 301, 4.6% |
| 4 | B01 | n = 10, mean 0.50, SD 0.53 |
| 5 | B02 | n = 10, mean 0.50, SD 0.90 |
| 6 | B03 | n = 10, mean 0.47, SD 0.51 |
| 7 | Z01 | z = 1.96, p = 0.050 |
| 8 | Z02 | z = 0.50, p = 0.003 |
| 9 | Z03 | z = 1.96, p = 0.025 |
| 10 | Z04 | z = 2.50, p < 0.05 |
| 11 | D01 | 1 of 4, 25.0% |
| 12 | D02 | 1 of 4, 25% |

## Check your work

The bundled files deliberately differ for D01 and omit D02 in one reading. Two correct independent readings of the original table should resolve both cases.

| Outcome in the bundled exercise | IDs | Interpretation |
|---|---|---|
| Fits | WEST, EAST, TOTAL, B01, Z01 | All five are controls. Five ones and five zeros yield a sample SD of about 0.527. |
| Review | POOLED, A01, A02, B02, B03, Z02 | Expected failures. The groups sum to 16. One third rounds to 33.3%. No set of ten binary responses fits B02 or B03. A two-sided z of 0.50 gives p near 0.617. |
| Review with an alternative | A03, Z03 | 4.651…% might have been rounded twice, first to 4.65% and then to 4.6% with half-even rounding. The p in Z03 fits a one-sided calculation. Check the stated rounding and test policy before drawing a conclusion. |
| Skip | MEAN, D01, D02, Z04 | Different weighting, disagreement, missing reading and unsupported inequality, respectively. |

The expected outcomes are checked by [the regression tests](../tests/test_screen.py). These cases were designed alongside the software. An independent validation set remains needed to estimate performance on published papers.
