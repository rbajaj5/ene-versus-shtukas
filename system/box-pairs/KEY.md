# Seven changes that reverse the answer

[Results](README.md) · [Questions without labels](prompts.jsonl) · [Exact controls](check_math.py) · [Source proof](../../related-results/RectangularBoxesAt3.md)

**Status.** Deductions for this experiment, conditional on the supplied premises. The source is a proof draft. The examples and finite checks below do not establish the source theorem or priority.

## What division removes

For a positive integer box $(a,b,c)$, let $P_j$ be the number of plane partitions after $j$ simultaneous triplings. Use $v=v_3$, $v(0)=+\infty$, $D=abc(a+b+c)$, $d=v(D)$ and $h=v(P_0)$. The prompts give the quotient law. The rest follows by keeping the scale of the count.

$$
Q_j=\frac{P_j}{P_{j-1}^3}-1,\qquad
\Delta_j=P_j-P_{j-1}^3=P_{j-1}^3 Q_j.
$$

Since $v(Q_j)=4j+d>0$, the factor $1+Q_j$ is a unit. Hence $v(P_j)=3v(P_{j-1})=3^j h$, so

$$
v(\Delta_j)=4j+d+3^j h.
$$

For a thin box $(1,1,n)$ we have $P_0=n+1$ and $D=n(n+2)$. This gives four useful witnesses.

| $n$ | $d$ | $h$ | $v(Q_1)$ | $v(\Delta_1)$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 1 | 4 | 7 |
| 5 | 0 | 1 | 4 | 7 |
| 8 | 0 | 2 | 4 | 10 |
| 27 | 3 | 0 | 7 | 7 |

## Readings

**q7m, no.** At $r=1$, the rows 2 and 27 have equal difference valuations and unequal quotient valuations.

**w9s, yes.** Within any box, $v(\Delta_{r+2})-v(\Delta_r)=8+8\cdot3^r h$. Agreement at both levels forces equal $h$, then equal $d$ by the first reading. This determines $v(Q_r)$.

## Correction

Assume $3\nmid D$. The correction function must return $h$ because the excess from the scale is exactly $3^r h$.

**t6k, yes.** From $v(\Delta_1)=4+3h$ take $f(x)=(x-4)/3$ on integers congruent to 4 modulo 3 and zero elsewhere. The same rule works for all such boxes.

**u8a, no.** The rows 2 and 8 give the same input $v(Q_1)=4$ but require different corrections, 1 and 2.

## Carry

Both classes have $d=0$. The inequality is equivalent to $h\ge2$.

**f5n, no.** The row 5 has $h=1$.

**m4b, yes.** For each $s$ in $\{3,9\}$, $a\equiv b\equiv1$ and $c\equiv-1$ modulo $s$. In the supplied $G_s(x)$, complete blocks of $s$ successive indices have sum independent of $x$. Writing $b=qs+1$, the one remaining summand equals $q+1$ at $x=c$ and $q$ at $x=0$. Thus each scale contributes one. All remaining scales contribute nonnegative amounts.

## Jump

**g8h, yes. d3x, no.** Iterating $P_j=P_{j-1}^3(1+Q_j)$ gives

$$
J=\frac{P_{r+t-1}}{P_{r-1}^{3^t}}=\prod_{i=0}^{t-1}(1+Q_{r+i})^{3^{t-1-i}}.
$$

For $v(x)\ge1$, cubing raises the valuation of the deviation from one by exactly one, since $(1+x)^3-1=3x(1+x+x^2/3)$ and the parenthesis is a unit. Thus the factor at index $i$ differs from one at order $4r+t-1+d+3i$. The minimum occurs once, so the linear term at $i=0$ cannot cancel in the expanded product.

$$
v(J-1)=4r+t-1+d,\qquad
v(P_{r+t-1}-P_{r-1}^{3^t})=4r+t-1+d+3^{r+t-1}h.
$$

For the quotient the row 2 loses by one. For the difference we need $d+h\ge1$. If $d=0$, symmetry leaves residues $(1,1,2)$ and $(1,2,2)$ modulo 3. For completeness, MacMahon gives $P_0=\prod_{i=0}^{a-1}(c+i+b)!i!/((c+i)!(b+i)!)$. Legendre's formula yields the sum of $G_s(c)-G_s(0)$ over $s=3,9,\ldots$ defined in [the proof](../../related-results/RectangularBoxesAt3.md#why-the-starting-count-supplies-the-missing-factor). After removing complete blocks this is the excess overlap of $a\bmod s$ consecutive residues starting at $c$ with the last $b\bmod s$ residues, versus starting at zero. Starting at zero minimizes the overlap. At $s=3$ either displayed residue pattern contributes one, so $h\ge1$. This supplies the extra factor.

## Cancellation

**k5w, yes.** Write $A_j=Q_j/(3^{4j}D)$. The [leading logarithm](../../related-results/RectangularBoxesAt3.md#bound-the-remaining-terms) gives $A_j\equiv-1/4\pmod3$, as supplied. Indeed the one-step $L$ is $3^{4(j-1)}D$, and $\log(1+Q_j)-Q_j$ has valuation strictly above $v(Q_j)$. Now $Q_{r+1}-81Q_r=3^{4r+4}D(A_{r+1}-A_r)$. The last parenthesis contributes at least one more power.

**y2p, no.** When $h>0$, $v(\Delta_{r+1})-v(\Delta_r)=4+2\cdot3^r h>4$. Thus $81\Delta_r$ has strictly smaller valuation than $\Delta_{r+1}$. Their difference has order exactly $v(\Delta_r)+4$. Row 2 works for every $r$.

## Unit

Let $u(x)=x/3^{v(x)}$ for nonzero $x$. Write $u_j=u(P_j)$. Then $u_j=u_{j-1}^3(1+Q_j)$ and $u(\Delta_r)=u(Q_r)u_{r-1}^3$.

**z4c, yes.** Beginning with $u_0\equiv1\pmod3$, cubing adds at least one digit and $v(Q_j)\ge4j\ge j+1$. Induction gives $u_j\equiv1\pmod{3^{j+1}}$. One further cube at level $r-1$ proves the claim.

**v7e, no.** For $(1,1,3)$ we have $P_0=4$. At $r=1$ the two units differ by $u(Q_1)(4^3-1)$ and $v(63)=2<3$.

## Construction

For $(1,b,c)$ the two target readings are equivalent to $v(bc(1+b+c))=d$ and $v(\binom{b+c}{b})=h$.

**j2r, yes.** Given $d\ge1$, choose $b=3^d$. For any $h\ge0$ take

$$
c=b(2\cdot3^h-1)+1.
$$

Even for $h=0$, we have $c>b$. Also $c\equiv1\pmod b$ and $1+b+c\equiv2\pmod3$. This gives coprimality and the target $d$. In the product $\prod_{i=1}^b(c+i)/i$, for $1\le i\le b-2$ the valuation of $c+i$ equals that of $i+1$ because $0<i+1<b$. The penultimate numerator $c+b-1=2b3^h$ has valuation $d+h$ and the last is a unit. Subtracting $v(b!)$ leaves exactly $h$.

**b3v, no.** Fix any $b\ge2$ and take $K$ with $3^K>b$. Request $d=v(b)+2K$ and $h=1$. The first target forces $v(c)+v(1+b+c)=2K$. Thus $3^K$ divides at least one of $c$ and $1+b+c$. In the first case $v(c+i)=v(i)$ for $1\le i\le b$. In the second case $v(c+i)=v(b+1-i)$ on the same range. Either way the numerator and denominator of the product have equal valuations, contradicting $h=1$. This obstruction holds even without the coprimality requirement.
