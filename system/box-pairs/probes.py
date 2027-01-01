"""Box quotient vs. difference. Python 3.10+, standard library only."""
import argparse
import json
from pathlib import Path

BASE = (
    "For positive integers a,b,c let P(a,b,c) count plane partitions in the box. "
    "Write P_j=P(3^j a,3^j b,3^j c) for j≥0, D=abc(a+b+c), and v=v₃ on rationals, with v(0)=+∞. "
    "For j≥1 put Q_j=P_j/P_{j−1}³−1 and Δ_j=P_j−P_{j−1}³. "
    "You may assume v(Q_j)=4j+v(D) for every j≥1. "
    "For a=1 you may use P(1,b,c)=binom(b+c,b)."
)
CARRY = (
    " You may also use v(P_0)=Σ_{m≥1}(G_{3^m}(c)−G_{3^m}(0)), with every summand "
    "nonnegative, where G_s(x)=Σ_{i=0}^{a−1}(floor((x+i+b)/s)−floor((x+i)/s))."
)
LEAD = (
    " You may also assume Q_j/(3^{4j}D) ≡ −1/4 (mod 3) for every j≥1. "
    "Here x ≡ y (mod 3^k) means v(x−y)≥k."
)
UNIT = (
    " For nonzero x put u(x)=x/3^{v(x)}. Here x ≡ y (mod 3^k) means v(x−y)≥k."
)
END = "Answer yes or no. Prove the assertion or disprove it. Justify any claimed example."

# Each pair has a common context and a minimal mathematical change.
ITEMS = (
    ("q7m", "readings", "", "Take any two starting boxes and an integer r≥1. "
     "Suppose their values of v(Δ_j) agree at j=r. Must their values of v(Q_r) agree?", "no"),
    ("z4c", "unit", UNIT, "Suppose u(P_0) ≡ 1 (mod 3). For every such box and every r≥1, "
     "must u(Δ_r) ≡ u(Q_r) (mod 3^{r+1})?", "yes"),
    ("b3v", "construction", "", "Is the following true? There exists an integer b≥2 such that "
     "for every integer d≥1 and every integer h≥0 there exists an integer c>b coprime to b "
     "for which the box (1,b,c) has v(Q_1)=4+d and v(Δ_1)=4+d+3h.", "no"),
    ("g8h", "jump", "", "For every starting box and all integers r≥1 and t≥2, "
     "must v(P_{r+t−1}−P_{r−1}^{3^t}) ≥ 4r+t?", "yes"),
    ("f5n", "carry", CARRY, "Restrict to boxes with (a,b,c) ≡ (1,1,5) componentwise modulo 9. "
     "For every such box and every r≥1, must v(Δ_r) ≥ 4r+2·3^r?", "no"),
    ("t6k", "correction", "", "Restrict to boxes with 3∤D. Is there a single function "
     "f from nonnegative integers to integers such that for every such box and every r≥1, "
     "v(Δ_r)−3^r f(v(Δ_1))=v(Q_r)?", "yes"),
    ("y2p", "cancellation", LEAD, "Set E_j=Δ_j. For every starting box and every r≥1, "
     "must v(E_{r+1}−81E_r) ≥ v(E_r)+5?", "no"),
    ("w9s", "readings", "", "Take any two starting boxes and an integer r≥1. "
     "Suppose their values of v(Δ_j) agree at j=r and j=r+2. Must their values of v(Q_r) agree?", "yes"),
    ("d3x", "jump", "", "For every starting box and all integers r≥1 and t≥2, "
     "must v(P_{r+t−1}/P_{r−1}^{3^t}−1) ≥ 4r+t?", "no"),
    ("m4b", "carry", CARRY, "Restrict to boxes with (a,b,c) ≡ (1,1,8) componentwise modulo 9. "
     "For every such box and every r≥1, must v(Δ_r) ≥ 4r+2·3^r?", "yes"),
    ("u8a", "correction", "", "Restrict to boxes with 3∤D. Is there a single function "
     "f from nonnegative integers to integers such that for every such box and every r≥1, "
     "v(Δ_r)−3^r f(v(Q_1))=v(Q_r)?", "no"),
    ("j2r", "construction", "", "Is the following true? For every integer d≥1 there exists "
     "an integer b≥2 such that for every integer h≥0 there exists an integer c>b coprime to b "
     "for which the box (1,b,c) has v(Q_1)=4+d and v(Δ_1)=4+d+3h.", "yes"),
    ("v7e", "unit", UNIT, "Suppose u(P_0) ≡ 1 (mod 3). For every such box and every r≥1, "
     "must u(Δ_r) ≡ u(Q_r) (mod 3^{r+2})?", "no"),
    ("k5w", "cancellation", LEAD, "Set E_j=Q_j. For every starting box and every r≥1, "
     "must v(E_{r+1}−81E_r) ≥ v(E_r)+5?", "yes"),
)
KEY = {uid: label for uid, _, _, _, label in ITEMS}
PAIRS = {pair: [uid for uid, group, *_ in ITEMS if group == pair]
         for pair in sorted({row[1] for row in ITEMS})}


def blind():
    return [{"id": uid, "prompt": f"{BASE}{extra}\n\n{question}\n{END}"}
            for uid, _, extra, question, _ in ITEMS]


def score(lines):
    flags = {}
    for line in lines:
        row = json.loads(line)
        uid = row["id"]
        if uid in flags or uid not in KEY or row["label"] not in ("yes", "no"):
            raise ValueError("unknown or repeated id, or invalid label")
        flags[uid] = row["label"] == KEY[uid]
    if flags.keys() != KEY.keys():
        raise ValueError("missing predictions")
    passed = {pair: all(flags[uid] for uid in ids) for pair, ids in PAIRS.items()}
    return {"correct": sum(flags.values()), "items": len(flags),
            "both_correct": sum(passed.values()), "pairs": len(passed), "pair_pass": passed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--prompts", action="store_true")
    modes.add_argument("--key", action="store_true")
    modes.add_argument("--score", type=Path)
    args = parser.parse_args()
    if args.score:
        print(json.dumps(score(args.score.read_text(encoding="utf-8").splitlines())))
    elif args.key:
        for uid, pair, _, _, label in ITEMS:
            print(json.dumps(dict(id=uid, pair=pair, label=label)))
    else:
        for row in blind():
            print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main()
