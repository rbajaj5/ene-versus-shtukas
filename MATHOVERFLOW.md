# Where eñe meets shtukas

[Home](README.md) · [Two prompts to try](system/README.md) · [Technical index](REFERENCE.md)

MathOverflow readers asked what the eñe product explains. Years later, other readers asked which objects deserve the name *shtuka*. **The comparison between them is ours.** As of December 31, 2026, I found no MathOverflow thread weighing the two against each other directly.

Our [rational Collatz experiment](system/DYNAMICS.md) asks how much survives when we multiply readings from a curve. We use a classical rank-one construction there.

There is also a direct connection in the literature. On page 4 of [Antoine-Auguste Le Blanc’s preprint](https://hexagonmath.org/pdf/2612.03103v1#page=4), each framed graph carries a power series as a label. The author combines two labels by eñe multiplication and draws the graph of the result. That choice matters. Tensoring the graph ideals would add divisors instead.

## Does multiplying roots explain a pattern in zeta zeros?

[The 2011 question](https://mathoverflow.net/questions/83027/what-is-ricardo-p%C3%A9rez-marcos-e%C3%B1e-product-does-it-explain-his-statistical-resul) grew out of a striking plot. Take pairs of zeros of the Riemann zeta function and subtract their heights. Why do some differences appear less often near the heights of other zeros?

[David Roberts](https://mathoverflow.net/a/83030) described pairing roots at each prime. His commenters asked how that relates to tensor products and what happens when Euler factors are reciprocals. [Nicolas Schmidt](https://mathoverflow.net/questions/83027/what-is-ricardo-p%C3%A9rez-marcos-e%C3%B1e-product-does-it-explain-his-statistical-resul/83237#83237) recognized the multiplication of big Witt vectors.

The statistical question needs its own evidence. [Jonathan Bober](https://mathoverflow.net/a/83117) compared numerical data with a prediction from earlier work. [Terry Tao](https://mathoverflow.net/a/91378) pointed to Brad Rodgers’s partial result, which assumes the Riemann hypothesis and restricts the test functions.

**Try the algebra.** [Pérez-Marco’s Theorem 7.1](https://arxiv.org/pdf/1911.09140#page=14) gives a precise tensor identity for determinant polynomials. Our [finite example](system/GEOMETRY.md#tensor-products-on-a-fiber) uses that identity. It makes no prediction about zeta zeros.

## Why would anyone care where a leg is?

In [a 2020 discussion of Langlands](https://mathoverflow.net/questions/355526/how-can-i-see-the-relation-between-shtukas-and-the-langlands-conjecture), Will Sawin explains the motivation. One wants to relate two operations on bundles over a curve. Frobenius twists a bundle. A Hecke modification changes it at a chosen point. A shtuka ties the two operations together.

[David Ben-Zvi](https://mathoverflow.net/a/356400) explains why the points themselves matter, even considering what happens when they collide. This gives the [missing leg puzzle](system/README.md#one-clue) its stakes. Two local measurements can agree while the modifications occur at different points.

## Does the new arithmetic terminology mean the same thing?

[Peter Scholze’s answer](https://mathoverflow.net/a/519575) is worth reading in date order. The question asks what a shtuka over the integers might imply for number theory.

- **December 10, 2026.** Scholze stresses the space on which the objects would live and the role of differentials.
- **December 14.** He reports being told that the announced definition was absent from the initial Lean release.
- **December 29.** He points tentatively to [a later repository](https://github.com/constantterm/gln) and links [his preliminary lectures](https://people.mpim-bonn.mpg.de/scholze/Jugendtraum.pdf). He leaves the relationship between the two open.

[ULAM’s account](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=1) explicitly describes the identification of its reconstructed structure with the announced notion as an inference. Our [two matrices](system/GEOMETRY.md#the-numerical-descent-test) test one precise condition from that account. Their determinant polynomials agree, yet only one image passes the Frobenius test in the given coordinates.

## How far can a determinant take us?

[Will Sawin’s arithmetic tensor example](https://mathoverflow.net/a/519939) gives a useful comparison. A nonzero integer determinant must be at least as large in absolute value as any prime power dividing it. Sawin gets a rank bound by combining this constraint with an upper bound on the determinant’s size.

That argument relies on a special feature of matrices. General tensor rank has no such single determinant test. The [arithmetic existence argument](system/GEOMETRY.md#the-numerical-descent-test) needs its own justification.

## Where does the extra factor of two come from?

[Darij Grinberg’s question and James Borger’s answer](https://mathoverflow.net/questions/126998/criteria-for-ghost-witt-vectors-looking-for-history-and-references/127609#127609) connect several ways to recognize integer sequences coming from Witt vectors. At index two, the Möbius divisibility criterion says the second term minus the first must be even.

In [A183068](PROOF.md) the difference is 3,220. Dividing by two leaves 1,610, which is **still even**. That second factor is the interesting one. [Work through a near miss](system/README.md#try-the-first-two-terms) to see why the ordinary criterion falls short.

---

[Return to the experiment](system/README.md) · [Check the citations and proof status](CITATIONS.md)
