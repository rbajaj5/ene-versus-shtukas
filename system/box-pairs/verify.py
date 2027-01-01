"""Offline replay of stored predictions and rubric totals. Standard library, Python 3.10+."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
import random

import probes

HERE = Path(__file__).resolve().parent
SCORER = HERE / "probes.py"
MODELS = ("gpt-6.3-astra", "gpt-6.1-terra", "gpt-5.6-luna")
SOURCE = "853e060e2f338e835086fedebd21c31748cdc8489c6207a8b914e6b648184cad"
PROMPTS = "d9af5100150c977e7f65def31929835592073abcba6334e7c549875fc22ead68"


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


def score_file(path):
    """Allow explicit JSON null as an incorrect answer. No label is imputed."""
    entries = by_id(path.read_text(encoding="utf-8"))
    if set(entries) != set(probes.KEY):
        raise ValueError("unexpected ids")
    labels = {i: row["label"] for i, row in entries.items()}
    if any(x not in ("yes", "no", None) for x in labels.values()):
        raise ValueError("label must be yes, no or null")
    good = {i: labels[i] == probes.KEY[i] for i in labels}
    both = {p: all(good[i] for i in ids) for p, ids in probes.PAIRS.items()}
    missing = list(i for i in labels if labels[i] is None)
    # Cross-check against the frozen binary scorer. Each blank scores once
    # over two opposite completions. It can never pass BOTH pair checks.
    trials = [probes.score(json.dumps({"id": i, "label": x or choice})
                           for i, x in labels.items()) for choice in ("yes", "no")]
    assert sum(t["correct"] for t in trials) == 2 * sum(good.values()) + len(missing)
    assert all(ok == all(t["pair_pass"][p] for t in trials) for p, ok in both.items())
    if not missing:
        assert json.loads(cli("--score", str(path))) == trials[0]
    return dict(correct=sum(good.values()), items=len(labels), both_correct=sum(both.values()),
                pairs=len(both), pair_pass=both, abstentions=missing)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=Path, help="predictions with yes/no or explicit null")
    args = parser.parse_args()
    if args.score:
        print(json.dumps(score_file(args.score)))
        return
    subprocess.run([sys.executable, "-B", str(HERE / "check_math.py")], check=True)
    assert hashlib.sha256(cli("--key").encode()).hexdigest() == (
        "b7cdd94d72b289a9534f6baf8a20a03b39e51ed3f13ea032a9adc7fd2fa8062b"
    )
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
    order = [(model, uid) for model in MODELS for uid in key]
    random.Random(314159).shuffle(order)
    for n, item in enumerate(order, 1):
        assert grades[item]["answer_id"] == f"R{n:02d}"
    for constant in ("yes", "no"):
        control = probes.score(json.dumps(dict(id=i, label=constant)) for i in key)
        assert control["correct"] == 7 and control["both_correct"] == 0
    results = {}
    for name in MODELS:
        path = HERE / (name + ".jsonl")
        answers = by_id(path.read_text(encoding="utf-8"))
        assert list(answers) == list(key)
        points, correct = {}, {}
        for uid, row in answers.items():
            raw = row["rationale"]
            found = re.match(r"(?i)^\s*(?:\*\*)?(yes|no)\b(?!\s+conclusion\b)", raw)
            assert (found.group(1).lower() if found else None) == row["label"], (name, uid)
            correct[uid] = row["label"] == key[uid]["label"]
            grade = grades[name, uid]
            assert hashlib.sha256(raw.encode()).hexdigest() == grade["sha256"]
            assert grade["label"] == (row["label"] or "abstain") and grade["expected"] == key[uid]["label"]
            assert grade["pair"] == key[uid]["pair"]
            assert all(grade[k] in ("0", "1", "2") for k in ("reviewer1", "reviewer2"))
            points[uid] = int(grade["points"])
            assert points[uid] in (0, 1, 2) and (correct[uid] or points[uid] == 0)
        both = {pair: all(correct[i] for i in ids) for pair, ids in pairs.items()}
        justified = {pair: all(points[i] == 2 for i in ids) for pair, ids in pairs.items()}
        counts = score_file(path)
        assert counts["items"] == 14 and counts["pairs"] == 7
        assert counts["correct"] == sum(correct.values()) and counts["both_correct"] == sum(both.values())
        assert counts["pair_pass"] == both
        results[name] = dict(**counts, reasoning_points=sum(points.values()),
                             fully_justified_pairs=sum(justified.values()),
                             pair_justified=justified)
        print(f"{name}   labels {counts['correct']}/14   pairs {counts['both_correct']}/7   "
              f"rubric {sum(points.values())}/28   fully justified pairs {sum(justified.values())}/7")
    assert results == json.loads((HERE / "scores.json").read_text(encoding="utf-8"))
    print("All 42 answers cross-checked. Mathematical grades are supplied judgments.")


if __name__ == "__main__":
    main()
