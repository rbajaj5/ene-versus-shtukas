# Can you tell these strings apart?

[Home](../README.md) · [14 question pairs](questions.jsonl) · [3,024 labeled cases](cases.csv)

I flip a fair coin. Heads picks A, tails picks B. You can ask how often any short pattern occurs in the chosen string. How much can you learn about which string I picked?

```text
A   0110110101101011011010110
B   0110110101101101011010110
```

Both strings have 15 ones. Count every two-bit pattern, then every three-bit pattern. They still tie. How long a pattern would settle the question?

## Find the first difference

Run the examples in order from the repository root with Python 3.10 or later.

```python
from collections import Counter

a = "0110110101101011011010110"
b = "0110110101101101011010110"

def patterns(word, size):
    return Counter(word[i:i+size] for i in range(len(word) - size + 1))

print(next(k for k in range(1, 26) if patterns(a, k) != patterns(b, k)))
```

The answer is **12**. For instance, `010110101101` occurs once in A and never in B. The [checker](dynamics.py) also counts patterns that wrap around the end of the string. The first difference still occurs at 12.

## Ask the same question twice

At the start, the chance of A is one half. I show you every count for patterns of length 11. Would you change your bet?

```python
from system.clues import chance, observe

choices = [a, b]

def is_a(word):
    return word == a

def counts(word):
    return patterns(word, 11)

tied = observe(choices, counts, counts(a))
print(chance(tied, is_a))  # 1/2

def has_pattern(word):
    return "010110101101" in word

identified = observe(tied, has_pattern, True)
print(chance(identified, is_a))  # 1
```

Both strings pass the first test. A single yes to the longer pattern picks A. The [card game](DYNAMICS.md) works the same way. A clue helps when it rules out a possibility that matters to your question.

<a id="read-the-bits-in-order"></a>

## Why does the order matter?

Suppose you care about a fraction built from the chosen string. Can those short patterns tell you whether a factor of five cancels?

The [rational cycle formula](https://github.com/rbajaj5/supercongruences-in-rational-collatz-dynamics/blob/37af4a39bb56cbfa2c639b508a5c4a94b10baa78/cycle-counts/OneLaw.md#L26-L59) gives each string a fraction. For these words the denominator before cancellation is 2²⁵ − 3¹⁵. Build the numerator one bit at a time.

```python
from math import gcd

def fraction(word):
    n = 0
    for i, bit in enumerate(word):
        if bit == "1":
            n = 3 * n + 2**i
    d = 2**len(word) - 3**word.count("1")
    return n, d, gcd(n, d)

assert fraction(a) == (131437358, 19205525, 1)
assert fraction(b) == (125465390, 19205525, 5)
```

**A keeps both fives. B loses one.** Any classifier that sees only the pattern counts through length 11 must give both strings the same prediction. A model that sees the ordered tokens has more information. This example sets no general limit on transformers.

For context, [the period-25 table](https://github.com/rbajaj5/supercongruences-in-rational-collatz-dynamics/blob/37af4a39bb56cbfa2c639b508a5c4a94b10baa78/cycle-counts/README.md#L17-L35) reports that 105,182 of 130,750 primitive cycles of this weight keep both fives. The two strings here are a specific example from that family. The [3,024-row experiment](DYNAMICS.md) concerns a separate family of negative rational cycles.

## Turn the result into a question

Technical wording can bury the useful part. Start with what the researcher contributed. Keep the assumptions that can change the answer. Ask for one decision, then for the smallest example that would change it.

| Start with | Ask |
| --- | --- |
| [Pérez-Marco’s tensor identity](https://arxiv.org/pdf/1911.09140#page=14) | If I keep the product at one point, which information about the two inputs can I recover? |
| [Ben-Zvi’s account of legs](https://mathoverflow.net/a/356400) | When I move a leg, what can stay the same at the point where I’m measuring? |
| [Le Blanc’s framed graphs](https://hexagonmath.org/pdf/2612.03103v1#page=4) | If two graphs have the same intersection counts, what could their equations still tell me? |
| [Bajaj and Burns’s carry argument](../PROOF.md) | Pairing explains one factor of two. Where does the second come from? |
| [Plasma AI’s block identity](../COLLATZ.md) | If we change the block length, can the slope still predict which fractions simplify? |

These are questions we propose. The linked authors supplied the starting points. The examples and follow-ups here carry no implied endorsement.

## Use the data

[questions.jsonl](questions.jsonl) contains 14 editorial examples. Each line pairs a technical question with a plain-language rewrite, an answer, a follow-up, a source, a description of the contribution and a path to the evidence.

```python
import json
from pathlib import Path

rows = [json.loads(s) for s in Path("system/questions.jsonl").read_text(
    encoding="utf-8").splitlines()]
item = next(row for row in rows if row["id"] == "grams")
print(item["plain"])
```

For an NLP exercise, give a model just the technical question and its source context. Compare the rewrite to the answer key. Did it preserve the setting, the quantifiers and the distinction between *could* and *must*? Reserve the answer and follow-up for review. Fourteen examples are a small teaching set. No model has been scored here.

[cases.csv](cases.csv) records the separate five-block experiment.

| Column | Meaning |
| --- | --- |
| `positions` | Five zero positions in cyclic order, starting with the smallest. Read as text. |
| `value_1`, `value_3`, `value_4` | The three aggregate readings modulo 5. |
| `log_derivative_3` | Formal slope divided by value at 3, modulo 5. |
| `legs_at_2` | How many of the five maps vanish at 2. |
| `extra_five` | Ground truth from the full integer gcd, 1 for yes and 0 for no. |

For the three-reading test, supply **only** the three value columns. The row ID, derivative and leg count reveal additional information. Each set of five blocks occurs in 24 cyclic orders, so keep the entire set together if you make a split. Always predicting “no” gets 3,000 rows right and misses every positive. Count how many true cases you found.

Run `python3 system/dynamics.py` from the repository root to verify the saved rows, the string pair and the question file structure. Add `--write` to regenerate the CSV. The questions and source interpretations require human review.

For a separate test of quantifiers and limits, try the [seven Blaschke pairs](blaschke-gravity/NLP.md). They have their own prompts and scorer.

[Continue to the MathOverflow reading guide](../MATHOVERFLOW.md)
