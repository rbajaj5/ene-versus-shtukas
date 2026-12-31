"""Two exact rational Collatz experiments. Python 3.10+, standard library."""

import argparse
import csv
import io
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from system import clues
from verification.ene import star
from verification.related.verify_collatz_example import numerator, residue_counts

POINTS = (1, 3, 4)
BLOCKS = tuple("1" * i + "0" + "1" * (8 - i) for i in range(9))
WORDS25 = ("0110110101101011011010110", "0110110101101101011010110")


def affine(word):
    """Compose the indicated branches on z, returning slope and offset mod 5."""
    a, c = 1, 0
    for bit in word:
        m, b = {"0": (3, 0), "1": (4, 3)}[bit]  # 1/2 = 3 mod 5
        a, c = m * a % 5, (m * c + b) % 5
    return a, c


def leg(line):
    """Finite zero of the rank-one map. The other leg is at infinity."""
    a, c = line
    return -c * pow(a, -1, 5) % 5


def tensor_at(lines, z):
    """Multiply the values, tracking one derivative by the product rule."""
    value, derivative = 1, 0
    for a, c in lines:
        t = (a * z + c) % 5
        assert t != 0, "evaluation at a leg"
        value, derivative = value * t % 5, (derivative * t + value * a) % 5
    return value, derivative


def ene_at(lines, z):
    """Check independently with exact series before reduction."""
    h = [1, -1, 0]  # star unit 1 - T
    for a, c in lines:
        h = star(h, [1, -((a * z + c) % 5), 0])
    assert h[0] == 1 and h[2] == 0 and h[1].denominator == 1
    return -int(h[1]) % 5


def cases():
    """One row per rotation class. Get the label from the full 165-bit gcd."""
    lines = tuple(map(affine, BLOCKS))
    assert set(lines) == {(3, 0), (3, 4)}
    assert [leg(line) for line in lines] == [0, 2, 0, 2, 0, 2, 0, 2, 0]
    assert residue_counts(9, 8, 5) == [5, 0, 0, 4, 0]
    assert set(POINTS) == set(range(5)) - set(map(leg, lines))

    x, y = 3**9, 2**11
    denominator = x**15 - y**15  # absolute value
    common, rem = divmod(denominator, lcm(x**3 - y**3, x**5 - y**5))
    assert rem == 0 and denominator % (5 * common) == 0

    counts = Counter()
    seen = {}
    for order in permutations(range(9), 5):
        if order[0] != min(order):
            continue
        word = "".join(("10" if j % 3 == 0 else "01") + BLOCKS[order[j % 5]]
                       for j in range(15))
        assert len(word) == 165 and word.count("1") == 135
        n = numerator(word)
        full = gcd(n, denominator)
        assert full % common == 0
        extra = int(full % (5 * common) == 0)
        selected = [lines[i] for i in order]
        h = sum(leg(line) == 2 for line in selected)
        values = tuple(tensor_at(selected, z)[0] for z in POINTS)
        # Independent of order. Run the series implementation once per subset.
        key = tuple(sorted(order))
        if key not in seen:
            seen[key] = tuple(ene_at(selected, z) for z in POINTS)
        assert values == seen[key]
        value, derivative = tensor_at(selected, 3)
        slope_ratio = derivative * pow(value, -1, 5) % 5
        assert slope_ratio == (n // common) % 5 == -h % 5
        assert extra == int(slope_ratio == 0) == int(h == 0)
        assert (values == (3, 4, 2)) == (h in (0, 4))
        counts[h] += 1
        yield ("-".join(map(str, order)), *values, slope_ratio, h, extra)

    assert len(seen) == 126
    assert counts == {0: 24, 1: 480, 2: 1440, 3: 960, 4: 120}


def histogram(word, k, cyclic):
    stop = len(word) if cyclic else len(word) - k + 1
    return Counter((word + word)[i:i+k] for i in range(stop))


def check_language_pair():
    w, v = WORDS25
    assert v not in w + w
    for word in WORDS25:
        assert len(word) == 25 and word.count("1") == 15
        assert word not in (word + word)[1:-1]
    for cyclic in (False, True):
        for k in range(1, 12):
            assert histogram(w, k, cyclic) == histogram(v, k, cyclic)
        assert histogram(w, 12, cyclic) != histogram(v, 12, cyclic)
    d = 2**25 - 3**15
    assert d == 19205525
    assert [numerator(s) for s in WORDS25] == [131437358, 125465390]
    assert [gcd(numerator(s), d) for s in WORDS25] == [1, 5]
    assert [numerator(s) * pow(2, -25, 25) % 25 for s in WORDS25] == [19, 20]


def check_clues():
    """Check the teaching example against all rows, including order multiplicity."""
    rows = clues.load_cycles()
    hands = Counter()
    answer_by_hand = {}
    for row in rows:
        hand = tuple(sorted(map(int, row["positions"].split("-"))))
        hands[hand] += 1
        result = tuple(row[k] for k in row if k != "positions")
        assert answer_by_hand.setdefault(hand, result) == result
        assert clues.another_five(row) == all(card % 2 == 0 for card in hand)
    assert len(hands) == 126 and set(hands.values()) == {24}

    def at(point):
        return lambda row: int(row[f"value_{point}"])

    assert clues.chance(rows, clues.another_five) == Fraction(1, 126)
    single = clues.observe(rows, at(3), 4)
    for point, value, remaining in [(1, 3, 66), (3, 4, 6), (4, 2, 6)]:
        rows = clues.observe(rows, at(point), value)
        assert len(rows) == 24 * remaining
        assert clues.chance(rows, clues.another_five) == Fraction(1, remaining)
    assert rows == single
    assert Counter(map(clues.slope, rows)) == {0: 24, 4: 120}
    for slope, answer in ((0, 1), (4, 0)):
        subset = clues.observe(rows, clues.slope, slope)
        assert clues.chance(subset, clues.another_five) == answer
    print("126 hands with 24 orders each. All conditional probabilities checked.")


def check_questions():
    records = [json.loads(line) for line in (HERE / "questions.jsonl").read_text(
        encoding="utf-8").splitlines()]
    assert len({item["id"] for item in records}) == len(records)
    for item in records:
        for key in ("id", "source", "contribution", "technical", "plain", "answer",
                    "follow_up", "evidence"):
            assert isinstance(item[key], str) and item[key].strip()
        assert item["source"].startswith("https://")
        assert (HERE / item["evidence"].split("#")[0]).is_file()
    print(f"{len(records)} question pairs checked for schema and local evidence.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate cases.csv")
    args = parser.parse_args()
    rows = list(cases())
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("positions", "value_1", "value_3", "value_4", "log_derivative_3",
                     "legs_at_2", "extra_five"))
    writer.writerows(rows)
    path = HERE / "cases.csv"
    if args.write:
        path.write_bytes(out.getvalue().encode("ascii"))
    assert path.read_text(encoding="ascii") == out.getvalue()
    assert len(rows) == len({row[0] for row in rows}) == 3024
    hits = [r for r in rows if r[1:4] == (3, 4, 2)]
    assert (len(hits), sum(r[-1] for r in hits), sum(r[-1] for r in rows)) == (144, 24, 24)
    print("3,024 classes. Shared values match 144 classes, 24 true and 120 false.")
    print("First derivative test agrees with all 3,024 full gcd labels.")
    check_language_pair()
    print("Period 25 pair agrees through 11-grams. The two gcds are 1 and 5.")
    check_clues()
    check_questions()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    main()
