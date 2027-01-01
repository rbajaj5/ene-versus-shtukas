"""Offline replay of stored predictions and rubric totals. Standard library, Python 3.10+."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
SCORER = HERE.parent / "probes.py"
MODELS = ("gpt-6.3-astra", "gpt-6.1-terra", "gpt-5.6-luna")
SOURCE = "96b8f7de5f083048d9e7b6ffd7de9efc76fe516608f167f84d6b7491099ff95a"
PROMPTS = "b0ffdcc3b75f6670119c2bf5a6c3e13fd749bb11ecbde7166b989f469a5b86e8"


def digest(path):
    # Accept a Git checkout with CRLF line endings.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def cli(*args):
    return subprocess.check_output([sys.executable, "-B", "-X", "utf8", str(SCORER), *args],
                                   text=True, encoding="utf-8")


def by_id(text):
    rows = [json.loads(line) for line in text.splitlines()]
    result = {row["id"]: row for row in rows}
    assert len(result) == len(rows) == 14, "missing or repeated row"
    return result


def check_examples():
    # Readings at squared radius x (None denotes infinity).
    def k(n, x):
        if x is None:
            return Q(1)
        return sum(Q(2**j * (1+x), 4**j+x) for j in range(1, n+1))/(2**(n+1)-2)

    assert k(1, Q(9, 16)) == Q(25, 73) > Q(1, 3)  # R14
    for n, target in enumerate((Q(37, 88), Q(21, 88)), 1):
        assert (16*k(n, 0) + 27*k(n, 2) + k(n, None))/44 == target
        assert (6*k(n, 0) + 5*k(n, 4))/11 == target
        assert (85*k(n, 1) + 3*k(n, None))/88 == target

    mass, diagonal = Q(0), Q(0)
    for n in range(1, 65):
        assert k(n, 0) == Q(1, 2**(n+1)) > 0  # R36
        weight = Q(n, 2**(n+1))
        mass += weight
        assert mass == 1 - Q(n+2, 2**(n+1))
        diagonal += weight * Q(2**n * (1 + 4**n), 2 * 4**n)
        assert diagonal/n >= Q(n+1, 8)  # post-run extension of R07


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_examples()
    assert digest(SCORER) == SOURCE, "use the scorer from the pinned commit"
    assert digest(HERE / "prompts.jsonl") == PROMPTS
    assert cli("--prompts") == (HERE / "prompts.jsonl").read_text(encoding="utf-8")
    prompts = by_id(cli("--prompts"))
    key = by_id(cli("--key"))
    assert set(prompts) == set(key)
    pairs = {}
    for uid, row in key.items():
        pairs.setdefault(row["pair"], []).append(uid)
    assert len(pairs) == 7
    assert all(sorted(key[i]["label"] for i in ids) == ["no", "yes"] for ids in pairs.values())
    with (HERE / "review.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    grades = {(r["model"], r["id"]): r for r in rows}
    assert len(grades) == len(rows) == 42
    assert {r["answer_id"] for r in rows} == {f"R{n:02d}" for n in range(1, 43)}
    results = {}
    for name in MODELS:
        path = HERE / (name + ".jsonl")
        answers = by_id(path.read_text(encoding="utf-8"))
        assert set(answers) == set(key)
        points, correct = {}, {}
        for uid, row in answers.items():
            raw = row["rationale"]
            found = re.match(r"(?i)^\s*(?:\*\*)?(yes|no)\b", raw)
            assert found and found.group(1).lower() == row["label"], (name, uid)
            correct[uid] = row["label"] == key[uid]["label"]
            grade = grades[name, uid]
            assert hashlib.sha256(raw.encode()).hexdigest() == grade["sha256"]
            assert grade["label"] == row["label"] and grade["expected"] == key[uid]["label"]
            assert grade["pair"] == key[uid]["pair"]
            assert grade["reviewer1"] == grade["reviewer2"] == grade["points"]
            points[uid] = int(grade["points"])
            assert points[uid] in (0, 1, 2) and (correct[uid] or points[uid] == 0)
        both = {pair: all(correct[i] for i in ids) for pair, ids in pairs.items()}
        justified = {pair: all(points[i] == 2 for i in ids) for pair, ids in pairs.items()}
        counts = json.loads(cli("--score", str(path)))
        assert counts["items"] == 14 and counts["pairs"] == 7
        assert counts["correct"] == sum(correct.values()) and counts["both_correct"] == sum(both.values())
        assert counts["label_accuracy"] == counts["correct"]/14
        assert counts["strict_pair_accuracy"] == counts["both_correct"]/7
        results[name] = dict(**counts, reasoning_points=sum(points.values()),
                             fully_justified_pairs=sum(justified.values()),
                             pair_pass=both, pair_justified=justified)
        print(f"{name}   labels {counts['correct']}/14   pairs {counts['both_correct']}/7   "
              f"rubric {sum(points.values())}/28   fully justified pairs {sum(justified.values())}/7")
    assert results == json.loads((HERE / "scores.json").read_text(encoding="utf-8"))
    print("All 42 answers cross-checked. Mathematical grades are supplied judgments.")


if __name__ == "__main__":
    main()
