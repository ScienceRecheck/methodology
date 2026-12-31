"""Compare two blind readings of a table, then check agreed relationships offline."""

import argparse
import hashlib
import json
import math
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path

from verify import require, table

HEADER = "id reader source location check a b c".split()
HALF = Fraction(1, 2)


def number(text):
    """Preserve printed precision, with either decimal point or decimal comma."""
    if not re.fullmatch(r"[+-]?(?:[0-9]+(?:[.,][0-9]+)?|[.,][0-9]+)", text):
        raise ValueError(f"unsupported number {text!r}")
    text = text.replace(",", ".")
    return Fraction(text), HALF / (10 ** len(text.partition(".")[2]))


def count(text):
    if not re.fullmatch("[0-9]+", text):
        raise ValueError("expected an unsigned count")
    return int(text)


def display(x):
    return f"{float(x):.10g}"


def proportion(a, b, c):
    k, n = count(a), count(b)
    value, h = number(c)
    if n == 0:
        return "skip", "undefined denominator"
    if k > n or not 0 <= value <= 100:
        return "review", "outside the stated unweighted count or percent range"
    rate = Fraction(100 * k, n)
    # Invert rounding to find all admissible integer counts. Include either tie.
    lo = max(0, math.ceil((value - h) * n / 100))
    hi = min(n, math.floor((value + h) * n / 100))
    fits = abs(rate - value) <= h
    if fits != (lo <= k <= hi):
        raise ArithmeticError("direct and inverse calculations disagree")
    counts = f"{lo}..{hi}" if lo <= hi else "none"
    detail = f"{k}/{n} gives {display(rate)}%, possible counts {counts}"
    if fits:
        return "fits", detail
    step = h / 5  # one extra decimal place
    lower = math.floor(rate / step) * step
    if any(abs(rate - mid) <= step / 2 and abs(mid - value) <= h
           for mid in (lower, lower + step)):
        return "review", detail + ", possible double rounding"
    return "review", detail + ", check denominator and weighting"


def binary(a, b, c):
    """Exact feasibility of a rounded mean and sample SD of n zero/one values."""
    n = count(a)
    if n < 2:
        return "skip", "sample SD requires at least two observations"
    mean, hm = number(b)
    sd, hs = number(c)
    if not 0 <= mean <= 1 or sd < 0:
        return "review", "invalid binary mean or negative SD"
    left = max(0, math.ceil(n * (mean - hm)))
    right = min(n, math.floor(n * (mean + hm)))
    if left > right:
        return "review", "no integer count produces the printed mean"
    # k(n-k) increases on 0..floor(n/2). Reflect counts above n/2.
    low = min(left, n - right)
    high = min(right, n - left, n // 2)
    lower = max(0, sd - hs) ** 2 * n * (n - 1)
    upper = (sd + hs) ** 2 * n * (n - 1)
    while low < high:
        mid = (low + high) // 2
        if mid * (n - mid) < lower:
            low = mid + 1
        else:
            high = mid
    if lower <= low * (n - low) <= upper:
        k = low if left <= low <= right else n - low
        return "fits", f"compatible count of ones {k} among {n}"
    return "review", f"no count in {left}..{right} fits sample SD, check SD vs SE and weights"


def z_two(a, b, c):
    """Allow rounding of z and p for a two-sided standard normal test."""
    if c != "-":
        return "skip", "unexpected third input for z_two"
    z, hz = number(a)
    p, hp = number(b)
    if not 0 <= p <= 1:
        return "review", "p outside [0,1]"
    if abs(z) + hz > 10 or min(hp, hz) < Fraction(1, 10**12):
        return "skip", "outside supported normal tail or precision"
    lower = math.erfc(float(abs(z) + hz) / math.sqrt(2))
    upper = math.erfc(float(max(0, abs(z) - hz)) / math.sqrt(2))
    p_low, p_high = float(max(0, p - hp)), float(min(1, p + hp))
    details = f"two-sided p range {display(lower)}..{display(upper)}"
    gap = max(p_low - upper, lower - p_high)
    if gap > 1e-14:
        if lower / 2 <= p_high + 1e-14 and upper / 2 >= p_low - 1e-14:
            return "review", details + ", check possible one-sided test"
        return "review", details + ", check test family and adjustment"
    if gap > 0:
        return "skip", details + ", at numerical tolerance"
    return "fits", details


def parts(a, b, c):
    left, right, total = map(count, (a, b, c))
    if left + right == total:
        return "fits", f"sum {total}"
    return "review", f"sum {left + right} vs {total}, check exclusions and overlap"


CHECKS = {"percent": proportion, "binary": binary, "z_two": z_two, "parts": parts}


def evaluate(row):
    check = CHECKS.get(row["check"])
    if check is None:
        return "skip", "unsupported check or unknown assumptions"
    try:
        return check(row["a"], row["b"], row["c"])
    except (ValueError, OverflowError) as error:
        return "skip", str(error)


def compare(first, second):
    readers = []
    for readings in (first, second):
        labels = {row["reader"] for row in readings.values()}
        require(len(labels) == 1 and "-" not in labels, "Use one reader ID per file")
        readers.append(labels.pop())
    require(readers[0].casefold() != readers[1].casefold(), "Use two distinct reader IDs")
    results = []
    for key in sorted(first.keys() | second.keys()):
        x, y = first.get(key), second.get(key)
        if x is None or y is None:
            status, reason = "skip", "missing reading"
        else:
            different = [f for f in HEADER[2:] if x[f] != y[f]]
            if different:
                status, reason = "skip", "disagree on " + ", ".join(different)
            elif "-" in (x["source"], x["location"]):
                status, reason = "skip", "missing source or location"
            else:
                status, reason = evaluate(x)
        results.append(dict(id=key, readings=[x, y], status=status, reason=reason))
    counts = Counter(r["status"] for r in results)
    return dict(total=len(results), tested=counts["fits"] + counts["review"],
                fits=counts["fits"], review=counts["review"], skipped=counts["skip"],
                results=results)


def screen(first, second):
    require(not first.samefile(second), "Supply separate transcription files")
    report = compare(table(first, HEADER), table(second, HEADER))
    report["sha256"] = [hashlib.sha256(p.read_bytes()).hexdigest() for p in (first, second)]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    parser.add_argument("--json", action="store_true", help="Include both readings and file digests")
    opt = parser.parse_args()
    try:
        result = screen(opt.first, opt.second)
    except (OSError, ValueError) as err:
        parser.exit(2, f"Input error: {err}\n")
    if opt.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return
    for row in result["results"]:
        print("{id} | {status} | {reason}".format(**row))
    print("Total {total} | Tested {tested} | Fits {fits} | Review {review} | Skipped {skipped}".format(**result))


if __name__ == "__main__":
    main()
