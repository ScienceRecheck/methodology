# Release history

## 1.1.0 · 2026-12-31

**Check a table twice, trace earlier work across languages and keep a visible record when a conclusion changes.** This release adds two offline tools and a correction history to the ScienceRecheck review method.

### What changed

- Compare two independently prepared transcriptions. Rows with missing or conflicting readings are set aside with an explanation.
- Test counts, percentages, binary means and sample standard deviations, and two-sided normal z tests at the precision shown.
- Challenge each alert against alternative explanations, including weighting, double rounding, statistical conventions and earlier corrections.
- Compare texts, methods, aligned figure values and results across languages with a reviewer-supplied glossary.
- Practice on fictional examples with seeded errors, valid controls and ambiguous cases. Keep false alarms and withdrawals in a dated history that is checked against the current register.

### Try it

Download `ScienceRecheck-methodology-v1.1.0.zip` and `SHA256SUMS`. On Linux, run `sha256sum -c SHA256SUMS` in the download directory to check the named archive. Extract the ZIP and run the following commands from its top-level directory with Python 3.10 or later. No additional packages, API key or network access are required.

```bash
python3 -B verify.py
python3 -B screen.py example/reading-A.tsv example/reading-B.tsv
python3 -B compare.py example/items.tsv example/glossary.tsv
python3 -B -m unittest discover -s tests
```

The example screens 17 rows. Five fit, eight need review and four are skipped. The multilingual exercise returns four candidates from eight eligible pairs. The tools identify questions for a reviewer. Independent reading, source inspection and evidence of intent remain separate matters.

### Compatibility

Existing two-register reviews still work. Add the optional history when you want automated revision checks. The release includes the method and fictional examples only. It makes no changes to any published scientific assessment.

[Table guide](https://github.com/ScienceRecheck/methodology/blob/v1.1.0/SCREENING.md) · [Multilingual guide](https://github.com/ScienceRecheck/methodology/blob/v1.1.0/COMPARISON.md) · [Changes since 1.0.0](https://github.com/ScienceRecheck/methodology/compare/v1.0.0...v1.1.0)

## 1.0.0 · 2026-12-30

First [tagged edition](https://github.com/ScienceRecheck/methodology/tree/v1.0.0) with the charter, review protocol, practical checks, AI guide, record templates and fictional signal bulletin.
