# When is “I can’t tell” the right answer?

[Home](../README.md) · [MathOverflow discussions](../MATHOVERFLOW.md) · [Research map](MAP.md) · [Run the checks](#reproduce)

In [the card game](DYNAMICS.md), the third reading adds nothing. Here one extra reading settles the question. Give the two prompts to a model separately and ask it to explain the difference.

## One clue

> Work modulo 5. The function f(z) = a(z − b) describes a shtuka with one leg at infinity and one at b. The slope a is nonzero. You know f(3) = 3. Where is the finite leg? Justify your answer.

<details>
<summary>Show the answer</summary>

**There are four possibilities.** The leg cannot be at 3, because the function would vanish there. Every other location works with a suitable slope.

| Leg b | Slope a | f(3) | f(4) |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 3 | 4 |
| 1 | 4 | 3 | 2 |
| 2 | 3 | 3 | 1 |
| 4 | 2 | 3 | 0 |

For example, the second row gives 4 × (3 − 1) = 8. Divide by five and the remainder is 3. The last column is a prediction for each candidate.

</details>

## Two clues

> Work modulo 5. The function f(z) = a(z − b) describes a shtuka with one leg at infinity and one at b. The slope a is nonzero. You know f(3) = 3 and f(4) = 1. Where is the finite leg? Justify your answer.

<details>
<summary>Show the answer</summary>

**The finite leg is at 2.** The input rose by one step. The output changed by 1 − 3 = −2, which is 3 modulo 5. That gives the slope. Since 3(3 − b) = 3 modulo 5, we get 3 − b = 1, hence b = 2.

The assumption about the form of f does real work. Two points determine a line. They need not determine a higher degree polynomial.

</details>

<details>
<summary>Check every possibility with Python</summary>

```python
candidates = []
for b in range(5):
    for a in range(1, 5):
        if a * (3 - b) % 5 == 3:
            candidates.append((b, a, a * (4 - b) % 5))

assert candidates == [(0, 1, 4), (1, 4, 2), (2, 3, 1), (4, 2, 0)]
assert [b for b, a, y in candidates if y == 1] == [2]
```

</details>

## What if the model gives a probability?

The first clue leaves four possible legs. Are they equally likely? That depends on how the line was chosen.

Suppose we pick uniformly from all 20 lines with nonzero slope modulo 5. Before seeing anything, the chance that the leg is at 2 is **1 in 5**. The first clue leaves four lines, one of which has its leg at 2. The chance becomes **1 in 4**. The next clue leaves just that line.

The original prompts never specify a way to pick a line. A model can list the possibilities without inventing a probability for them.

**How to assess an answer.** For the first prompt, ask for two examples with different legs that fit the clue. For the second, ask why only one leg works. A model that guesses 2 twice misses the first question. These are teaching examples. We have not measured model performance here.

The [grammar experiment](../experiments/gaussian-prime-gram-zooms/ENE.md#grammar-and-meaning) tackles a different skill. Can a parser tell which verb goes with *a shtuka with two legs*?

## What can we still multiply?

All four candidates have the same value at 3. Pair each with a second function, z − 1, whose value there is 2. The product at that point is always 3 × 2 = 1 modulo 5.

For a one-dimensional map, encode its value a as the polynomial 1 − aT. The eñe product multiplies the values inside the factors.

> (1 − aT) ★ (1 − bT) = 1 − abT

In higher dimensions the same rule pairs every eigenvalue from one map with every eigenvalue from the other. [The tensor calculation](GEOMETRY.md#tensor-products-on-a-fiber) explains why. The missing leg example shows exactly what a polynomial from one point can leave out.

<a id="follow-the-object-through-the-calculation"></a>

## Which shtuka?

The word has three uses in these notes. Ask what data the author starts with.

- **A curve.** A [Drinfeld shtuka](GEOMETRY.md#tensor-products-on-a-fiber) records how a bundle changes at marked points. Our two prompts use a rank-one example.
- **A graph.** [Le Blanc’s construction](ENE.md#where-eñe-enters-the-geometry) labels a graph with a power series. It combines the labels by the eñe rule. The next example shows why the full label matters.
- **An arithmetic structure.** [ULAM’s account](GEOMETRY.md#the-numerical-descent-test) asks, among other things, whether raising matrix entries to the characteristic preserves certain dimensions. Two matrices with the same determinant polynomial can give opposite answers to that test.

The [MathOverflow discussions](../MATHOVERFLOW.md) explain the terminology. The [separate source audit](https://github.com/rbajaj5/shtukas-existence-audit) examines the arithmetic existence claim.

## Try the first two terms

Paul D. Hanna’s [sequence A183068](https://oeis.org/A183068) starts at index zero. Take the counts at indices one and two.

> 3,246 − 26 = 3,220 = 2 × 1,610 = 4 × 805.

Imagine the counts came from a permutation. Suppose 26 points stay fixed after one step and 3,246 return to their starting positions after two. Every new point comes with a partner, so the difference is even. That explains one factor of two.

**Why should the number of pairs itself be even?** One fixed point and one swapped pair would give counts 1 and 3, a difference of just 2. The pairing argument alone cannot explain the extra factor.

The [proof draft by Ravi Bajaj and Alexander Burns](../PROOF.md#the-proof-in-one-screen) gets the stronger divisibility by counting carries in a factorial sum. The same example also helps us test a proposed geometric explanation.

<details>
<summary>See exactly where the second factor sits in the graph</summary>

Write the counts as the coefficients of the logarithmic derivative $-TH'/H$, called ghosts. Subtract 25 from every count to normalize the first to 1. This leaves the differences unchanged.

The [normalized series](ENE.md#why-the-proof-of-a183068-still-matters) begins $1-T-1610T^2$. Compare the single swapped pair model, $(1-T)(1-T^2)$, which begins $1-T-T^2$. The normalized graphs have identical generic intersection tables in the cited construction. Their full equations differ.

```math
[T^2]\frac12\log\frac{H(T^2)}{H(T)^2}
=\frac{g_2(H)-g_1(H)}{2}.
```

This reads 1,610 for the normalized sequence and 1 for the swapped pair. The full equation retains the extra factor of two.

</details>

<a id="a-choice-of-paths"></a>

## More examples

- [The Blaschke detector](blaschke-gravity/README.md) gives the same first reading for two populations with different probabilities at infinity. [Seven prompt pairs](blaschke-gravity/NLP.md) test when a changed assumption changes the answer.
- [Two boxes](ARITHMETIC.md#an-exact-mixed-valuation-at-three) behave alike when one count is cubed, then differently when we compare consecutive counts directly.
- [Gaussian primes](../experiments/gaussian-prime-gram-zooms/LAGS.md#the-identity) show what extra information recovers a correlation after shifting one signal.
- [The growth argument](GEOMETRY.md#why-a183068-has-no-fixed-trace-model) rules out recovering all the A183068 counts from powers of a single finite matrix in characteristic zero.
- [Counting matrix completions](GEOMETRY.md#an-entropy-identity) connects a determinant to conditional information.

## Reproduce

To check the [five-block experiment](DYNAMICS.md), the [period-25 pair](QUESTIONS.md) and the question file, run these commands from the repository root with Python 3.10 or later.

```sh
python3 system/clues.py
python3 system/dynamics.py
python3 verification/related/verify_collatz_example.py
```

For the separate [Blaschke proof and source audit](blaschke-gravity/AUDIT.md), run

```sh
python3 system/blaschke-gravity/check_blaschke_gravity.py
python3 system/blaschke-gravity/probes.py --self-test
```

To check the wider mathematical comparison, leave assertions enabled and run

```sh
python3 verification/run_comparison.py
```

This runs the integrity and coverage checks, the original arithmetic controls, the [exact checker](../verification/verify_ene_shtukas.py), the Blaschke checks, and the Gram factor tests using the standard library. Add `--tables` to check the saved numerical covariance tables with NumPy, SciPy and pandas. The tests read the stored observations. Rebuilding the clouds is [a separate experiment](../experiments/gaussian-prime-gram-zooms/LAGS.md#reproduction).

<details>
<summary>What do the five finite calculations cover?</summary>

| Calculation | Finite range |
| --- | --- |
| Euler exponents, formal series division, normalized graph and cycle product | A183068 with each example box through degree 24 at $2,3,5,7$ |
| Framed factor multiplication | All ordered indices $1$ through $36$ at the same four primes, including the diagonal |
| Mixed leading digit | $1\le a\le b\le c\le10$ under the [unit and valuation hypotheses](ARITHMETIC.md#an-exact-mixed-valuation-at-three), $1\le r\le6$, using residues modulo $3^{60}$ |
| [Higher box comparisons](ARITHMETIC.md#reading-the-higher-box-comparisons) | The two cross series through degree 9, using levels 0 through 3 |
| Geometry and information | The rank-one example over five elements, all five lines over four elements, and the $1,536$ admissible binary matrix triples of size two |

</details>

<details>
<summary>Try the power series calculations in Python</summary>

For a new sequence, use [the exact series functions](../verification/ene.py). Lists start at index zero. Work in characteristic zero before reducing ghosts.

```python
from verification.ene import coordinates, from_ghosts, star, ghosts

h = from_ghosts([0, 26, 3246])
k = from_ghosts([0, 2, 20])
assert coordinates(h, 2)[2] == 1610
assert ghosts(star(h, k)) == [0, 52, 64920]
```

</details>

Finite checks can catch a sign error or disprove an implication. The all-level and transcendence claims have written arguments in [Arithmetic](ARITHMETIC.md) and [Geometry](GEOMETRY.md). They remain drafts for independent review.
