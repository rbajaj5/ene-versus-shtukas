# When does a reading of 5/8 prove escape?

[Proof](PROOF.md) · [Independent audit](AUDIT.md) · [Python verifier](check_blaschke_gravity.py) · [NLP exercise](NLP.md) · [Card game](../../README.md)

Imagine a detector that says how far apart the bodies in a system are. We repeat the experiment and average its readings. The first setting gives a score of $(1+\rho^2)/(4+\rho^2)$ at radius $\rho$ and 1 at infinity. Later settings make the score shrink toward zero at every finite radius. It stays at 1 at infinity.

> **A.** The **first** average is 5/8. Must some probability sit at infinity?
>
> **B.** The **limit** of the averages is 5/8. Must some probability sit at infinity?

<details>
<summary>See two populations that fool the first setting</summary>

| Population | First average | Second average | Limit |
| --- | ---: | ---: | ---: |
| Everyone at radius 2 | 5/8 | 3/8 | 0 |
| Five eighths at radius 1, three eighths at infinity | 5/8 | 69/136 | 3/8 |

**A is no.** Either row fits. **B is yes.** The scores stay between zero and one, so the limit of the averages equals the probability at infinity. In B that probability is exactly 5/8.

The second setting distinguishes the rows above. For *any* finite number of settings, we can construct a new pair of populations that agree exactly through that setting and disagree at the next. Their probabilities at infinity can differ by almost one. [See the construction](PROOF.md#6-what-finitely-many-measurements-miss).

</details>

This is a second version of the [missing clue problem](../README.md). The shared question is which information survives a measurement. The products here are ordinary products of complex functions. We use no identification between a Blaschke product, an eñe product and a shtuka.

## Why a Blaschke product?

One function does two jobs. Take zeros $a_j=(2^j-1)/(2^j+1)$ and form $B(z)=\prod_{j\ge1}(a_j-z)/(1-a_jz)$. The normalized phase derivatives of its finite products give the detector settings above. The infinite product gives a separate measurement.

Send $\rho$ to $\zeta=(\rho-i)/(\rho+i)$ on the unit circle, with infinity going to 1. Average $B(r\zeta)$ over the population and let $r$ increase toward 1. Every finite radius contributes a settled value in the limit. At infinity the product keeps oscillating. The full set of limiting averages forms a horizontal line segment of length

$$
2c\,\Pr(\rho=\infty),\qquad c\approx 0.001618480582427047.
$$

[The calculation](PROOF.md#2-the-exact-cluster-segment) works for every probability law on the compactified radius. It needs no moment assumption.

## What does gravity add?

The [OpenAI preprint of December 29, 2026](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/paper.pdf) supplies a physical setting where the probability at infinity means failure to survive to the observation time. We first remove the motion of the center of mass. This keeps a shared translation from masquerading as separation.

Under the [stated launch hypotheses](PROOF.md#4-what-follows-for-newtonian-gravity), the segment collapses to a point for two through five bodies. From six bodies onward, we can compute each finite detector mean relative to the mass ratios. No algorithm with just those ratios can give a guaranteed convergence rate to the limiting probability.

**Status as of January 1, 2027.** Machine-audited proof draft. The gravity application assumes the preprint's results. The examples in the table are probability laws chosen for the exercise. No physical realization of those laws, priority or peer review is claimed.

## Try the checks

From the repository root, use Python 3.10 or later with the standard library.

```sh
python3 system/blaschke-gravity/check_blaschke_gravity.py
python3 system/blaschke-gravity/probes.py --self-test
python3 system/blaschke-gravity/probes.py --prompts
```

The [audit](AUDIT.md) separates exact arithmetic from numerical stress tests. The [seven prompt pairs](NLP.md) test whether changing a quantifier, a support assumption or a limit changes the answer. Score both members together. In a [blind pilot with three models](pilot/README.md), the models got 41 of 42 labels right. One correct label came with a false bound.
