# Will another five cancel?

[Home](../README.md) · [Dataset](cases.csv) · [Source code](dynamics.py) · [Ask a researcher](QUESTIONS.md)

Imagine a program that takes five little strings and returns a huge fraction. Your job is to predict whether you can cancel one more factor of five. How much of the calculation can you skip?

Run the Python snippets in order. We'll build two ways of looking at the same strings. One keeps track of **where** something happens. The other multiplies **what we see** at a point. Then we'll give the second method one more number.

## 1. Turn a string into a function

Read the bits from left to right. A 0 tells you to divide by 2. A 1 tells you to multiply by 3, add 1, then divide by 2. These are the two branches of the shortcut Collatz map. Here the string tells you which branch to take.

Only remainders modulo 5 matter for this step. Dividing by 2 works just like multiplying by 3, because 2 × 3 leaves remainder 1.

```python
def run(bits, z):
    for bit in bits:
        if bit == "0":
            z = 3 * z % 5
        else:
            z = (4 * z + 3) % 5
    return z

assert run("01", 4) == 1
assert run("10", 4) == 2
```

Both strings have one 0 and one 1. Changing the order changes the output. This is why we **compose** the steps inside each string before we multiply anything.

## 2. Build a shtuka for each string

Make nine strings. Each has eight ones and a single zero. Name each string by the position of its zero, starting at 0.

```python
words = ["1" * i + "0" + "1" * (8 - i) for i in range(9)]
legs = [next(z for z in range(5) if run(w, z) == 0) for w in words]
assert legs == [0, 2, 0, 2, 0, 2, 0, 2, 0]
```

Each string gives a straight line. We mark where the line vanishes. The other mark, at infinity, is the same every time.

| Zero position | Example string | Function modulo 5 | Finite leg |
| --- | --- | --- | ---: |
| Even | `011111111` | 3z | 0 |
| Odd | `101111111` | 3(z − 2) | 2 |

There are five strings of the first kind and four of the second. Choose five different strings and put them around a circle. Rotating the circle gives the same row. This leaves 9 × 8 × 7 × 6 × 5 ÷ 5 = **3,024 rows**.

<details>
<summary>What makes this an actual rank-one shtuka?</summary>

Work on the projective line over the field of five elements. The base is the same field, so its fifth-power Frobenius is the identity. For a string with line f, take the diagram

```math
\mathcal O \xleftarrow{\;\mathrm{inclusion}\;}
\mathcal O(-\infty) \xrightarrow{\;\times f\;} \mathcal O.
```

The left map has cokernel at infinity. The right map has cokernel at the simple zero of f. These are precisely the two length-one modifications in [the left Drinfeld definition](GEOMETRY.md#tensor-products-on-a-fiber). The code computes the varying data for this fixed diagram. Tensoring five maps can change the modification types.

The choice to feed a Collatz word into this diagram is an encoding we make here. It does not identify rational cycles with a moduli space of shtukas.

</details>

## 3. Replace five maps by one eñe product

Suppose a function gives the value a. Encode that reading in the tiny polynomial 1 − aT. The eñe rule is

> (1 − aT) ★ (1 − bT) = 1 − abT.

So all we need is a running product. We can measure every string away from both possible finite legs at 1, 3 and 4. Those are all the common ordinary points over this field.

```python
from math import prod

def readings(row):
    return tuple(prod(run(words[i], z) for i in row) % 5 for z in (1, 3, 4))

first = (0, 2, 4, 6, 8)
second = (0, 1, 3, 5, 7)
assert readings(first) == readings(second) == (3, 4, 2)
```

**Why the tie?** The second row swaps four copies of one line for four copies of the other. Every nonzero number modulo 5 gives 1 when raised to the fourth power. All four replacements disappear from the readings.

The first row cancels an extra five. The second doesn't. No method given only the three aggregate readings can always decide. Keeping the five individual readings at 3 would already distinguish the two rows.

## 4. Keep the slope too

Call the product of the five lines Λ. At 3, store its value and its formal derivative. You can update both in one pass. Use the product rule each time you bring in a line. Every line here has slope 3.

```python
def extra_five(row):
    value, slope = 1, 0
    for i in row:
        t = run(words[i], 3)
        slope, value = (slope * t + value * 3) % 5, value * t % 5
    return slope == 0

assert extra_five(first)
assert not extra_five(second)
```

A formal derivative uses the coefficients of the polynomial. It is **not recoverable** from these three readings. The calculation keeps extra information as it goes.

<details>
<summary>Why the slope predicts a cancellation</summary>

Write h for the number of chosen strings with a leg at 2. The product is

```math
\Lambda(z)=3^5 z^{5-h}(z-2)^h.
```

Divide the derivative at 3 by the value there. The product rule gives

```math
\frac{\Lambda'(3)}{\Lambda(3)}
=\frac{5-h}{3}+h\equiv -h\pmod 5.
```

Now connect this to the actual fraction. The [block construction](../COLLATZ.md#one-calculation) puts prefixes on the five strings and cycles through them three times to form a 165-bit word w. Its fraction is $N(w)/(2^{165}-3^{135})$. Let M denote the guaranteed common divisor there.

For a string V, composing the branches gives $f_V(z)=(3^8 z+N(V))/2^9$. Thus $N(V)$ is 0 for an even zero position and 3 for an odd one, modulo 5. The [block identity, equation (3)](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof.md#2-a-common-divisor) specializes here to

```math
N(w)/M\equiv 3\sum_i N(V_i)\equiv9h\equiv-h
\equiv\frac{\Lambda'(3)}{\Lambda(3)}\pmod5.
```

To verify the reduction in (3), write $X=3^9$, $Y=2^{11}$ and $S_d=(X^{15}-Y^{15})/(X^d-Y^d)$. Then $M=\gcd(S_3,S_5)$. Direct division gives $S_3/M\equiv0$ and $S_5/M\equiv2$ modulo 5. The prefix term vanishes. Each remaining weight $Y^i X^{4-i}$ reduces to $3^4=1$, leaving the multiplier $4\cdot2\equiv3$.

The denominator after removing M is divisible by 5. Since Λ(3) is nonzero and h ranges from 0 to 4, the slope vanishes exactly when h = 0. We differentiated in the curve coordinate z. The polynomial variable T stayed separate throughout.

</details>

## 5. Check the prediction against the full fractions

From the repository root, run with Python 3.10 or later.

```sh
python3 system/dynamics.py
```

The [checker](dynamics.py) constructs every 165-bit word and computes its integer gcd. That gives the answer key independently of the slope. It also checks the eñe product with the existing [power series code](../verification/ene.py).

| Legs at 2 | Rows | Readings at 1, 3, 4 | Slope ÷ value at 3 | Another 5? |
| ---: | ---: | --- | ---: | --- |
| 0 | 24 | 3, 4, 2 | 0 | Yes |
| 1 | 480 | 2, 3, 1 | 4 | No |
| 2 | 1,440 | 3, 1, 3 | 3 | No |
| 3 | 960 | 2, 2, 4 | 2 | No |
| 4 | 120 | 3, 4, 2 | 1 | No |

For a uniformly chosen row, observing **3, 4, 2** changes the probability from 24/3,024 to 24/144. Checking the slope settles each remaining case. Counting the legs at 2 is an equally exact shortcut. The derivative lets us recover the answer while multiplying.

**What carries over?** The [supercongruence project’s weighted word counts](../related-results/A331562UniformRationalDiagonal.md) let us count paths by their final state. The [rational cycle calculation](../COLLATZ.md#where-the-august-method-enters) uses residues as those states. The derivative identity above depends on this particular block construction. Extending it to other block sizes is a [question to investigate](QUESTIONS.md).

[Next · Can two strings fool every count up to length 11?](QUESTIONS.md)
