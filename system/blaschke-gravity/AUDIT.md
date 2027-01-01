# Independent check of the Blaschke argument

[Overview](README.md) · [Audited proof](PROOF.md) · [Verifier](check_blaschke_gravity.py) · [Model questions](NLP.md)

**January 1, 2027 · Machine-assisted review.** The cluster formula and normalized detector pass rederivation. The Newtonian corollary follows conditionally once the center of mass is removed in the correct order. The finite-observation argument in §6 extends the earlier note. This review checks the deductions from the cited results. The underlying dynamics, the preprint's dependencies and literature priority remain outside this audit.

## Which results come from the paper?

Source checked directly against the 114-page PDF of OpenAI, [*Universal computation and algorithmic randomness in Newtonian gravity*](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/paper.pdf), dated December 29, 2026. The link pins commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`. Page numbers below are printed page numbers.

| Source | Input used in [§4](PROOF.md#4-what-follows-for-newtonian-gravity) | Boundary checked |
| --- | --- | --- |
| Theorem 1.1 and Corollary 1.2, pp. 1–2 | From six bodies on, survival probability $s$ is Martin-Löf random relative to the mass ratios $R$, with $R\oplus s\equiv_T R'$. | Keep the positive masses, planar or spatial system, positive $R$-computable time and $R$-computable full phase law with strictly positive continuous density. The preprint's word decoder is a different observation. |
| Proposition 2.2, p. 9 | Collision ends are null for that law. Through five bodies almost all launches are complete. | The exceptional centered planar two-body joint level with zero angular momentum is outside this use. |
| §2.4 and Lemma 2.9, p. 14 | At and beyond explosion the extended centered state is at infinity. Its path law is computable with the stated oracle and null collision hypothesis. | Center initial positions and velocities before passing to the compactification. The position and velocity vectors have separate points at infinity. |
| Corollary 2.10, p. 15 and discussion on p. 16 | Integrals of bounded computable continuous observables are computable given a bound. The paper already uses continuous tests decreasing to the mass at infinity. | Each Blaschke observation has a bound of one. The indicator of infinity is discontinuous. |
| Lemma 7.5, pp. 44–45 | Two uniformly $R$-computable nondecreasing approximations to the same relative random real have asymptotically equal errors. | Apply it to $S_n$ and $q_x(n)$, both tending to $s$. The oscillating midpoint quotient is ineligible. |
| Corollary 18.1, pp. 110–111 | The probability $q_x(n)$ of surviving with all position coordinates in $[-n,n]$ has the stated computability and slow convergence properties. | Use the integer radii $n$ in part (iii). No equality of the two detectors at finite indices is needed. |

The detector based on a logarithmic derivative and the exact oscillation segment are deductions in this repository. The normalization of the factors agrees with the [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Blaschke_product) for positive zeros. The finite phase derivative is the standard identity in [Kovalev and Yang, equation (2.2), p. 4](https://math.illinois.edu/system/files/2020-09/X.%20Yang-4.pdf#page=4).

## What the review changed or tested

1. **Centering.** The earlier argument passed too quickly from the full state to its centered radius. Translate two different configurations by vectors growing without bound. Both full position vectors approach the same compactified point while their centered radii can stay different. Centering at launch avoids this discontinuity. In the centered chart $(U,V)$ the required map is just $V-i\lVert U\rVert$.
2. **Signs and limits.** Alternation of finite products at 1 cannot establish the radial limit set of the infinite product. Splitting at the nearest dyadic scale gives uniform convergence of the unsigned profile. Log concavity locates the peak. The substitution $T(z)=(3z+1)/(z+3)$ independently gives $B(T(z))=-zB(z)$.
3. **Normalization.** Dividing the phase derivative by the degree describes a probability density in angle with respect to normalized arc length. Its value at 1 diverges. Dividing by the peak gives the bounded detector. This is the normalization needed for integration against arbitrary measures, including atoms.
4. **Computability.** With diameter $D=2c(1-s)$, the degree statement is $R\oplus D\equiv_T R'$ for six or more bodies. Dropping the oracle for arbitrary noncomputable masses would require a separate argument. Computing a finite mean does not supply a stopping rule for estimating $D$.
5. **Finite information.** The constant coordinate in §6 forces equal total positive and negative masses in the signed construction. Rational interpolation gives explicit pairs with matching prefixes and a strictly positive next difference. These laws are unrestricted. The argument does not show that the pairs occur among Newtonian launch laws.
6. **Scope of the triangle.** The phase is sampled at fixed scale. A coincidence of vertices leaves a finite mass radius. No three-body dynamics or six-body randomness follows from the triangle calculation.

## Reproduce the checks

From the repository root, run with Python 3.10 or later and assertions enabled. No external packages or network calls are required.

```sh
python3 system/blaschke-gravity/check_blaschke_gravity.py
python3 system/blaschke-gravity/probes.py --self-test
```

To check a downloaded source copy too, append `--paper /path/to/paper.pdf` to the first command. The SHA-256 digest identifies the bytes reviewed. It establishes no mathematical claim.

```text
c8f4b8840877b03d98f628ea220a3a6353d11482e8d1a5e23f2f482af0d408e8
```

| Check | Range and observed result |
| --- | --- |
| Exact interval for $c$ | 100 paired factors, integer bounds for $\sqrt2$ at 45 decimal places and tail $8/2^{100}$. The resulting interval lies strictly between 0.0016184805824270469607997 and 0.0016184805824270469607998. |
| Exact matching laws | Verified the 5/8 example. For every prefix length $n=1,\dots,12$, used radii $1,\dots,n,2^{100}$ and infinity. All first $n$ means agree. Atom probabilities differ by more than 0.999999. The exact next difference agrees with §6. |
| Numerical derivative | Direct product rule at 304 radii including zero and infinity, degrees 1 through 14, seed 2027. All 4,256 comparisons passed. Maximum absolute error about $7.39\times10^{-13}$. |
| Numerical triangle | Three mass and scale choices at four degrees, 2,048 angular samples each. All 12 means agree with the arcsine integral to within $10^{-12}$. |
| Numerical radial profile | Direct complex multiplication of 190 factors at 110 decimal digits of working precision. All 136 comparisons passed the §2 bound with $10^{-27}$ numerical slack. The law on $0,1/8,2,7,\infty$ has weights $(1,2,2,1,2)/8$. The midpoint pair 40 and 41 gives 0.250000000076 for a known atom of 1/4. |
| NLP controls | Seven pairs with opposite labels, exact finite examples, scoring controls and rejection of malformed submissions. These original controls use synthetic predictions. See the [separate model pilot](pilot/README.md) for observed answers. |

### A finite radius that looks like escape

Give all the probability to the finite radius $2^{100}$. The true atom at infinity is zero. The signed quotient from §2 gives these numerical results.

| Midpoint indices | Quotient |
| --- | ---: |
| 40 and 41 | 1.000000000002 |
| 98 and 99 | 3.654647768087 |
| 122 and 123 | −0.000000000015 |

The middle row rules out interpreting that finite quotient as a probability. The bounded derivative means stay in $[0,1]$ throughout. None of these computations simulates a gravitational launch or estimates a halting probability. The universal statements rest on the [proof](PROOF.md).
