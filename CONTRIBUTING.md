# Contribute a check or correction

This repository is for the review method, its templates and the fictional exercise. We welcome a counterexample, a successful independent replay, a clearer control or a correction. For a finding in a separate published review, use that review's response channel and stable ID.

## Open an issue

Use a factual title. Give the file, heading, version or commit and the smallest example that shows the problem. Include the expected result, what you observed, relevant settings and what would change your interpretation. Describe the effect on the conclusion. Explain any relevant competing interests and use of AI.

Issues and pull requests are public. Use synthetic data or public references you can share. Keep private documents, personal details, credentials, confidential correspondence and allegations about individuals out of this repository. Read the [charter](CHARTER.md) before posting.

## Suggest a change

1. Edit the method or example in English. Preserve source identifiers and existing finding IDs. Describe any changed conclusion in the revision history and update summaries that rely on it.
2. If a change affects a calculation, include a case that works and a case that would expose a mistake. Keep the example offline and reproducible with standard Python.
3. Run these commands from the repository root with Python 3.10 or later.

```bash
python3 -B verify.py
python3 -B screen.py example/reading-A.tsv example/reading-B.tsv
python3 -B compare.py example/items.tsv example/glossary.tsv
python3 -B -m unittest discover -s tests
```

Include the commands and results in your pull request. Confirm which files you are sharing and that you can contribute them under the [MIT License](LICENSE).

## How to resolve a challenge

Repeat the proposed test under the same conditions. If the evidence changes a finding, make the correction as visible as the earlier claim. Give the ID, date, old reading, revised reading, reason and a link to the decisive evidence. If an interpretation is still disputed, describe the alternatives and the next test. State whether the challenge received independent review.

For the record format see [templates](templates/README.md). For an example of withdrawing a false alarm see [DEMO-01](example/review.md#demo-01).
