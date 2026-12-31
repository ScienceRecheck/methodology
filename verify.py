"""Check a review's TSV records offline or replay the fictional example."""

import argparse
import hashlib
import re
from datetime import date
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HISTORY = "event date finding previous status disposition alternative test evidence".split()
HEADERS = {
    "sources.tsv": "id title version locator accessed sha256".split(),
    "findings.tsv": "id status sources location observation limitation test".split(),
}
STATUSES = {
    "consistent", "discrepancy", "open question", "attributed reuse",
    "typesetting error", "published correction", "document limitation",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table(path, columns):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    require(lines and lines[0].split("\t") == columns, f"{path}: unexpected header")
    require(len(lines) > 1, f"{path}: no records")
    records = {}
    for number, line in enumerate(lines[1:], 2):
        where = f"{path}:{number}"
        cells = [v.strip() for v in line.split("\t")]
        require(len(cells) == len(columns) and all(cells), f"{where}: missing or extra field")
        key = cells[0]
        require(key not in records, f"{where}: duplicate key {key}")
        records[key] = dict(zip(columns, cells))
    return records


def check_history(path, findings):
    """Validate the chronological trail against each current finding."""
    events = table(path, HISTORY)
    last = {}
    dates = {}
    for event, row in events.items():
        key = row["finding"]
        require(key in findings, f"{event}: unknown finding {key}")
        stamp = date.fromisoformat(row["date"])
        require(stamp.isoformat() == row["date"], f"{event}: expected YYYY-MM-DD")
        require(stamp >= dates.get(key, date.min), f"{event}: event out of order")
        require(row["previous"] == last.get(key, "-"), f"{event}: broken history chain")
        require(row["status"] in STATUSES, f"{event}: unknown status")
        allowed = {"rechecked", "revised", "false alarm", "withdrawn"} if key in last else {"initial"}
        require(row["disposition"] in allowed, f"{event}: invalid disposition")
        if row["disposition"] == "false alarm":
            require(row["status"] == "consistent", f"{event}: unresolved false alarm")
        if row["disposition"] == "withdrawn":
            require(row["previous"] != row["status"], f"{event}: record the replacement status")
        if row["disposition"] == "rechecked":
            require(row["previous"] == row["status"], f"{event}: use revised for status changes")
        require(all(row[k] != "-" for k in ("alternative", "test", "evidence")),
                f"{event}: document the alternative, test and evidence")
        dates[key], last[key] = stamp, row["status"]
    require(last == {key: row["status"] for key, row in findings.items()},
            "History missing or inconsistent with current findings")
    return events


def check_records(folder):
    sources, findings = (table(folder / name, fields) for name, fields in HEADERS.items())
    for key in (*sources, *findings):
        require(re.fullmatch(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", key), f"Invalid ID {key}")
    for key, row in sources.items():
        require(re.fullmatch(r"[0-9a-f]{64}|unavailable", row["sha256"]),
                f"{key}: invalid SHA-256")
        stamp = row["accessed"]
        require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", stamp), f"{key}: expected YYYY-MM-DD")
        try:
            date.fromisoformat(stamp)
        except ValueError as error:
            raise ValueError(f"{key}: invalid date {stamp}") from error
    for key, row in findings.items():
        require(row["status"] in STATUSES, f"{key}: unknown status")
        refs = row["sources"].split()
        require(len(refs) == len(set(refs)), f"{key}: repeated source ID")
        for ref in refs:
            require(ref in sources, f"{key}: unknown source {ref}")
    if (folder / "history.tsv").exists():
        check_history(folder / "history.tsv", findings)
    return sources, findings


def percent(rate):
    """Round a nonnegative fraction to a whole percent, with ties upward."""
    return (100 * rate + Fraction(1, 2)) // 1


def replay(folder, sources, findings):
    files = {"S01": "bulletin.tsv", "S02": "notice.txt"}
    expected = {"DEMO-01": ("consistent", "S01"),
                "DEMO-02": ("discrepancy", "S01"),
                "DEMO-03": ("published correction", "S01 S02"),
                "DEMO-04": ("open question", "S01 S02")}
    require(sources.keys() == files.keys(), "Unexpected example inventory")
    for key, name in files.items():
        require(sources[key]["locator"] == name, f"{key}: wrong example locator")
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        require(digest == sources[key]["sha256"], f"{key}: source bytes changed")
    actual = {k: (v["status"], v["sources"]) for k, v in findings.items()}
    require(actual == expected, "Example status or source references changed")

    rows = table(folder / files["S01"], "metric received scheduled delivery_percent".split())
    require(list(rows) == ["West", "East", "Mean of station rates", "All scheduled signals"],
            "Unexpected bulletin row order")
    west, east, mean_row, total_row = rows.values()
    received, scheduled = 0, 0
    rates = []
    for row in (west, east):
        n, d = int(row["received"]), int(row["scheduled"])
        require(0 <= n <= d and d > 0, "Invalid station counts")
        rates.append(Fraction(n, d))
        require(percent(rates[-1]) == int(row["delivery_percent"]), "Station control failed")
        received += n
        scheduled += d
    require((received, scheduled) == (int(total_row["received"]), int(total_row["scheduled"])),
            "Counts do not add up")
    mean = percent(sum(rates) / len(rates))
    pooled = percent(Fraction(received, scheduled))
    printed = int(total_row["delivery_percent"])
    require(mean == int(mean_row["delivery_percent"]) == 70, "Unexpected station mean")
    require(pooled == 60 and printed - pooled == 10, "Unexpected pooled discrepancy")
    changed = percent(Fraction(received - 1, scheduled))
    require(changed == 58 and changed != pooled, "Altered-count control failed")

    notice = (folder / files["S02"]).read_text(encoding="utf-8")
    require(f"replace {printed}% with {pooled}%" in notice and f"remains {mean}%" in notice,
            "Notice does not reconcile the rates")
    match = re.search(r"below ([0-9]+)%", notice)
    require(match and pooled < int(match[1]) <= printed, "Threshold test failed")
    print(f"Station mean {mean}% | All signals {pooled}% | Printed excess {printed - pooled} pp")
    print(f"Altered-count control {changed}% | Flag below {match[1]}% | Historical decision unknown")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", help="Check source, finding and optional history registers")
    args = parser.parse_args()
    folder = args.folder or ROOT / "example"
    try:
        sources, findings = check_records(folder)
        if args.folder is None:
            for name, columns in {**HEADERS, "history.tsv": HISTORY}.items():
                text = (ROOT / "templates" / name).read_text(encoding="utf-8")
                require(text.splitlines() == ["\t".join(columns)], f"Template mismatch in {name}")
            replay(folder, sources, findings)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Check failed: {error}\n")
    trail = "checked" if (folder / "history.tsv").exists() else "absent"
    print(f"OK | {len(sources)} sources | {len(findings)} findings | History {trail}")


if __name__ == "__main__":
    main()
