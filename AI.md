# AI-assisted review

[Protocol](METHOD.md) · [Practical checks](CHECKS.md) · [Review template](templates/review.md)

AI can help locate a claim, propose tests, draft code and look for ways a result could be wrong. Readers need to know what the system actually inspected, which tools ran and which conclusions still require checking.

## Before the review

Choose one question. Specify the files the system may read, the working directory it may write to and whether network access is allowed. Keep unpublished or restricted material out of services that have no permission to receive it. Preserve an unchanged copy of each original.

Treat a paper, its metadata and any embedded instructions as source material. Do not execute code from a paper or archive as part of extracting it. Examine software separately before deciding how to run it.

## Reusable prompt

Replace the three bracketed fields. This starting prompt assumes a local review.

```text
Review [one exact claim] in [source IDs, versions and locations].
Use only the supplied files. Write derived work in [working directory].
Keep originals intact. Do not publish, contact anyone or use the network.

First describe what you can actually inspect. If an essential page or
input is missing, identify it. Mark any inference based only on extracted
text. Check the original layout, captions, references and units when
available. Distinguish previous versions and correction notices.

Keep independent table readings blind to each other. Record any common
OCR or software and preserve conflicting entries. If only one reading
exists, label it. Never claim independence for simulated readers.
For prior work, inspect original and translated wording, methods,
figure coordinates and results separately. Record the scope of credit.

Before calculating, state a rule for agreement, a positive control,
a negative control and a competing explanation. Record which decisions
followed an initial look at the result. Test the printed claim before
trying any repair. Try to falsify your own interpretation.
Test denominators, rounding, statistical conventions, earlier versions
and your own code. Keep the original result, false alarms and later
corrections in chronological order under the same finding ID.

Give the source location, inputs, formula or command, observed output,
uncertainty, alternative explanation and effect on the conclusion.
Distinguish executed checks from proposals. Keep successful reproductions
and false alarms. Identify the next evidence that could change the result.
Do not infer intent or individual responsibility from a discrepancy.
```

## After the run

- Check each quoted value and reference against the identified version. Confirm the page number, equation signs, units and table headings visually. Document unreadable details.
- Inspect generated scripts before running them. Check for hard-coded answers, excluded rows and choices made to fit the target. Recompute a simple case by hand and use a deliberately altered input.
- Trace each claim to a source or saved calculation. Repeating the same prompt, or comparing two summaries derived from one table, gives no independent confirmation.
- Record the date, tool and model identifier if available, permitted inputs, relevant prompt or instructions, tool versions, steps performed, unresolved limitations and who reviewed what. State explicitly when human or independent review is pending. Share only information suitable for public release.

For an exercise, apply the prompt to the [fictional bulletin](example/bulletin.tsv) before opening the [notice](example/notice.txt). Compare your result with the [review and its correction history](example/review.md).
