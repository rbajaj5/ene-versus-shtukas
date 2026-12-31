"""Ask the same question before and after each clue. Python 3.10+, no packages."""

import csv
from fractions import Fraction
from pathlib import Path


def observe(possibilities, measure, value):
    """Keep the possibilities that agree with the observation."""
    return [item for item in possibilities if measure(item) == value]


def chance(possibilities, question):
    """Each item in this list had equal weight before filtering."""
    if not possibilities:
        raise ValueError("No possibility matches the evidence.")
    return Fraction(sum(question(item) for item in possibilities), len(possibilities))


def load_cycles():
    path = Path(__file__).with_name("cases.csv")
    with path.open(encoding="ascii", newline="") as source:
        return list(csv.DictReader(source))


def another_five(row):
    # Only the question reads the answer key. Clues use the other columns.
    return row["extra_five"] == "1"


def slope(row):
    # The file records slope / value. Undo the division at the point 3.
    return int(row["log_derivative_3"]) * int(row["value_3"]) % 5


def main():
    def show(clue, rows):
        hands = {tuple(sorted(row["positions"].split("-"))) for row in rows}
        print(f"{clue:<22} {len(rows):5} rows  {len(hands):3} hands  "
              f"chance of another five = {chance(rows, another_five)}")

    rows = load_cycles()
    show("No clues", rows)
    for point, reading in [(1, 3), (3, 4), (4, 2)]:
        rows = observe(rows, lambda row: int(row[f"value_{point}"]), reading)
        show(f"Product at {point} = {reading}", rows)

    # These are alternative observations of the same remaining set.
    for value in (0, 4):
        show(f"  If slope = {value}", observe(rows, slope, value))


if __name__ == "__main__":
    main()
