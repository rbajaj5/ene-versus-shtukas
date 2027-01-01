"""Small exact controls for the box questions. All arithmetic uses integers or fractions."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, gcd, prod


def v(n):
    if isinstance(n, Fraction):
        return v(n.numerator) - v(n.denominator)
    if not n:
        return float("inf")
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def unit(x):
    return Fraction(x, 3**v(x))


@lru_cache(None)
def count(a, b, c):
    """MacMahon, telescoped in one direction. No valuation formula used."""
    top = prod(comb(b+c+i, b) for i in range(a))
    bottom = prod(comb(b+i, b) for i in range(a))
    result, rem = divmod(top, bottom)
    assert rem == 0
    return result


def levels(box, end):
    return [count(*(a*3**j for a in box)) for j in range(end+1)]


def readings(p, j):
    den = p[j-1]**3
    delta = p[j]-den
    return Fraction(delta, den), delta


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    steps = jumps = cancellations = 0
    for a, b, c in combinations_with_replacement(range(1, 7), 3):
        p = levels((a, b, c), 3)
        D = a*b*c*(a+b+c)
        d, h = v(D), v(p[0])
        assert d or h
        for r in range(1, 4):
            q, delta = readings(p, r)
            assert v(q) == 4*r+d
            assert v(delta) == v(q) + 3**r*h
            assert v(4*q + 3**(4*r)*D) >= 4*r+d+1
            if v(unit(p[0])-1) >= 1:
                assert v(unit(delta) - unit(q)) >= r+1
            steps += 1
            if r < 3:
                q2, delta2 = readings(p, r+1)
                assert v(q2-81*q) >= v(q)+5
                if h:
                    assert v(delta2-81*delta) == v(delta)+4
                cancellations += 1
            for t in range(2, 5-r):
                base = p[r-1]**(3**t)
                diff = p[r+t-1]-base
                assert v(Fraction(diff, base)) == 4*r+t-1+d
                assert v(diff) == 4*r+t-1+d+3**(r+t-1)*h >= 4*r+t
                jumps += 1
        assert v(readings(p, 3)[1])-v(readings(p, 1)[1]) == 8+24*h
    print(f"{steps} adjacent levels, {jumps} longer jumps, {cancellations} cancellation tests")
    def first(k):
        return tuple(v(x) for x in readings(levels((1, 1, k), 1), 1))

    assert first(2) == (4, 7) and first(27) == (7, 7)
    assert first(5) == (4, 7) and first(8) == (4, 10)
    for a in (1, 10, 19):
        for b in (1, 10, 19):
            for c in (8, 17, 26):
                assert v(count(a, b, c)) >= 2
    q, delta = readings(levels((1, 1, 3), 1), 1)
    assert v(unit(delta)-unit(q)) == 2
    for d in range(1, 6):
        b = 3**d
        for h in range(9):
            c = b*(2*3**h-1)+1
            assert c > b and gcd(b, c) == 1
            assert v(b*c*(1+b+c)) == d and v(comb(b+c, b)) == h
    # Post-run checks of disputed numerical examples in the responses.
    p = levels((1, 1, 2), 3)
    assert p[1] == 41580 and unit(p[1]) == 1540  # R02
    q, delta = readings(p, 2)
    assert v(unit(delta)-unit(q)) == 5
    q1, q2 = (readings(levels((1, 1, 1), 2), i)[0] for i in (1, 2))
    assert (v(q1), v(q2)) == (5, 9) and v(q2-81*q1) >= 10  # R08
    p5 = levels((1, 1, 5), 2)
    assert p5[1] == 22535064 and v(readings(p5, 2)[1]) == 17  # R34
    p25 = levels((1, 1, 25), 3)
    assert [[v(readings(x, j)[1]) for j in (1, 3)] for x in (p25, p)] == [
        [7, 15], [7, 39]]  # R35
    print("Four response examples cross-checked.")
    print("Exact witnesses, 27 residue lifts, and 45 side constructions passed.")


if __name__ == "__main__":
    main()
