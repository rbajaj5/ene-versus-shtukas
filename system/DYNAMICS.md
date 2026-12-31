# Which clue changes your answer?

[The card game](../README.md) · [Run the example](clues.py) · [Data](cases.csv) · [Check the arithmetic](dynamics.py)

A blurry page tells you the printer has power. If no page comes out, the power could be off, the printer could be out of paper, or the network could be down.

[Figaro’s printer example](https://github.com/charles-river-analytics/figaro/blob/14f48d148f715017211822e31b7ea3291733fefe/Figaro/src/test/scala/com/cra/figaro/test/book/chap05/PrinterProblem.scala#L78-L99) asks about the power, observes the result and asks again. We'll do the same thing with a fraction. **Can we cancel another five?** The program below counts all possibilities exactly in Python. No Scala setup is needed.

<a id="will-another-five-cancel"></a>

## Play one round

Draw five cards without replacement from 0 through 8. Keep them hidden. The machine will show you the product of five functions at three points. For now, just watch how many hands survive each clue.

Run `python3 system/clues.py` from the repository root. Each row below adds one observation about the **same hand**.

| What you know so far | Possible hands | Chance of another five |
| --- | ---: | ---: |
| Nothing yet | 126 | 1 in 126 |
| The product at 1 is 3 | 66 | 1 in 66 |
| The product at 3 is 4 | 6 | 1 in 6 |
| The product at 4 is 2 | 6 | 1 in 6 |

**Why didn’t the last clue help?** Every hand still in play already predicts 2 at the last point. We can learn more by changing what we measure.

<details>
<summary>See all six hands</summary>

| Cards | Slope at 3 | Another five? |
| --- | ---: | --- |
| 0, 2, 4, 6, 8 | 0 | Yes |
| 0, 1, 3, 5, 7 | 4 | No |
| 1, 2, 3, 5, 7 | 4 | No |
| 1, 3, 4, 5, 7 | 4 | No |
| 1, 3, 5, 6, 7 | 4 | No |
| 1, 3, 5, 7, 8 | 4 | No |

A hand can go around a circle in 24 ways. All 24 orders agree on these clues and on whether another five cancels. So the six hands stand for 144 rows in the file.

</details>

## Build the machine

Run the snippets in order from the repository root with Python 3.10 or later. First turn each card into a function. Then multiply the readings. Finally, track one extra number as you multiply.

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

The number on a card tells you where to put the only zero in a nine-bit string. Count positions from 0. Card 0 starts with a zero. Card 1 starts with a one followed by a zero.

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

The [Collatz construction](../COLLATZ.md#one-calculation) reads the cards around a circle. Fix the smallest card at the top to avoid counting rotations twice. The remaining four cards can sit in 4 × 3 × 2 × 1 = 24 orders. That’s how 126 hands produce **3,024 rows**.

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

**Try just the point 3.** Even cards give 4 there. Odd cards give 3. The first hand gives 4 × 4 × 4 × 4 × 4. The second gives 4 × 3 × 3 × 3 × 3. Both leave remainder 4.

Now replace one even card at a time. The reading goes **4 → 3 → 1 → 2 → 4**. That last 4 is the reason for the light in the card game. We can tell that the hand has zero or four odd cards, but which is it?

The tie persists at the other points because every nonzero number modulo 5 has fourth power 1.

The first row cancels an extra five. The second doesn't. No method given only the three aggregate readings can always decide. Keeping the five individual readings at 3 would already distinguish the two rows.

## 4. Keep the slope too

Call the product of the five lines Λ. At 3, store its value and its formal derivative. You can update both in one pass. Use the product rule each time you bring in a line. Every line here has slope 3.

```python
def slope_at_three(row):
    value, slope = 1, 0
    for i in row:
        t = run(words[i], 3)
        slope, value = (slope * t + value * 3) % 5, value * t % 5
    return slope

assert slope_at_three(first) == 0
assert slope_at_three(second) == 4
```

The product is a polynomial. Its formal slope comes from the multiplication steps. Once we discard those steps and keep just the three readings, we can no longer recover the slope.

The dataset records **slope divided by value**. For the second hand, 4 divided by 4 gives 1. Both versions agree on whether the slope is zero.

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

## Try changing the clue

Does seeing **only** the reading at 3 give you as much information as seeing all three in this round? Keep the question fixed and change what you observe.

```python
from system.clues import load_cycles, chance, observe, another_five

rows = load_cycles()
matches = observe(rows, lambda row: int(row["value_3"]), 4)
print(len(matches), chance(matches, another_five))
```

You get `144 1/6`. In this round, asking for the reading at 3 first saves two questions. The answer key comes from the full fractions. We never use it to filter the rows.

**What carries over?** The [supercongruence project’s weighted word counts](../related-results/A331562UniformRationalDiagonal.md) let us count paths by their final state. The [rational cycle calculation](../COLLATZ.md#where-the-august-method-enters) uses residues as those states. The derivative identity above depends on this particular block construction. Extending it to other block sizes is a [question to investigate](QUESTIONS.md).

[Next · Can two strings fool every count up to length 11?](QUESTIONS.md)
