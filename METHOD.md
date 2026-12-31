# How to review a published claim

[Overview](README.md) · [Practical checks](CHECKS.md) · [Review template](templates/review.md) · [Worked example](example/review.md)

A review should leave another reader able to find the claim, repeat the test and tell what would change your mind. For a single calculation, a short note and the source page may suffice. A collection of papers also needs a record of what you did and did not examine.

## 1. Define the question

Write down the claim in testable terms. Specify the quantity, population, conditions, units and direction of comparison. State why you selected it. If an automated search or a surprising result prompted the review, say so.

Before the decisive test, specify the rule for agreement and why it fits the precision of the evidence. Include a known case that should pass, a deliberately different case that should fail and a plausible explanation that would overturn your initial reading. Mark exploratory choices made after seeing the results.

> **Example.** Does the reported delivery rate equal the fraction of all scheduled signals received, rounded to the nearest percentage point? A definition that gives each station equal weight would change the calculation.

## 2. Identify the exact evidence

- Give each version a stable source ID in a [source inventory](templates/sources.tsv). Record the title, public locator, version, date consulted and SHA-256 of the bytes examined. A DOI may identify several versions. Confirm the title and byline on the document itself.
- Preserve the original separately from extracted text, OCR, crops and calculations. Keep external comparisons distinct from the original collection. If a link later returns different bytes, record a new source and compare the copies.
- Locate the claim by PDF page counted from 1, including covers, plus the printed page or stable section, figure, panel, equation or table cell. For code, give a commit and file with line numbers. For data, give the sheet or table, key and column.
- Check for corrections, retractions and later versions. Log the service, query, date, limitations and any notice found. Verify which version it covers. An empty search leaves open the possibility of an unindexed correction.

Read the rendered page, its caption, footnotes, definitions and references. Compare the extraction with the original, especially signs, exponents, column order and subscripts. If you cannot read a critical detail, record the limitation.

For table checks, have two readers independently enter the same relationships from the original pages. Keep the two files separate until both are complete. [Compare the readings](SCREENING.md) and preserve disagreements before adjudication. If only one reading is available, mark the evidence preliminary.

## 3. Report the scope of the search

For prior work, search in the languages of the sources and likely predecessors. Record both original terms and translations. Compare wording, methods, figures and numerical results as distinct questions. Retain the [glossary and dated comparisons](COMPARISON.md) and examine the actual sources of every candidate.

For a collection, state how sources entered the inventory, which were excluded and why. Group versions of one work and identify common data or authors. Keep separate counts of files, works, pages, pairs screened, alerts, items inspected by a person and claims actually tested. Record missing files and failed extractions.

For a similarity search, save the normalization rules, thresholds, coordinates and software versions. Test the screen on known matches and on unrelated examples with similar formatting. Inspect some results just below the cutoff. Report any missed controls. A targeted selection cannot estimate the prevalence of errors or misconduct.

## 4. Try to disprove the initial reading

Complete a [challenge record](templates/challenge.md) for each unresolved alert. Check transcription, versions, weighting, statistical assumptions, rounding and your own implementation. If one explanation survives, say what evidence would distinguish it from the alternatives.

Choose a [check suited to the evidence](CHECKS.md). Work from the printed definitions first. Keep proposed repairs in a separate calculation. Change one assumption at a time and record how much the result moves. Include negative results and failed approaches that affect the interpretation.

For each test, preserve inputs, commands, tool versions, parameters, random seeds where relevant, expected output and measured residuals. Explain which steps required judgment. Document any [AI assistance](AI.md). When possible, derive a second prediction by a different route. Two tables exported from the same calculation share its errors.

If a control fails, investigate that failure before interpreting the target. If two explanations still fit, name the observation that could distinguish them. Stop when further runs would only repeat the same evidence.

## 5. Record a bounded conclusion

Give each question a durable ID in the [findings register](templates/findings.tsv). Separate the observation, possible explanations, implications and remaining uncertainty. Choose one outcome per question. These labels describe evidence, with no ranking of severity.

| Outcome | Use when |
|---|---|
| `consistent` | The specified test agrees within the stated tolerance. Record the scope and any apparent mismatch you resolved. |
| `discrepancy` | A located claim conflicts with a reproducible check under the documented assumptions. Give the direction and size of the difference. |
| `open question` | Missing evidence or competing interpretations prevent a decision. State the next useful test. |
| `attributed reuse` | The material recurs and you can locate the relevant credit. Identify the scope of the credit. |
| `typesetting error` | Context or a second source resolves a specific printing error. Show how to recover the intended reading. |
| `published correction` | A linked public notice addresses this claim. Identify exactly what it changes. |
| `document limitation` | The available copy prevents the test, for example because a graph is missing or illegible. |

A correction can coexist with a discrepancy in an earlier version. Link their IDs. If a figure is credited but its caption differs, ask separate questions about attribution and accuracy. Record a false alarm explicitly, including the control that resolved it. See [DEMO-01](example/review.md#demo-01) for an example.

## 6. Check what follows

Trace the disputed value into the next formula, plot or decision. Compare the printed and proposed values with all other assumptions held fixed. Say which conclusions change, which survive and which you cannot evaluate. Distinguish the effect of a hypothetical substitution from evidence that the original analysis used that value.

Before release, rerun the documented steps in a clean directory. Check links and version identifiers, compare results with saved outputs and review what the archive and Git history expose. Share only material that can be made public. Follow the [charter](CHARTER.md) for serious allegations, privacy and responses.

## 7. Make corrections visible

Keep a [dated history](templates/README.md#correction-history), including resolved false alarms. Append each decision and link its evidence. Run `verify.py` to check the chain against the current register when a history is present.

For a challenge, reproduce the proposed test and record both interpretations. Keep the ID, date the change, identify the decisive evidence and update the register, review and all summaries together. Mark withdrawn claims clearly. Preserve earlier reasoning without leaving a stale headline in place.

Record what would justify reopening a paused review, such as a dated source file, an independent derivation or an original dataset. [How to contribute a correction](CONTRIBUTING.md).
