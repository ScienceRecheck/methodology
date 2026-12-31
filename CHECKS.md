# Practical checks

[Review protocol](METHOD.md) · [Worked example](example/review.md) · [Charter](CHARTER.md)

Use the smallest test that can distinguish the explanations. Document why its precision and controls fit this question. The examples below illustrate choices a reviewer can make.

## Locate the evidence in a PDF

For a local PDF named `paper.pdf`, these optional commands use Poppler to inspect page 3. Run them in a fresh private directory with a copy of the input. They write a text extraction and a page image.

```bash
pdfinfo paper.pdf
pdftotext -layout -f 3 -l 3 paper.pdf page-3.txt
pdftoppm -f 3 -l 3 -r 200 -singlefile -png paper.pdf page-3
pdfimages -f 3 -l 3 -list paper.pdf
```

Compare `page-3.txt` with `page-3.png`. Record the renderer version, resolution and page number. A text layer may omit a minus sign or reorder columns. If a scan needs OCR, record the language model and check critical characters visually. A list of embedded images can miss vector plots.

## Tables and reported statistics

Start with [two independent readings](SCREENING.md). Use the offline checker for supported relationships and keep a separate record of missing inputs. Test the checker against a valid case and a deliberately altered one, as in the [practice exercise](example/worksheet.md).

1. Copy the row and column headings with the values. Verify the denominator, exclusions, units, weights and whether the inputs are nominal settings or observations. Check totals and at least one nearby value.
2. Write the formula symbolically. Calculate with full available precision and round only at the end. Report the signed difference with units. For percentages, distinguish percentage points from relative change. A relative error needs a specified, nonzero baseline.
3. If inputs were rounded, propagate the plausible input ranges. For example, an input printed as 2.0 to the nearest tenth could span about 1.95 to 2.05. Recalculating with 2.0000 alone can overstate a conflict. Treat measurement uncertainty separately.
4. Reverse a suspected ratio, change the weights or use a second formula only as an explicit alternative. Check whether it explains other rows. A numerical fit cannot identify which spreadsheet or code produced the result.

**Control.** Equal group sizes can hide a weighting error. Include groups of unequal sizes and different rates, as in the [signal example](example/review.md).

## Equations and simulations

- Preserve the printed expression before proposing a correction. Track signs, dimensions, indexing, repeated terms, boundary conditions and normalization. Test a limiting case, such as a constant field or a system small enough to enumerate.
- Substitute the claimed solution into the governing equation. Report the residual and which terms an approximation drops. Check whether the paper claims exactness or specifies a regime of validity.
- For numerical work, record initialization, time and space steps, precision, stopping rules and parameter search. Refine the grid or step and compare with a different method. Report the change beside the discrepancy. Two solvers using the same incorrect equation can agree.
- For stochastic runs, report the number of independent runs, seed policy, summary statistic and uncertainty. Replaying a seed and repeating the sampling experiment answer different questions.

**Control.** If the proposed correction changes a coefficient, choose one input where the term vanishes and another where it dominates. Check which downstream calculation actually uses that coefficient.

## Figures and images

1. Inspect both rendered pages. Locate the panel, axes, units, legends, source credit and stated conditions. Separate page decorations, masks, repeated image objects and diagrams of a shared apparatus from the result under review.
2. Record whether you compared file bytes, decoded pixels, rendered crops, vector paths or values read from the axes. Record page size, crop box, resolution, color conversion, alignment, interpolation and any rotations or reflections tried.
3. Calibrate coordinates from the frame and tick marks independently of the points being compared. Check linear versus logarithmic axes, reversed axes and different units. Report residuals in drawing units and, when possible, physical units.
4. Repeat the comparison after trimming borders and excluding labels or a uniform background. Shift the trace by one sample or compare a neighboring panel. If that scores just as well, the method cannot resolve that difference.

**Limit.** Two plots can agree to drawing precision after rescaling. Establishing shared raw observations requires evidence linking the plots to the original records. An image transformation alone cannot establish deception.

## Text, attribution and version history

Use the [multilingual comparison guide](COMPARISON.md) to preserve translated concepts, dated passages and aligned figure values. Check matches in the original language and record who reviewed the translation.

- Build a timeline with dates for submission, revision, publication, deposit and correction where available. A later source archive may differ from the published version. Check the actual earlier page before making a claim about priority.
- Describe tokenization, treatment of accents and ligatures, line-break repair, case folding and exclusions. Save the original page locations. Inspect matches in context, including bibliography, titles, affiliations and standard technical phrases.
- Report the longest uninterrupted match separately from matching words in order with gaps. With tokens `red blue green` and `red new blue green`, the longest uninterrupted match is two tokens. Three match in order with a gap. State if the passage was selected after scanning.
- When reporting coverage, count each covered position once and give each document's denominator. Report the number of pairs searched. Try a known related version and an unrelated work using the same vocabulary.
- Compare bylines, quotations, captions, nearby credit, references and shared earlier sources. Credit for an idea, wording, data and a figure can differ. Identify the exact scope of any missing attribution and where you searched.

**Limit.** A text score can help locate a passage. It cannot settle authorship, permission or intent. Exact matching also misses paraphrases, translations and recognition errors.

### A reproducible first pass for text

One possible screening rule is to apply Unicode NFKC, lowercase the text, strip soft hyphens and repair line-break hyphenation while retaining a map to the original pages. Split into letter runs and decimal numbers. Look for identical windows of 12 tokens with at least seven distinct tokens and at least five words of three or more letters. Extend each hit in both directions until the first mismatch. Merge duplicate runs and save both document IDs, page ranges, zero-based token offsets and lengths.

This rule favors longer literal matches. Record which punctuation and decimal separators your tokenizer accepts. Examine a sample of shorter matches and report how the results change under another window length. Keep references and affiliations identifiable so they can be reviewed separately.

## Data provenance

Trace identifiers from source observations through exclusions, transformations and analysis to the reported output. Check duplicates against repeated measurements, shared controls, rounding, censoring and known export artifacts. Record which files genuinely come from independent sources.

When a step is missing, name it. A useful conclusion might be “the plotted values agree after conversion, but we lack the run identifiers needed to compare the underlying experiments.” See the [evidence standards](CHARTER.md) before drawing a wider conclusion.
