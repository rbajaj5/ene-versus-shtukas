# Eñe versus shtukas

**Can you throw away most of a calculation and still answer the question?**

Pick a row at random from [3,024 rational Collatz cycles](system/cases.csv). Each cycle gives a fraction. We’ve already canceled a common factor. **Will another 5 cancel?**

Only 24 rows say yes. That gives you a 1 in 126 chance.

## Try it with two rows

Each row uses five short strings of zeros and ones. We turn each string into a function. We build a **shtuka** that marks where that function gives zero. The marked point is called a *leg*.

Now try a shortcut. At each of three points, multiply the five readings together and keep the remainder after dividing by 5. This is the simplest case of the **eñe product**.

| Row | Three readings | Another 5 cancels? |
| --- | --- | --- |
| 0-2-4-6-8 | 3, 4, 2 | Yes |
| 0-1-3-5-7 | 3, 4, 2 | No |

Same readings. Opposite answers. Of the 144 rows with those readings, only 24 say yes. The probability has risen to **1 in 6**.

What if you also keep the slope of the product at one point? That one extra number gets **all 3,024 cases right**.

**[Build both algorithms in Python](system/DYNAMICS.md)** · Start with one bit and see why the slope works.

## Try it as a language problem

Two 25-bit strings have identical counts of every substring up to length 11. Their fractions still cancel differently. What would a language model need to keep track of?

- [Try the two strings and explore the NLP dataset](system/QUESTIONS.md)
- [Ask a model to find the missing leg](system/README.md)
- [Read the MathOverflow discussions behind the comparison](MATHOVERFLOW.md)

<a id="status-language"></a>
<a id="attribution"></a>

## Research notes

[Ravi Bajaj](https://github.com/rbajaj5) · AI-assisted research. The calculations above concern finite families of rational cycles. These checks say nothing about convergence of integer Collatz orbits. The prompts come with answer keys. We report no model scores.

The project grew out of [supercongruence work](PROOF.md) by Ravi Bajaj and Alexander Burns on Peter Bala’s conjecture for Paul D. Hanna’s sequence A183068. The [word-counting method](COLLATZ.md#where-the-august-method-enters) came later.

<a id="reproduction"></a>
<a id="start-here"></a>
<a id="core-theorem"></a>
<a id="the-same-powered-valuation-different-primitive-counts"></a>
<a id="apéry-numbers"></a>
<a id="later-work"></a>
<a id="portfolio-dashboard"></a>
<a id="explore-the-collection"></a>
<a id="current-review-queue"></a>
<a id="repository-structure"></a>
<a id="public-research-policy"></a>

[Run the checks](system/README.md#reproduce) · [Claim status](RESULT_INDEX.md) · [Research map](system/MAP.md) · [Technical index](REFERENCE.md)
