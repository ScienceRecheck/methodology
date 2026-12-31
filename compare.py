"""Find candidate parallels in dated passages with a reviewer-supplied multilingual glossary."""

import argparse
import json
import re
import unicodedata
from datetime import date
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from verify import require, table

GLOSSARY = "id language expression concept".split()
ITEMS = "id source date language location kind text credit axis values".split()


def words(text):
    normalized = unicodedata.normalize("NFKC", text).casefold()
    return tuple(re.findall(r"[^\W_]+", normalized))


def vocabulary(rows):
    phrases = {}
    for entry in rows.values():
        phrase = words(entry["expression"])
        key = entry["language"], phrase
        require(phrase and key not in phrases, f"Empty or duplicate glossary phrase {key}")
        phrases[key] = entry["concept"]
    return phrases


def concepts(item, phrases):
    tokens = words(item["text"])
    return {concept for (lang, phrase), concept in phrases.items()
            if lang == item["language"] and
            any(tokens[i:i+len(phrase)] == phrase for i in range(len(tokens)-len(phrase)+1))}


def series(item):
    if item["values"] == "-":
        return ()
    values = item["values"].split()
    require(all(re.fullmatch(r"[+-]?[0-9]+(?:[.,][0-9]+)?", v) for v in values),
            f"{item['id']}: expected space-separated decimals")
    require(item["axis"] != "-", f"{item['id']}: specify units and alignment")
    return tuple(Fraction(v.replace(",", ".")) for v in values)


def parallels(items, glossary):
    phrases = vocabulary(glossary)
    prepared = []
    missing = []
    languages = {language for language, phrase in phrases}
    for key, row in items.items():
        require(row["kind"] in {"text", "method", "figure", "result"}, f"{key}: unknown kind")
        if row["language"] not in languages:
            missing.append(key)
        prepared.append((date.fromisoformat(row["date"]), row, concepts(row, phrases), series(row)))
    prepared.sort(key=lambda t: (t[0], t[1]["id"]))
    candidates = []
    eligible = 0
    for (d1, x, cx, vx), (d2, y, cy, vy) in combinations(prepared, 2):
        if x["kind"] != y["kind"] or x["source"] == y["source"]:
            continue
        eligible += 1
        shared = sorted(cx & cy)
        aligned = bool(vx and len(vx) == len(vy) and x["axis"] == y["axis"])
        same = aligned and len(vx) >= 3 and vx == vy
        if len(shared) < 2 and not same:
            continue
        delta = max(abs(a - b) for a, b in zip(vx, vy)) if aligned else None
        candidates.append(dict(first=x["id"], second=y["id"], kind=x["kind"],
                               chronology="tie" if d1 == d2 else "earlier date first",
                               shared=shared, exact_series=same,
                               max_abs_difference=str(delta) if aligned else None,
                               credit_notes=[x["credit"], y["credit"]]))
    return dict(items=len(items), eligible_pairs=eligible, missing_language=missing,
                candidates=candidates)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("items", type=Path)
    parser.add_argument("glossary", type=Path)
    args = parser.parse_args()
    try:
        result = parallels(table(args.items, ITEMS), table(args.glossary, GLOSSARY))
    except (OSError, ValueError) as err:
        parser.exit(2, f"Input error: {err}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
