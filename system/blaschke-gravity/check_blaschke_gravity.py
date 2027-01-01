"""Check PROOF.md with the Python 3.10+ standard library.

Fractions certify the constant and the matching laws. Floating point and
Decimal test numerical predictions only. No Newtonian orbits are simulated.
"""
import argparse
import hashlib
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import cos, fsum, inf, isinf, isqrt, pi, prod, sin, sqrt
from pathlib import Path
from random import Random

PAPER_SHA256 = "c8f4b8840877b03d98f628ea220a3a6353d11482e8d1a5e23f2f482af0d408e8"


def check_constant():
    # The finite product increases with sqrt(2). Each omitted factor is in
    # [0,1], so subtract a bound on the sum of their deficits for the lower end.
    terms, scale = 100, 10**45
    a = isqrt(2 * scale**2)
    assert a*a < 2 * scale**2 < (a+1)**2

    def partial(b):
        return prod(Q(2**k*b - scale, 2**k*b + scale)**2 for k in range(terms))

    lo = partial(a) - Q(8, 2**terms)
    hi = partial(a+1)
    left, right = "0.0016184805824270469607997", "0.0016184805824270469607998"
    assert Q(left) < lo < hi < Q(right)
    print(f"Exact enclosure with {terms} factors: {left} < c < {right}")


def exact_kernel(n, x):
    """Use squared radius x. None denotes infinity."""
    if x is None:
        return Q(1)
    return sum(Q(2**j * (1+x), 4**j + x) for j in range(1, n+1)) / (2**(n+1)-2)


def split_laws(nodes):
    """Lagrange weights from section 6, split by sign into two probabilities."""
    n = len(nodes) - 1
    assert n >= 1 and len(set(nodes)) == n+1 and min(nodes) >= 0
    signed = {None: Q(1)}
    for x in nodes:
        numerator = prod(x + 4**j for j in range(1, n+1))
        denominator = prod(x-y for y in nodes if y != x)
        signed[x] = -Q(numerator, denominator)
    assert sum(signed.values()) == 0
    mass = sum(w for w in signed.values() if w > 0)
    laws = [{x: sign*w/mass for x, w in signed.items() if sign*w > 0}
            for sign in (-1, 1)]
    assert all(sum(law.values()) == 1 for law in laws)
    return laws


def mean(law, n):
    return sum(w * exact_kernel(n, x) for x, w in law.items())


def check_matching():
    a, b = split_laws([1, 4])
    assert a == {4: 1} and b == {1: Q(5, 8), None: Q(3, 8)}
    assert mean(a, 1) == mean(b, 1) == Q(5, 8)
    assert mean(a, 2) == Q(3, 8) and mean(b, 2) == Q(69, 136)
    for n in range(1, 13):
        a, b = split_laws([j*j for j in range(1, n+1)] + [2**200])
        assert None not in a and b[None] > 1 - Q(1, 10**6)
        assert all(mean(a, j) == mean(b, j) for j in range(1, n+1))
        # The weight at infinity is the reciprocal of the normalizing mass.
        scale = 4**(n+1)
        gap = (b[None] * Q(2**(n+1)*(scale-1), 2**(n+2)-2)
               * prod(scale-4**j for j in range(1, n+1))
               / prod(scale+x for x in list(a)+list(b) if x is not None))
        assert mean(b, n+1) - mean(a, n+1) == gap > 0
    print("Exact witnesses: 5/8 example and prefixes 1..12, atom-mass gaps > 0.999999 for large nodes")


def kernel(rho, n):
    if isinf(rho):
        return 1.
    return fsum(2**j*(1+rho*rho)/(4**j+rho*rho) for j in range(1, n+1))/(2**(n+1)-2)


def check_derivatives():
    rng = Random(2027)
    err, count = 0., 0
    for rho in [0., 1., 2., inf]+[2**rng.uniform(-9, 15) for _ in range(300)]:
        z = 1+0j if isinf(rho) else (rho-1j)/(rho+1j)
        value, derivative, old = 1+0j, 0j, 1.
        for j in range(1, 15):
            a = (2**j-1)/(2**j+1)
            b = (a-z)/(1-a*z)
            db = (a*a-1)/(1-a*z)**2
            last = value
            value, derivative = value*b, derivative*b+value*db
            assert abs(abs(value)-1) < 1e-9
            target = 0. if isinf(rho) else 4**j/(4**j+rho*rho)
            assert abs(abs(value+last)**2/4 - target) < 1e-9
            direct = (z*derivative/value)/(2**(j+1)-2)
            simple = kernel(rho, j)
            err = max(err, abs(direct-simple))
            assert 0 <= simple <= old+1e-14
            old = simple
            count += 1
    assert count == 4256 and err < 1e-9
    print(f"{count:,} product derivative checks. Maximum absolute error {err:.3g}")


def triangle(masses, u, n):
    m1, m2, m3 = masses
    assert abs(sum(masses)-1) < 1e-12
    a = m1*m2+m2*m3*u*u+m1*m3*(1+u*u)
    d = 2*m1*m3*u

    def one(theta):
        z = 1+u*complex(cos(theta), sin(theta))
        center = m2+m3*z
        x = m1*abs(center)**2+m2*abs(1-center)**2+m3*abs(z-center)**2
        assert abs(x-a-d*cos(theta)) < 1e-12
        return kernel(sqrt(x), n)

    size = 2048
    avg = fsum(one(2*pi*k/size) for k in range(size))/size
    formula = fsum(2**j*(1-(4**j-1)/sqrt((4**j+a)**2-d*d))
                   for j in range(1, n+1))/(2**(n+1)-2)
    assert abs(avg-formula) < 1e-12
    return avg


def check_controls():
    for masses, u in [((1/3, 1/3, 1/3), 1.), ((.2, .6, .2), 1.), ((.1, .3, .6), 1.75)]:
        vals = [triangle(masses, u, n) for n in (1, 4, 8, 12)]
        print("Triangle", masses, "scale", u, "means", *[round(x, 9) for x in vals])
    for n in (1, 4, 8, 12, 20, 40):
        expected = .25+.75*kernel(3., n)
        assert 0 < expected-.25 <= .75*10/(2**(n+1)-2)


def check_radial():
    # Direct complex multiplication in disk coordinates, independent of
    # the paired real product used to predict the limiting segment.
    with localcontext() as ctx:
        ctx.prec = 110
        two = D(2)
        zeros = [(two**j-1)/(two**j+1) for j in range(1, 191)]
        step = two.sqrt().sqrt().sqrt().sqrt()
        phases = [step**k for k in range(16)] + [two]
        phases[8] = two.sqrt()

        def direct(radius, rho):
            if rho is None:
                assert radius < 1
                x, y = radius, D(0)
            else:
                s = rho*rho
                x, y = radius*(s-1)/(s+1), -2*radius*rho/(s+1)
            re, im = D(1), D(0)
            for a in zeros:
                den = (1-a*x)**2 + (a*y)**2
                p = ((a-x)*(1-a*x)+a*y*y)/den
                q = (a*a-1)*y/den
                re, im = p*re-q*im, q*re+p*im
            return re, im

        def radial_mean(radius, law):
            re, im = D(0), D(0)
            for rho, weight in law.items():
                p, q = direct(radius, rho)
                re += weight*p
                im += weight*q
            return re, im

        def radius(n, t):
            w = two**n*t
            return (w-1)/(w+1)

        def f(w):
            return (w-1)/(w+1)

        # t = 2^u. Compute G(u) from the two tails in section 2.
        profile = [prod(f(two**k*t)*f(two**(k+1)/t) for k in range(150))
                   for t in phases]
        c = profile[8]
        assert c == max(profile) and profile[0] == profile[-1] == 0
        assert D("0.0016184805824270469607997") < c < D("0.0016184805824270469607998")
        finite = {D(0): D(1)/8, D(1)/8: D(1)/4, D(2): D(1)/4, D(7): D(1)/8}
        e = D(1)/4
        law = {**finite, None: e}
        assert sum(law.values()) == 1
        moment = sum(w*(1+rho*rho) for rho, w in finite.items())
        h, k = radial_mean(D(1), finite)
        count = 0
        for n in (7, 8, 19, 20, 39, 40, 79, 80):
            for t, g in zip(phases, profile):
                r = radius(n, t)
                re, im = radial_mean(r, law)
                error = ((re-h-e*(-1)**n*g)**2 + (im-k)**2).sqrt()
                bound = (1-r)*moment/r.sqrt()+e*two**(2-n)
                assert error <= bound + D("1e-27"), (n, t, error, bound)
                count += 1
        print(f"{count} direct complex radial comparisons at {ctx.prec} digits of working precision")

        def estimate(n, distribution):
            assert n % 2 == 0
            a, b = [radial_mean(radius(j, phases[8]), distribution)[0] for j in (n, n+1)]
            return (a-b)/(2*c)

        measured = estimate(40, law)
        assert abs(measured-e) < D("1e-9")
        print(f"Synthetic atom 1/4, midpoint indices 40 and 41: {measured:.12f}")
        far = {two**100: D(1)}
        values = [estimate(n, far) for n in (40, 98, 122)]
        assert abs(values[0]-1) < D("1e-9") and values[1] > 3 and abs(values[2]) < D("1e-9")
        print("Finite radius 2^100, pairs starting at 40, 98, 122:", *[f"{v:.12f}" for v in values])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", type=Path, help="also check a local copy of the cited PDF")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run without -O")
    if args.paper:
        try:
            digest = hashlib.sha256(args.paper.read_bytes()).hexdigest()
        except OSError as exc:
            parser.error(str(exc))
        if digest != PAPER_SHA256:
            parser.error(f"PDF SHA-256 differs from the audited version: {digest}")
        print("PDF SHA-256 matches the pinned preprint.")
    check_constant()
    check_matching()
    check_derivatives()
    check_controls()
    check_radial()
    print("All Blaschke checks passed.")


if __name__ == "__main__":
    main()
