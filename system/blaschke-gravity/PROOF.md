# What the radial oscillation measures

For **any** probability law on $[0,\infty]$, one fixed Blaschke product gives a radial mean with cluster diameter $2c$ times the probability assigned to infinity. The constant $c>0$ is explicit. No fixed finite list of means of continuous functions determines that probability over the same class of laws.

**Status.** Machine-audited proof draft. The analysis in §§1–3 and §§5–6 is independent of celestial mechanics. Section 4 is conditional on the cited Newtonian results. No claim of priority or peer review. [Audit and source checks](AUDIT.md) · [Try the questions](NLP.md) · [Overview](README.md)

Run `python3 system/blaschke-gravity/check_blaschke_gravity.py` from the repository root with Python 3.10 or later.

## 1. A fixed product on the disk

Map a radius $\rho$ to $\zeta=(\rho-i)/(\rho+i)$, with $\zeta(\infty)=1$. Write $\nu$ for the induced probability on the circle and $e=\nu(\{1\})$. The analytic argument also applies to arbitrary probability measures on the circle.

For $j\ge1$, set $L_j=2^j$, $a_j=(L_j-1)/(L_j+1)$ and define

$$
b_j(z)=\frac{a_j-z}{1-a_jz},\qquad B_n(z)=\prod_{j=1}^n b_j(z),\qquad
B(z)=\prod_{j\ge1}b_j(z).
$$

The [Blaschke condition](https://encyclopediaofmath.org/wiki/Blaschke_product) holds since $1-a_j\le 2^{1-j}$. Each factor maps the closed disk to itself and has modulus one on its boundary. The identity $1-b_j(z)=(1-a_j)(1+z)/(1-a_jz)$ and telescoping yield

$$
\sup_{|z|\le r}|B(z)-B_n(z)|\le 2^{1-n}\frac{1+r}{1-r}\qquad (0\le r<1).
$$

For $|\zeta|=1$, $0\le v\le1$, the triangle inequality gives $|1-\zeta|\le2|1-v\zeta|$. Taking $v=a_j r$ gives uniform product convergence on the closed radial sectors $|1-\zeta|\ge\eta>0$, $0\le r\le1$. Thus $B(r\zeta)\to B(\zeta)$ at every $\zeta\ne1$. At the exceptional point the partial products satisfy $B_n(1)=(-1)^n$. This last observation alone does not determine the radial behavior of $B$.

**Independent sign check.** Under $T(z)=(3z+1)/(z+3)$ the Cayley coordinate $(1+z)/(1-z)$ doubles. Hence $b_1(T(z))=-z$ and $b_j(T(z))=b_{j-1}(z)$ for $j\ge2$. In particular $B(T(z))=-zB(z)$.

## 2. The exact cluster segment

Define the interior mean and the contribution off the exceptional point by

$$
F(r)=\int B(r\zeta)\,d\nu(\zeta),\qquad
H=\int_{\zeta\ne1} B(\zeta)\,d\nu(\zeta).
$$

**BG-RAD.** The set of limits of $F(r_k)$ over sequences $r_k\uparrow1$ is the horizontal segment

$$
\boxed{H+e[-c,c]},\qquad
c=\prod_{k=0}^{\infty}\left(\frac{2^k\sqrt2-1}{2^k\sqrt2+1}\right)^2
\approx0.001618480582427047.
$$

**Proof.** Dominated convergence off $1$ gives $F(r)=H+eB(r)+o(1)$, even if finite radii accumulate at infinity. Put $r=(2^{n+u}-1)/(2^{n+u}+1)$ with $0\le u\le1$. Let $f(x)=(2^x-1)/(2^x+1)$. Direct substitution gives $b_j(r)=f(j-n-u)$. Splitting at $j=n$ yields

$$
B(r)=(-1)^n\prod_{k=0}^{n-1} f(k+u)\prod_{k=0}^\infty f(k+1-u).
$$

The unsigned product differs uniformly from $G(u)=\prod_{k\ge0} f(k+u)f(k+1-u)$ by at most $\sum_{k\ge n}2^{1-k}=2^{2-n}$. The same summable estimate on both tails proves continuity. The product vanishes at 0 and 1 and is positive inside. For $x>0$,

$$
(\log f)''(x)=-(\log 2)^2\frac{\cosh(x\log 2)}{\sinh^2(x\log 2)}<0.
$$

Each paired factor is therefore largest at $u=1/2$. By continuity $G$ takes every value in $[0,c]$. Each fixed $u$ can be followed through even or odd $n$, realizing both signs. Uniform convergence excludes any other limits. This proves the claim, including $e=0$.

With $K$ paired factors, truncation of $c$ incurs absolute error at most $2^{3-K}$, by summing the two tails of $1-f$. Rational bounds on $\sqrt2$ now make $c$ computable. The [verifier](check_blaschke_gravity.py) uses integer square roots and exact rational arithmetic to certify

$$
0.0016184805824270469607997<c<0.0016184805824270469607998.
$$

**Which samples matter?** For $r_n=(2^{n+1/2}-1)/(2^{n+1/2}+1)$,

$$
e=\lim_{n\to\infty}\frac{\Re F(r_{2n})-\Re F(r_{2n+1})}{2c}.
$$

At finite $n$ the quotient can fall outside $[0,1]$. Sampling at the zeros instead gives $F(a_n)\to H$ for every law, including $\delta_\infty$. Convergence along that sequence cannot certify that $e=0$.

**A quantitative check.** For finite $\rho$ and $0<r<1$,

$$
|B(r\zeta)-B(\zeta)|\le
\min\left(2,\frac{1-r}{\sqrt r}(1+\rho^2)\right).
$$

Indeed $|1-a r\zeta|^2-r|1-a\zeta|^2=(1-r)(1-a^2r)\ge0$. Subtract each pair of factors and telescope. This bounds the difference by $(1-r)/\sqrt r$ times the sum of the Poisson kernels below, at most $1+\rho^2$. For the semicircle law with $M=\int_{\rho<\infty}(1+\rho^2)\,d\nu<\infty$ the error in replacing $F(r)$ by $H+e(-1)^nG(u)$ is at most $(1-r)M/\sqrt r+e2^{2-n}$. The cluster theorem has no moment assumption.

## 3. Two normalizations of the logarithmic derivative

**BG-KERNEL.** For $|\zeta|=1$, direct differentiation gives the [Poisson-kernel identity](https://math.illinois.edu/system/files/2020-09/X.%20Yang-4.pdf#page=4)

$$
\frac{\zeta B_n'(\zeta)}{B_n(\zeta)}
=\sum_{j=1}^n\frac{1-a_j^2}{|\zeta-a_j|^2}
=\sum_{j=1}^n L_j\frac{1+\rho^2}{L_j^2+\rho^2}.
$$

Here $|\zeta-a|^2=((1-a)^2\rho^2+(1+a)^2)/(1+\rho^2)$, interpreted by continuity at infinity.

1. **Unit integral in angle.** The measures $d\arg B_n(e^{i\theta})/(2\pi n)$ tend weakly to the unit point mass at angle zero. Each factor winds once, so its angular derivative divided by $2\pi$ integrates to one. Its mass outside any neighborhood of zero tends to zero by the displayed formula. Averaging preserves this limit.
2. **Unit peak as a detector.** Divide the displayed sum by $P_n=\sum_{j\le n}L_j=2^{n+1}-2$ and call it $K_n(\rho)$. It is a weighted average of decreasing terms $(1+\rho^2)/(L_j^2+\rho^2)$. Hence $0\le K_n\le1$ and $K_n(\infty)=1$. For finite $\rho$, $K_n\le(1+\rho^2)\sum_{j\le n}2^{-j}/P_n\to0$.

Thus bounded convergence yields $\mathbb E K_n\downarrow e$. The second argument avoids pairing a limiting Dirac distribution with another possibly singular measure.

## 4. What follows for Newtonian gravity

**BG-GRAV. Conditional on the [December 29 preprint](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/paper.pdf).** Use $N\ge2$ positive masses with $\sum_j m_j=1$ and gravitational constant one, in two or three spatial dimensions. Write $R$ for the oracle of the mass ratios. Use a full phase-space probability law computable in $R$ with strictly positive continuous density and a positive time $t$ computable in $R$. These hypotheses do not include the fixed-scale triangle below. Let $T_+$ be the forward lifetime and $s=\Pr(T_+>t)$.

**Center first.** At launch subtract the center of mass and its velocity, a computable linear operation in $R$. The centered launch law is a computable pushforward. Galilean translation preserves the lifetime and collisions. Proposition 2.2 gives null collision ends in the original full law, hence also after this projection. Lemma 2.9 needs null collision ends, not a positive density on a constrained joint level. Applying centering only after compactifying the full state would be unjustified. A common translation to infinity can leave any fixed centered configuration behind.

With $Q=\sum_j m_j q_j$, use the centered mass radius

$$
\rho^2=\sum_j m_j |q_j-Q|^2=\sum_{i<j}m_i m_j|q_i-q_j|^2.
$$

In the paper's §2.4 centered position chart $(U,V)=(2y,|y|^2-1)/(1+|y|^2)$, $|y|=\rho$. Our circle coordinate is $\zeta=V-i\|U\|$, including the north pole $(0,1)$. Thus this is a computable continuous function on the compactification. The extension at and after explosion gives $\nu(\{1\})=1-s$ up to the collision-null set. The point is an atom only if this mass is positive.

**Computable observations.** Lemma 2.9 and Corollary 2.10 apply to both real components of $B(r\zeta)$ and to $K_n$. All are bounded by one. From a name of any $0\le r<1$, find a rational upper bound strictly less than 1 and apply the tail estimate in §1. Thus $F(r)$ is computable relative to $R$ and the given name, and $S_n=1-\mathbb E K_n$ is uniformly computable in $R$ with $S_n\uparrow s$.

- For $2\le N\le5$, Proposition 2.2 gives $s=1$. The radial limit exists. A modulus for $S_n$ follows by dovetailing strict comparisons to $1-2^{-k}$.
- For $N\ge6$, Corollary 1.2 gives a Martin-Löf random $s$ relative to $R$ and $R\oplus s\equiv_T R'$. Writing $D$ for the cluster diameter, **$R\oplus D\equiv_T R'$** follows by the computable invertible relation $D=2c(1-s)$. In particular a computable error guarantee for the midpoint extraction would contradict this conclusion.

If $s-S_{m(k)}\le2^{-k}$, then $R$ and the modulus $m$ compute $s$ by evaluating $S_{m(k+1)}$ to error $2^{-k-1}$. Conversely $R'$ computes $s$ and can dovetail strict searches for a modulus. This concerns the modulus of $S_n$, not a computable rate for arbitrary laws.

**Rate comparison, $N\ge6$.** Let $q_x(n)$ be the probability of survival with the entire position vector in the box of radius $n$. Corollary 18.1 gives uniformly $R$-computable nondecreasing approximants to $s$. Lemma 7.5 for equal random limits, applied to $S_n$ and $q_x(n)$, therefore gives

$$
s-S_n\sim s-q_x(n),\qquad n(s-S_n)\longrightarrow\infty.
$$

The last conclusion uses Corollary 18.1(iii). These are statements about probabilities over launches. They provide no procedure for predicting a particular explosion or solving the halting problem.

## 5. A bounded triangle as a control

**BG-TRI.** For three positive masses summing to one, choose $(q_1,q_2,q_3)=(0,1,1+u e^{-4i\alpha})$, $u=5e^{-4\beta}>0$, and uniform $\alpha$ over a period of length $\pi/2$. The phase is an auxiliary variable. Substitution gives $\rho^2=A+D_0\cos(4\alpha)$ with

$$
A=m_1m_2+m_2m_3u^2+m_1m_3(1+u^2),\qquad D_0=2m_1m_3u.
$$

The two inverse branches of cosine give density $1/(\pi\sqrt{D_0^2-(x-A)^2})$ on $(A-D_0,A+D_0)$. Integrating the detector via the tangent half-angle substitution gives

$$
\mathbb E K_n=\frac1{P_n}\sum_{j=1}^n L_j\left(1-\frac{L_j^2-1}{\sqrt{(L_j^2+A)^2-D_0^2}}\right).
$$

For equal masses $1/3$ and $u=1$, the first, fourth, eighth and twelfth means are approximately $0.324155,0.042290,0.002654,0.000166$. At $\alpha=\pi/4$, vertices 1 and 3 coincide but $\rho^2=2/9$. There is no escape mass in this bounded control. It is a family of shapes with a chosen scale, not a Newtonian orbit.

## 6. What finitely many measurements miss

**BG-FIN.** Fix any finite list of real continuous functions on $[0,\infty]$ and any $0<\varepsilon<1$. Two finitely supported probability laws can agree on every listed mean, with one assigning zero to infinity and the other more than $1-\varepsilon$. This covers any fixed finite collection of $K_n$ and the real and imaginary parts of $B(r\zeta)$ for fixed $r<1$. This is a separate result for arbitrary laws. The two laws need not be realizable by Newtonian launches.

**Proof.** Append the constant 1 to the observation vector $v(x)$. Select a basis $v(x_i)$ of the span of all finite-radius vectors. The span is finite-dimensional and closed, so it includes $v(\infty)$. For large finite $T$ distinct from the basis nodes write

$$
v(\infty)-v(T)=\sum_i c_i(T)v(x_i).
$$

Every coefficient tends to zero by continuity of coordinates in a fixed basis. The signed measure $\delta_\infty-\delta_T-\sum_i c_i(T)\delta_{x_i}$ integrates each observation and the constant to zero. Its positive and negative parts have equal mass tending to 1. Divide each by that mass. Only the positive part has weight at infinity, and that weight tends to 1.

### Exact witnesses for a detector prefix

For $1,K_1,\ldots,K_n$, take $x=\rho^2$ and $D_n(x)=\prod_{j=1}^n(x+4^j)$. Each observable is a rational function $g(x)=P(x)/D_n(x)$ with $\deg P\le n$. Its value at infinity is the coefficient of $x^n$ in $P$. At any $n+1$ distinct finite nonnegative nodes $x_i$, comparing that coefficient in the Lagrange interpolation formula gives

$$
g(\infty)=\sum_{i=0}^n w_i g(x_i),\qquad
w_i=\frac{D_n(x_i)}{\prod_{k\ne i}(x_i-x_k)}.
$$

The constant gives $\sum w_i=1$. Split $\delta_\infty-\sum_i w_i\delta_{\sqrt{x_i}}$ by sign and normalize as above. Fixing the first $n$ nodes and sending the last to infinity makes its weight tend to 1 and the others tend to 0.

**The very next reading separates these two laws.** Let $\mu=\delta_\infty-\sum_i w_i\delta_{\sqrt{x_i}}$ before normalization and $A=4^{n+1}$. Partial fractions give

$$
\frac{D_n(z)}{\prod_i(z-x_i)}=\sum_i\frac{w_i}{z-x_i}.
$$

Evaluate at $z=-A$. Since $\mu$ annihilates $1,K_1,\ldots,K_n$, only the last term in $K_{n+1}$ contributes. Writing $(1+x)/(A+x)=1-(A-1)/(A+x)$ yields

$$
\int K_{n+1}\,d\mu
=\frac{2^{n+1}(A-1)}{P_{n+1}}
\frac{\prod_{j=1}^n(A-4^j)}{\prod_{i=0}^n(A+x_i)}>0.
$$

After normalization the gap is divided by the mass of the positive part. This gap can be arbitrarily small even as the difference in probabilities at infinity tends to one.

For $n=1$, choose $x_0=1,x_1=4$. Then $\delta_2$ and $(5/8)\delta_1+(3/8)\delta_\infty$ both give $\mathbb E K_1=5/8$. Their second readings are $3/8$ and $69/136$. That resolves this pair only. The verifier constructs fresh pairs for prefixes through length 12.

[Return to the exercise](NLP.md) · [Review the source dependencies](AUDIT.md)
