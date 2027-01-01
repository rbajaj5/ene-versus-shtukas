# Eñe versus shtukas

**I shuffle nine cards numbered 0 through 8 and draw five. What’s the chance that all five are even?**

Out of 126 equally likely hands, only **0, 2, 4, 6, 8** wins. Your chance is 1 in 126.

Now a machine looks at the cards. It lights up for hands with **zero or four odd cards** and stays dark for every other hand.

**The light comes on. Is it now a 50–50 bet?**

<details>
<summary>Count the hands that can turn the light on</summary>

| What I drew | How many hands? |
| --- | ---: |
| All five even cards | 1 |
| All four odd cards and one of the five evens | 5 |

There are two possible explanations, but six equally likely hands. The chance of all evens is **1 in 6**.

</details>

<a id="try-it-with-two-rows"></a>

## What does this have to do with eñe and shtukas?

The game comes from a [rational Collatz calculation](COLLATZ.md). Each card names a string of bits. Arrange the five strings in a circle and you get a fraction. Every arrangement of the winning hand lets us cancel an extra factor of five.

- We turn each string into a function. The **shtuka** we build marks where it hits zero. That mark tells us whether the card is odd or even.
- **The eñe product** multiplies the five readings at each of three points. We keep the remainders after division by five. When they’re **3, 4, 2**, the light comes on. Two very different hands can give those same readings.

One more clue settles the bet. Keep the slope of the product at 3. A zero slope means all five cards are even.

**[Build the machine in Python](system/DYNAMICS.md)** · See which clues change the odds and check all 3,024 circular arrangements.

## Try it as a language problem

Two 25-bit strings have identical counts of every substring up to length 11. Their fractions simplify differently. What would a language model need to remember?

- [Try the two strings and explore the NLP dataset](system/QUESTIONS.md)
- [Ask a model to find the missing leg](system/README.md)
- [When does a reading of 5/8 prove escape?](system/blaschke-gravity/README.md) [Three models tried all seven pairs](system/blaschke-gravity/pilot/README.md). See which change of wording caused an error.
- [What does dividing by the previous count cubed erase?](system/box-pairs/README.md) The same three models tried seven pairs about rectangular boxes.
- [Read the MathOverflow discussions behind the comparison](MATHOVERFLOW.md)

<a id="status-language"></a>
<a id="attribution"></a>

## Research notes

[Ravi Bajaj](https://github.com/rbajaj5) · AI-assisted research. The card and string calculations concern finite families of rational cycles. The separate Blaschke example uses complex analysis and a conditional application to Newtonian gravity. These checks say nothing about convergence of integer Collatz orbits. The prompts come with answer keys. The model scores cover the Blaschke and rectangular box exercises.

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
