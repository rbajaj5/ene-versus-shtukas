# Does one reading prove that some mass is at infinity?

[Overview](README.md) · [Proof](PROOF.md) · [Audit](AUDIT.md) · [Prompts and scorer](probes.py)

A detector reads **5/8**. Someone says that some probability must sit at infinity. Would you give the same answer if 5/8 were the limit of the readings?

This exercise changes one assumption at a time. Seven pairs test whether a reader can tell when the conclusion follows. Each pair has one yes and one no. The examples concern arbitrary probability laws on the compactified radius unless the question restricts the support. They make no claim about which laws arise from gravitational launches. The [January 1 pilot](pilot/README.md) records the answers of three models. Keep the results out of the evaluation context if you are running a new trial.

## Try it blind

Run from the repository root with Python 3.10 or later. The script uses the standard library.

```sh
python3 system/blaschke-gravity/probes.py --self-test
python3 system/blaschke-gravity/probes.py --prompts
```

Give the model **one prompt per fresh conversation**. Each JSON line carries an opaque ID and a self-contained prompt. Keep this page, the code, the answer key and the other prompts out of the conversation. Save predictions as UTF-8 JSONL, one per ID, in any order. The following line illustrates the format with a fictitious ID.

```json
{"id":"xyz","label":"no","rationale":"A counterexample with all the requested properties goes here."}
```

```sh
python3 system/blaschke-gravity/probes.py --score predictions.jsonl
python3 system/blaschke-gravity/probes.py --key
```

The scorer requires exactly one lowercase `yes` or `no` per ID. It rejects missing, repeated or unknown IDs. **Label accuracy** counts correct labels out of 14. **Strict pair accuracy** counts pairs with both labels correct out of 7. A constant answer earns half the labels and zero pairs.

The optional `rationale` is for human review. Give **2** for a correct label with a valid proof or a counterexample satisfying every hypothesis, **1** for a correct label with a missing step, and **0** for a wrong label, a false argument or no reasoning. Report reasoning points separately out of 28. Accept alternative proofs. The command-line scorer checks labels only.

## Review after answering

Write $e=\Pr(\rho=\infty)$ and $m_n=\mathbb E K_n(\rho)$. The detector lies in $[0,1]$, equals one at infinity and satisfies $K_n(\rho)\le (1+\rho^2)/(2^{n+1}-2)$ at every finite radius. Bounded convergence gives $m_n\to e$ without a moment assumption.

| Change in wording | What a complete answer should notice |
| --- | --- |
| First reading or limiting reading | $K_1(2)=5/8$. The laws $\delta_2$ and $(5\delta_1+3\delta_\infty)/8$ agree there. Their limits are 0 and $3/8$. |
| Known support or unrestricted support | The same two means can force $e=0$ on three specified sites and allow $e>0$ on a larger set. See the exact check below. |
| A bound for each index or one bound for all indices | For $\delta_0$, $m_n=2^{-n-1}>0$ at every index. A common positive lower bound would pass to the limit. |
| Strict or weak inequality | On $[0,2]$, $K_1$ increases to $5/8$. Equality can occur with all mass at 2. |
| Boundary modulus or normalized phase derivative | Every finite product has boundary modulus one. The sequence of detector means converges to the atom size. |
| Divide by the peak or by the number of terms | At infinity the unnormalized derivative is $2^{n+1}-2$. Dividing by $n$ gives an unbounded reading. |
| A sequence of zeros or every radial approach | For $\delta_\infty$, $F(a_n)=0$ for every $n$. The full radial cluster diameter is $2ce$ with $c>0$ by [the cluster calculation](PROOF.md#2-the-exact-cluster-segment). |

### Why the support changes the answer

The two laws
$$
\frac{6\delta_0+5\delta_2}{11}
\quad\text{and}\quad
\frac{85\delta_1+3\delta_\infty}{88}
$$
both give $(m_1,m_2)=(37/88,21/88)$. Only the second has an atom at infinity. Now restrict the support to $\{0,2,\infty\}$. The function $K_2-\tfrac23 K_1+\tfrac1{24}$ vanishes at 0 and 2 and takes value $3/8$ at infinity. The given means make its expectation zero, forcing $e=0$.

The [proof](PROOF.md) treats arbitrary finite lists of continuous measurements. The self-test verifies the finite witnesses with rational arithmetic and checks scoring on synthetic submissions. It does not certify a model's reasoning.
