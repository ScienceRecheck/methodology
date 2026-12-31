# Compare work across languages

[Method](METHOD.md) · [Comparison sheet](templates/items.tsv) · [Glossary](templates/glossary.tsv) · [Challenge record](templates/challenge.md)

Did two teams reach similar results independently, adapt a method with credit, use a common dataset or reproduce the same wording? Track these questions separately. Each calls for different evidence.

## Run a small example

```bash
python3 -B compare.py example/items.tsv example/glossary.tsv
```

Ten fictional [items](example/items.tsv) and a [glossary](example/glossary.tsv) in English, French and Spanish produce eight eligible pairs and four candidates. The program compares dated records that you select. It has no search service, automatic translator or image recognition component.

| Pair | What the program finds | What the reviewer should check |
|---|---|---|
| T1 and T2, text | Two concepts in a different language | The digest credits the original page. Compare the full passage, quotation marks, author list and translation credit. |
| M1 and M2, method | Median and three nights | A short standard method can occur independently. Compare unusual choices, equations, order of operations and prior sources. |
| F1 and F2, figure | Four exact values, including 5,5 and 5.5 | The later note credits the original figure. Inspect the panel and underlying observations before deciding what was reused. F3 has identical digits on a different axis and receives no numerical match. |
| R1 and R2, result | Shared concepts with a one-point difference in the last coordinate | Establish which nights and observations were included. The difference may reflect an updated series. A missing local credit alone leaves provenance open. |

T3 mentions rain but lacks a second matching concept. Check this near miss to understand what the threshold excludes. The examples demonstrate behavior on short, curated passages. They cannot measure the prevalence of reuse.

## Find and prepare the sources

1. List terms in each source language, translated phrases and competing technical names. Search by unusual combinations of assumptions, example numbers and distinctive labels. Follow cited and citing works, including in other languages. Record the query, index, language, date, limits and unsuccessful searches.
2. Check original pages, author lists, affiliations, captions, notes, reference lists, corrections and licenses. Distinguish submission, deposit, translation and publication dates. Use one documented date basis for the comparison and give each version its own source ID. If chronology is uncertain, report the uncertainty and set the item aside until dated.
3. Preserve the wording and a separate translation with a note on who made or checked it. Have a competent second reader assess uncertain translations. Record any common predecessor, including the possibility of a shared instrument or public dataset.
4. Choose related and unrelated controls in advance. Include examples that share technical vocabulary but differ in method and plots that share a shape but have different units. Review pairs below the threshold and plausible missed synonyms.
5. Link a reviewed pair to the source records and [challenge record](templates/challenge.md). Report evidence for and against each explanation. A candidate is a starting point for inspection. A percentage of matching concepts cannot measure plagiarism.

## File conventions

Both files use UTF-8 TSV with a header, unique IDs, one row per item and no blank fields. Use the same language labels in both files. Use a short excerpt or description permitted for the review. Do not publicly redistribute restricted text.

| File | Fields |
|---|---|
| [Glossary](templates/glossary.tsv) | `id`, `language`, `expression`, `concept`. Assign the same concept label to equivalent expressions. Keep one sense per phrase in each language, and document uncertain mappings separately. |
| [Items](templates/items.tsv) | `id`, `source`, `date` (YYYY-MM-DD), `language`, `location`, `kind` (text, method, figure or result), `text`, `credit` (what you found and where), `axis`, `values`. |

For a numerical comparison, give the ordered values as space-separated decimals. A comma or period is a decimal mark. Use a common axis ID only after checking the quantity, units, sample, origin, scale, tick spacing and order. Preserve the original numbers and any conversion. Otherwise use a dash for both axis and values. The maximum difference is reported in the supplied units as an exact fraction. For curves read from a plot, record digitization uncertainty separately and perturb the calibration to test stability.

## How candidates are selected

[compare.py](compare.py) normalizes Unicode with NFKC, folds case, keeps accents and compares contiguous word sequences using the supplied glossary. Pairing is restricted to different source IDs and the same kind. A pair is retained when it has at least two distinct shared concepts or an identical series of at least three values on a common axis. Aligned differences are also reported for concept matches. Dates determine display order only. Ties are labeled. Credit notes are carried through without judging their adequacy.

The output lists items lacking glossary coverage for their language. A supplied language may still have missing vocabulary. Exact phrase matching can miss inflections, paraphrases and unsegmented scripts. The algorithm compares all eligible pairs and is intended for focused excerpts. Preserve the inputs, glossary, software revision and output with your review.
