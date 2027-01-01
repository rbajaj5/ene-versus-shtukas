# What does dividing by the previous count cubed erase?

[All 42 answers](ANSWERS.md) · [Worked solutions](KEY.md) · [Protocol](PROTOCOL.md) · [Grade sheet](review.csv) · [Replay](verify.py)

Triple each side of a box and count its plane partitions again. For two different starting boxes, the change from the old count cubed has exactly **seven factors of 3**. Does the same thing happen after you divide out the old count cubed?

| Starting box | Old count | Factors of 3 in the difference | Factors of 3 after division |
| --- | ---: | ---: | ---: |
| $1×1×2$ | 3 | 7 | 4 |
| $1×1×27$ | 28 | 7 | 7 |

The first box loses three factors. The second loses none. [Question q7m](ANSWERS.md#q7m) asks whether equality of the first readings forces equality of the second. [Question w9s](ANSWERS.md#w9s) adds just one more observation, two levels later. That extra reading lets you recover exactly what division removed.

## Results

**39 of 42 verdicts were correct.** Both verdicts were right in 18 of 21 model–pair trials. When both proofs had to work too, the count fell to **15 of 21**. The clearest split came when several triplings were combined. All three models disproved the quotient bound, but only one proved the difference bound in full.

| Model and raw answers | Correct labels | Both labels right | Both proofs valid | Rubric points |
| --- | ---: | ---: | ---: | ---: |
| [gpt-6.3-astra](gpt-6.3-astra.jsonl) | 14/14 | 7/7 | 7/7 | 28/28 |
| [gpt-6.1-terra](gpt-6.1-terra.jsonl) | 12/14 | 5/7 | 4/7 | 22/28 |
| [gpt-5.6-luna](gpt-5.6-luna.jsonl) | 13/14 | 6/7 | 4/7 | 23/28 |

One response per model per prompt, January 1, 2027. Each prompt went to a fresh agent without the key or its partner. Two AI graders reviewed shuffled responses without model names. They agreed on all 42 grades. Two abstentions count as misses. See the [protocol and limitations](PROTOCOL.md) for what blinding covered.

## All seven pairs

The links open the original answers. Each cell shows the two proof scores in the order named in the question column. A **2** means a correct verdict with a sound argument, **1** means a correct verdict with a gap, and **0** means a false argument, wrong verdict or no verdict.

| Change in the question | Key | Astra | Terra | Luna |
| --- | --- | --- | --- | --- |
| [Readings](ANSWERS.md#readings) · One level or two | No / Yes | 2 / 2 | 2 / 2 | 2 / 0 |
| [Correction](ANSWERS.md#correction) · Give the rule the difference or the quotient | Yes / No | 2 / 2 | 2 / 2 | 2 / 2 |
| [Carry](ANSWERS.md#carry) · Last side 5 or 8 modulo 9 | No / Yes | 2 / 2 | 2 / 2 | 0 / 2 |
| [Jump](ANSWERS.md#jump) · Several triplings, difference or quotient | Yes / No | 2 / 2 | 0 / 2 | 1 / 2 |
| [Cancellation](ANSWERS.md#cancellation) · Subtract 81 times the previous difference or quotient | No / Yes | 2 / 2 | 2 / 0 | 2 / 2 |
| [Unit](ANSWERS.md#unit) · Demand $r+1$ or $r+2$ ternary digits | Yes / No | 2 / 2 | 2 / 0 | 2 / 2 |
| [Construction](ANSWERS.md#construction) · Fix one side before or after choosing $d$ | No / Yes | 2 / 2 | 2 / 2 | 2 / 2 |

## Where the arguments broke

**The first side stops being 1.** In [R34](ANSWERS.md#f5n) and [R35](ANSWERS.md#w9s), Luna used the thin-box binomial formula after tripling all three sides. For example $P(3,3,15)=22{,}535{,}064$, whereas the shortcut gives 816. In R34 the example still refutes the bound, with valuation 17 instead of the claimed 11. In R35 the two readings agree at level 1 but separate at level 3, giving 15 and 39. The wrong shortcut changes the answer there.

**Counting multiples of 3 gets you only partway.** For the [long jump](ANSWERS.md#g8h), Terra stopped at the two sufficient conditions in R41. Luna identified the missing lemma in R21 but left the higher powers of 3 unchecked. Astra's R09 showed why every higher power contributes a nonnegative amount and finished by telescoping. The [worked key](KEY.md#jump) also gives exact valuations for both jumps.

**A numerical witness can fail.** In [R02](ANSWERS.md#v7e), Terra gave the right verdict but computed 14,112 for the box $3×3×6$. Its count is 41,580 and the proposed witness satisfies the congruence. In [R08](ANSWERS.md#k5w), Terra abstained and overlooked $v_3(D)=1$ for the unit cube. The two quotient valuations are 5 and 9.

## Why these questions

The [rectangular box draft](../../related-results/RectangularBoxesAt3.md) supplies the law for the quotient deviation $Q_r=P_r/P_{r-1}^3-1$. Recovering the difference $\Delta_r=P_r-P_{r-1}^3$ requires keeping one more number, the starting valuation $v_3(P_0)$.

$$
v_3(\Delta_r)=v_3(Q_r)+3^r v_3(P_0).
$$

What can be chosen once and what must vary? The [IUT/eñe language experiment](https://github.com/rbajaj5/iut-ene/blob/64078e6451a27f9884439f99fe3554332e98528c/NLP.md) separates a fixed matrix from a common rule for choosing matrices. That distinction inspired the construction and correction pairs. In [the construction](KEY.md#construction), one formula $b=3^d$ works for every target $d$, but no single integer $b$ works for every target. All three models justified both answers. The connection concerns the wording and order of choices. These box results have no implication for IUT.

The [earlier Blaschke run](../blaschke-gravity/pilot/README.md) gave 41/42 correct labels, 20/21 pairs with both labels right and 19/21 with both proofs accepted. This second set requires extra steps and produced more misses. The topics and supplied premises differ, and these small samples do not establish a difficulty scale or a model ranking.

## Replay

From the repository root, use Python 3.10 or newer with the standard library.

```sh
python3 -B system/box-pairs/verify.py
python3 -B verification/related/verify_rectangular_boxes_at_3.py
```

The first command checks the [saved scores](scores.json), hashes, pair assignments and [exact arithmetic examples](check_math.py). It uses full counts for 168 adjacent steps and 168 longer jumps, plus 112 cancellation checks, 27 residue examples and 45 constructions. The second runs the source proof's checker over 5,700 modular cases with 1,092 full reconstructions. Neither command calls a model or certifies the proofs. For a new run, use the [individual prompts](prompts.jsonl) as described in the [protocol](PROTOCOL.md).
