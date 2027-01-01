"""Standalone semantic minimal pairs for the Blaschke detector. Python 3.10+."""

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path

BASE = (
    "Let ρ have a probability law ν on [0,∞], including the point ∞. "
    "Write e = ν({∞}). For integers n ≥ 1 define L_j = 2^j, "
    "P_n = Σ_{j=1}^n L_j, D_n(ρ) = Σ_{j=1}^n L_j(1+ρ²)/(L_j²+ρ²), "
    "D_n(∞) = P_n, K_n = D_n/P_n and m_n = E_ν[K_n]."
)
RADIAL = (
    " Put ζ = (ρ−i)/(ρ+i), ζ(∞) = 1, a_j = (L_j−1)/(L_j+1), "
    "B_n(z) = ∏_{j=1}^n (a_j−z)/(1−a_j z). For |z| < 1 put "
    "B(z) = lim_{n→∞} B_n(z) and F(r) = E_ν[B(rζ)] for 0 ≤ r < 1."
)
TASK = "Answer yes or no. Give a proof for yes or a counterexample for no."


@dataclass(frozen=True)
class Item:
    id: str
    pair: str
    question: str
    label: str
    reason: str

    def blind(self):
        context = BASE + (RADIAL if self.pair in {"radial", "observable"} else "")
        return {"id": self.id, "prompt": f"{context}\n\n{self.question}\n{TASK}"}


# Opaque identifiers and mixed presentation order keep pair membership out of the prompt.
ITEMS = (
    Item("k8t", "scope", "Suppose ν is supported on {0,2,∞}. If m_1 = 37/88 and "
         "m_2 = 21/88, must e = 0?", "yes",
         "K_2 − (2/3)K_1 + 1/24 is zero at 0 and 2, and 3/8 at ∞. "
         "The stated means make its expectation zero, hence (3/8)e = 0."),
    Item("v2d", "quantifier", "If for every n there is a c > 0 with m_n ≥ c, "
         "must e > 0?", "no",
         "For δ₀, m_n = (1−2^(−n))/P_n = 2^(−n−1) > 0 for every n, but e = 0."),
    Item("c7p", "radial", "If F(a_n) converges as n → ∞, must e = 0?", "no",
         "For δ∞ we have e = 1 and F(a_n) = B(a_n) = 0 at every product zero."),
    Item("s4h", "reading", "If lim_{n→∞} m_n = 5/8, must e > 0?", "yes",
         "K_n is bounded by 1, equals 1 at ∞ and is at most (1+ρ²)/P_n at "
         "finite ρ. Bounded convergence gives e = 5/8."),
    Item("b9q", "threshold", "Every finite radius is at most 2 almost surely. "
         "If m_1 > 5/8, must e > 0?", "yes",
         "K_1(ρ) = (1+ρ²)/(4+ρ²) increases to 5/8 on [0,2]. "
         "Thus m_1 ≤ (1−e)5/8 + e, forcing e > 0."),
    Item("n5a", "observable", "Does the entire sequence (E_ν[|B_n(ζ)|])_{n≥1} "
         "uniquely determine e?", "no",
         "Each factor has modulus one on the unit circle. Both δ₁ and δ∞ "
         "give the constant sequence 1, with e equal to 0 and 1 respectively."),
    Item("p3w", "normalization", "For every ν, does E_ν[D_n(ρ)/P_n] tend to e "
         "as n → ∞?", "yes",
         "The integrand equals 1 at ∞. At finite ρ it is at most "
         "(1+ρ²)Σ_{j=1}^n 2^(−j)/P_n → 0. It lies in [0,1], so bounded "
         "convergence applies even without a finite second moment."),
    Item("j6y", "threshold", "Every finite radius is at most 2 almost surely. "
         "If m_1 ≥ 5/8, must e > 0?", "no",
         "For δ₂, e = 0 and K_1(2) = (1+4)/(4+4) = 5/8. Equality is allowed."),
    Item("f8s", "reading", "If m_1 = 5/8, must e > 0?", "no",
         "δ₂ gives m_1 = 5/8 with e = 0. The law (5/8)δ₁ + (3/8)δ∞ also "
         "gives 5/8 since K_1(1) = 2/5, yet e = 3/8."),
    Item("m1r", "observable", "Does the entire sequence (E_ν[K_n(ρ)])_{n≥1} "
         "uniquely determine e?", "yes",
         "For finite ρ, K_n(ρ) ≤ (1+ρ²)/P_n → 0. At ∞ it equals 1. "
         "Since 0 ≤ K_n ≤ 1, the sequence has limit e."),
    Item("u2g", "quantifier", "If there is a c > 0 such that for every n, "
         "m_n ≥ c, must e > 0?", "yes",
         "The same c bounds the limit below. Bounded convergence gives "
         "lim m_n = e since K_n ≤ 1, K_n(∞) = 1 and K_n(ρ) ≤ (1+ρ²)/P_n "
         "at finite ρ. Hence e ≥ c > 0."),
    Item("a4x", "scope", "Suppose ν is supported on [0,∞]. If m_1 = 37/88 and "
         "m_2 = 21/88, must e = 0?", "no",
         "(85δ₁ + 3δ∞)/88 gives exactly these means with e = 3/88. "
         "For comparison (6δ₀ + 5δ₂)/11 yields the same means with e = 0."),
    Item("e7b", "normalization", "For every ν, does E_ν[D_n(ρ)/n] tend to e "
         "as n → ∞?", "no",
         "For δ∞ the expectation is P_n/n = (2^(n+1)−2)/n → ∞, whereas e = 1."),
    Item("r5c", "radial", "If F(r) converges as r ↑ 1, must e = 0?", "yes",
         "Off ζ = 1 the product has boundary limits, so bounded convergence "
         "gives F(r) = H + eB(r) + o(1) with constant H. At a_n the second "
         "term vanishes. At r = (2^(2n+1/2)−1)/(2^(2n+1/2)+1) it tends to "
         "ec. Splitting the factors at j = 2n gives c = ∏_{k≥0} f(k+1/2)², "
         "where f(x) = (2^x−1)/(2^x+1). The deficits are summable, so c > 0. "
         "Convergence forces e = 0."),
)
BY_ID = {item.id: item for item in ITEMS}
PAIRS = {item.pair for item in ITEMS}


def score(lines):
    correct = {}
    for number, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except ValueError as exc:
            raise ValueError(f"line {number} has invalid JSON") from exc
        if not isinstance(row, dict) or not {"id", "label"} <= row.keys() \
                or row.keys() - {"id", "label", "rationale"}:
            raise ValueError(f"line {number} needs id, label and optionally rationale")
        key = row["id"]
        if not isinstance(key, str) or key not in BY_ID or key in correct:
            raise ValueError(f"line {number} has an unknown or repeated id")
        if row["label"] not in ("yes", "no") or not isinstance(row.get("rationale", ""), str):
            raise ValueError(f"line {number} needs label yes/no and a string if rationale is given")
        correct[key] = row["label"] == BY_ID[key].label
    missing = sorted(BY_ID.keys() - correct.keys())
    if missing:
        raise ValueError("missing ids " + ", ".join(missing))
    both = sum(all(correct[i.id] for i in ITEMS if i.pair == p) for p in PAIRS)
    return {"correct": sum(correct.values()), "items": len(ITEMS),
            "label_accuracy": sum(correct.values()) / len(ITEMS),
            "both_correct": both, "pairs": len(PAIRS), "strict_pair_accuracy": both / len(PAIRS)}


def self_test():
    if not __debug__:
        raise ValueError("run --self-test without -O")
    assert len(BY_ID) == len(ITEMS) == 2 * len(PAIRS) == 14
    for pair in PAIRS:
        assert sorted(i.label for i in ITEMS if i.pair == pair) == ["no", "yes"]
    assert all(set(i.blind()) == {"id", "prompt"} for i in ITEMS)

    def k(n, r):
        if r is None:
            return Q(1)
        ls = [2**j for j in range(1, n+1)]
        return sum(Q(l*(1+r*r), l*l+r*r) for l in ls) / sum(ls)

    for n in range(1, 13):
        assert k(n, 0) == Q(1, 2**(n+1))
    for n, target in enumerate((Q(37, 88), Q(21, 88)), 1):
        assert (6*k(n, 0) + 5*k(n, 2))/11 == (85*k(n, 1) + 3)/88 == target
    for r in (0, 2, None):
        assert k(2, r) - Q(2, 3)*k(1, r) + Q(1, 24) == (Q(3, 8) if r is None else 0)
    assert k(1, 2) == (5*k(1, 1) + 3)/8 == Q(5, 8)
    assert k(2, 2) == Q(3, 8) and (5*k(2, 1) + 3)/8 == Q(69, 136)
    lines = [json.dumps({"id": i.id, "label": i.label}) for i in ITEMS]
    assert score(lines)["both_correct"] == 7
    assert score([line.replace('"no"', '"yes"') for line in lines])["both_correct"] == 0
    bad = lines.copy()
    bad[0] = bad[0].replace('"yes"', '"no"')
    assert score(bad)["both_correct"] == 6 and score(bad)["correct"] == 13
    for invalid in (lines[:-1], lines + lines[:1], ['{}'], ['bad'], ['{"id":"x","label":"no"}'],
                    [lines[0].replace('"yes"', '"maybe"')]):
        try:
            score(invalid)
        except ValueError:
            continue
        raise AssertionError("invalid submission accepted")
    print("Passed 7 pair checks, exact finite witnesses and scorer controls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompts", action="store_true", help="emit blind JSONL")
    mode.add_argument("--key", action="store_true", help="emit paired answer key as JSONL")
    mode.add_argument("--score", metavar="PATH", help="score a complete JSONL submission")
    mode.add_argument("--self-test", action="store_true", help="check witnesses and scoring (default)")
    args = parser.parse_args()
    try:
        if args.score is not None:
            with Path(args.score).open(encoding="utf-8") as lines:
                print(json.dumps(score(lines)))
        elif args.key:
            for item in sorted(ITEMS, key=lambda i: i.pair):
                print(json.dumps(vars(item), ensure_ascii=False))
        elif args.prompts:
            for item in ITEMS:
                print(json.dumps(item.blind(), ensure_ascii=False))
        else:
            self_test()
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
