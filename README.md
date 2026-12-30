# ScienceRecheck · Methodology

**How can a reader tell whether a published result holds up?** Pick one claim, identify the exact source, and give someone else a test that could change your conclusion.

[Review protocol](METHOD.md) · [Worked example](example/review.md) · [Templates](templates/README.md) · [Charter](CHARTER.md) · [Corrections](CONTRIBUTING.md)

ScienceRecheck helps readers verify published science in the public interest. We investigate possible errors, plagiarism, manipulation and fabrication. We also document successful reproductions, evidence of proper attribution and false alarms. This repository shares the method. All example materials are fictional.

## Try a check by hand

Two stations report how many scheduled signals they received.

| Station | Received | Scheduled | Delivery rate |
|---|---:|---:|---:|
| West | 9 | 10 | 90% |
| East | 15 | 30 | 50% |

**Is 70% correct?** Give each station equal weight and you get (90% + 50%) / 2 = **70%**. Give each signal equal weight and you get 24 / 40 = **60%**. The [bulletin](example/bulletin.tsv) prints 70% for both. One row checks out. The other needs a correction.

The [review](example/review.md) shows how a reviewer can get this wrong, correct the record, and leave one question open. To repeat the arithmetic and check the records offline, run this from the repository root with Python 3.10 or later. No installation or network access is needed beyond Python.

```bash
python3 -B verify.py
```

## Start a review

| Your task | Where to start |
|---|---|
| Define a question and decide what would count as agreement | [Review protocol](METHOD.md) and [blank review](templates/review.md) |
| Recalculate a result, compare figures or examine attribution | [Practical checks](CHECKS.md) |
| Use AI to propose tests and check its work | [AI guide and reusable prompt](AI.md) |
| Track source versions, conclusions and limitations | [Record formats](templates/README.md) and [completed register](example/findings.tsv) |
| Challenge a conclusion or report a mistake in this method | [Contribution guide](CONTRIBUTING.md) |

**A discrepancy describes a result.** Identifying its cause, its consequences and anyone responsible requires separate evidence. The [charter](CHARTER.md) explains our standards for making and revising claims.

## Reuse and citation

The method, templates, example and code are available under the [MIT License](LICENSE). When citing the method, include the [project citation](CITATION.cff) and the Git commit you used. This edition was drafted with AI assistance.
