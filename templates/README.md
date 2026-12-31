# Start a review

Copy [review.md](review.md), [sources.tsv](sources.tsv) and [findings.tsv](findings.tsv) to an empty working directory. Keep source files and personal notes outside public version control. The commands below use the repository's ignored `reviews/` directory and stop if the chosen name already exists.

```bash
mkdir -p reviews
mkdir reviews/first && cp templates/review.md templates/sources.tsv templates/findings.tsv reviews/first/
```

Complete the [review](review.md) in plain English. For a small review one note can cover the whole calculation. For a larger one, link each ID to the script, saved output, exact source location and revision history. See the [completed example](../example/review.md).

## Source inventory

Use one row per version of each file. Keep the header unchanged. Save both tables as UTF-8 TSV with a single tab between fields, one record per line and no embedded tabs or newlines. Store identifiers as text.

| Column | Meaning |
|---|---|
| `id` | Unique source key such as `S01`. Use letters, digits and hyphens. |
| `title` | Citation or short title that distinguishes the source. |
| `version` | Edition, release, revision or other version identifier. |
| `locator` | Public URL, persistent identifier or relative filename for an included source. Omit private paths and access tokens. |
| `accessed` | Date consulted in YYYY-MM-DD format. |
| `sha256` | Lowercase SHA-256 digest of the original bytes. Use `unavailable` if you lack the file and explain why in the review. |

To compute the digest locally, substitute the name of the preserved file. On systems with `sha256sum`, run `sha256sum path/to/file`. A digest identifies a copy. It does not authenticate its contents or its origin.

## Findings register

Use one row per current question. Retain the same ID across revisions. Preserve earlier readings and dates in the review.

| Column | Meaning |
|---|---|
| `id` | Stable finding key such as `TEST-01`. Use a separate key for a distinct question. |
| `status` | One of the seven [outcomes](../METHOD.md#5-record-a-bounded-conclusion), in lowercase. |
| `sources` | Source IDs separated by spaces. |
| `location` | Precise page, equation, figure, row or line for each source. |
| `observation` | What the check showed, including units or counts. |
| `limitation` | What remains uncertain, including a plausible alternative if relevant. |
| `test` | How to repeat or challenge the assessment. |

## Check the records

After adding at least one source and one finding, run this from the repository root.

```bash
python3 -B verify.py reviews/first
```

This checks fields, identifiers, references, dates, status labels and digest format. It reads the two tables and an optional history. It never follows a locator or sends data. Verify the source bytes separately. Passing the checks cannot validate an interpretation. Without a directory argument the tool also checks the bundled fictional source files and repeats the example calculation.

## Correction history

Copy [history.tsv](history.tsv) into your review when ready to record every current finding. Use the same seven statuses as the findings register. Append a row for every decision in date order within that finding. Preserve earlier versions with version control or dated snapshots.

| Field | What to enter |
|---|---|
| event, date, finding | Unique event ID, YYYY-MM-DD and a finding ID. |
| previous, status | Previous and new status. Start each chain with a dash in previous. |
| disposition | Start with `initial`. Then use `rechecked` for the same status, `revised`, `false alarm` for a resolved consistent result, or `withdrawn` when retracting an earlier claim. |
| alternative, test, evidence | Explain the competing reading, discriminating test and evidence, with locators and the reason for the change. |

The verifier checks chronology, links, continuity and agreement of final statuses with the register. A file alone cannot prove that events were never removed. See the [fictional history](../example/history.tsv).

## Additional working files

- Give each reader a separate blank [reading](reading.tsv) and the [instructions](../SCREENING.md). Save the comparison output privately.
- Record explanations in [challenge.md](challenge.md). Keep unsuccessful attempts and the conditions for reopening an issue.
- Pair [items.tsv](items.tsv) with [glossary.tsv](glossary.tsv) for [cross-language comparisons](../COMPARISON.md).
