# Check a table from two independent readings

[Review protocol](METHOD.md) · [Blank reading](templates/reading.tsv) · [Practice sheet](example/worksheet.md) · [Worked review](example/review.md)

A result can agree with the numbers on the page even when the original data were coded incorrectly. Check the printed relationships first. Compare them with underlying records separately.

## Try the exercise

```bash
python3 -B screen.py example/reading-A.tsv example/reading-B.tsv
python3 -B screen.py example/reading-A.tsv example/reading-B.tsv --json
```

The exercise has **17 rows**. Five fit, eight need review and four are skipped. The [first](example/reading-A.tsv) and [second](example/reading-B.tsv) files simulate two readers, with a missing entry and a difference in precision. They were prepared together for testing. No independent review is claimed.

In the last bulletin row, 24/40 gives 60%. Only 28/40 could round to the printed 70%. Another row reports a mean of rates. It is skipped because the denominator rule differs. See [the calculation that resolves the false alarm](example/review.md#demo-01).

## Collect two readings

1. Give each reader the same dated original, page range, blank file and stable row IDs. Let each inspect the table, caption and notes independently. Hide the other reading, earlier alerts and proposed answers. Preserve both originals separately before reconciliation. Record the source digest, date, method and any common extraction software. Two copies of one OCR result share its errors.
2. Use one reader ID per file. Each row represents one relationship. Use a source ID from your inventory and a precise locator such as page, table, row and column. Keep signs, decimal places and trailing zeros. Use a dot or comma as decimal separator, no grouping, and omit the percent sign. Use a dash for an unreadable or unused cell. Record units, the population and any exclusion rule in your review.
3. Run the commands above with your two paths. The checker joins by ID regardless of order. It requires two distinct files and reader labels. It cannot establish independence. When only one reading exists, retain it as preliminary evidence. Never duplicate it to obtain a score.
4. Save the JSON privately with both readings, input hashes, reasons and totals. Check the source again for missing rows, disagreements or an incompatible interpretation. Preserve the disagreement, obtain a fresh reading and record the reason for each resolution. Repeat the calculation independently before making a finding.

The TSV header is `id reader source location check a b c`, separated by tabs. IDs are unique within each file. Except for the reader, every field must match after trimming surrounding whitespace. Unsupported cases and conflicting cells count as skips. A malformed file or repeated ID stops the run. A completed run exits successfully even when review items remain.

## Choose a supported relationship

| Check | a | b | c | Assumptions |
|---|---|---|---|---|
| `percent` | count k | denominator n | printed percent | Unweighted count, explicit denominator, nearest rounding. |
| `parts` | first count | second count | total | Two disjoint, exhaustive groups, exact counts. |
| `binary` | n | mean | sample SD | Unweighted values coded 0 or 1, n ≥ 2, sample variance with divisor n − 1. |
| `z_two` | signed z | printed p | - | Unadjusted, two-sided standard normal test with equality. |
| `unknown` | any | any | any | Hold for manual review when the method or denominator is unclear. |

Values rounded to the nearest displayed unit get half a unit on either side. Both ties are allowed. For example, 33 and 33.0 imply different intervals. A percent check uses exact rational arithmetic and independently solves for the possible integer counts. A second calculation allows one extra rounding step and keeps any resulting alert visible.

For binary observations, k ones give a mean of k/n and a sample variance of k(n − k)/(n(n − 1)). The checker finds the integer counts allowed by the mean, then tests whether any of their variances fits the squared SD interval. It uses symmetry around n/2. Tests compare it to enumerating every count in small samples.

For a two-sided z test, p = erfc(|z|/√2). The absolute z interval gives the largest and smallest compatible p. A positive gap up to 10⁻¹⁴ is held for review as a numerical skip. The checker skips intervals extending above |z| = 10 and inputs with more than 12 decimal places. It flags a possible one-sided reading separately. A t test, an adjusted p or an inequality requires a different calculation.

## Try to explain each alert

Save one [challenge record](templates/challenge.md) per question. For each explanation, write the prediction first and test it against a neighboring row or a second version. Preserve the failed tests too. See [the completed station example](example/challenge.md).

| Possible explanation | Discriminating check |
|---|---|
| Extraction or transcription | Read the signs, columns, exponents, footnotes and page breaks from the original in a different order. |
| Wrong population | Reconcile missing observations, duplicates, weights, exclusions and subgroup totals. |
| Different precision | Propagate rounded inputs. Test truncation or double rounding if the reporting process allows it. |
| Different statistical method | Separate SD from SE, population from sample variance, one from two tails, and adjusted from raw tests. |
| Different version or existing correction | Check the version history, supplements and correction notices. Identify which claims each revision covers. |
| Our own model is wrong | Repeat by another route on a valid control and an altered control. Identify exactly which assumption changes the result. |

A possible explanation earns a test. It does not establish what the authors did. Leave unresolved questions open. Record false alarms and corrections in [the history](templates/README.md#correction-history). Report how many cells, comparisons and independent reviews were actually completed.

## Calibration and credit

The [practice sheet](example/worksheet.md) and [tests](tests/test_screen.py) include known errors, correct rows and ambiguous cases. Before extending the tool, set aside unseen examples and inspect a sample of passing and skipped cases as well as alerts. Estimate missed discrepancies and false alarms only against independently assessed labels.

[Impossible numbers](https://github.com/faulty-data/impossible-numbers) inspired the dual reading, rounding and challenge procedure. ScienceRecheck implements its own checks in [screen.py](screen.py) with the Python standard library. The programs do not send data to external services.
