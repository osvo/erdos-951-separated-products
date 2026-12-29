"""Rational checks for the sieve and for the near-collision mechanism.

These finite examples choose an independent roughness parameter z and a
short range of h, to expose nontrivial bins on a small machine. They are
not claims of an effective threshold for the asymptotic proposition.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, prod, comb

from chains import primes_through


def constants():
    # e < 3, exp(24) < 3^24. Bound all the discarded terms geometrically.
    assert F(8**2, 102*103) < F(1, 100)
    assert 3**24*F(8**101, factorial(101))*F(100, 99) < F(1, 2)
    exponent = 101*2 + 2*2  # sums of 2^-j and j*2^-j both equal 2
    assert exponent == 206 and F(exponent, 500) < F(1, 2)
    # Bound the limiting factor 0.69*exp(1/4) by a Taylor majorant.
    exp_bound = 1 + F(1, 4) + F(1, 32)/(1-F(1, 12))
    assert F(69, 100)*exp_bound < F(91, 100)
    print("Truncation tail, modulus exponent, and limiting power factor: OK")


def test_product_inequality():
    # Use shorter alternating sums for a nontrivial finite test of (3).
    def trunc(r, order):
        return sum((-1)**i*comb(r, i) for i in range(order+1))
    cases = 0
    for hits in product(range(10), repeat=4):
        u = [trunc(r, 2*j) for j, r in enumerate(hits)]
        d = [trunc(r, 2*j+1) for j, r in enumerate(hits)]
        lower = prod(u)-sum((u[i]-d[i])*prod(u[:i]+u[i+1:]) for i in range(4))
        assert lower <= int(not any(hits)) <= prod(u)
        cases += 1
    print("Product Bonferroni inequality tested on", cases, "hit vectors")


def test_pair(a, b, z, t):
    assert gcd(a, b) == 1 and a > b >= 2
    r = 2 if (a*b)%2 else 1
    n0 = (r*pow(a, -1, b))%b or b
    m0 = (a*n0-r)//b
    assert a*n0-b*m0 == r and m0 > 0
    primes = primes_through(z)
    q = prod(primes)
    allowed = bytearray([1]) * (t+1)
    allowed[0] = 0
    for p in primes:
        bad = {h for h in range(p) if ((n0+b*h)*(m0+a*h))%p == 0}
        assert len(bad) <= 2 and len(bad) < p
        for start in bad:
            allowed[start::p] = bytes(1+(t-start)//p)
    examples = []
    total = 0
    for h in range(1, t+1):
        n, m = n0+b*h, m0+a*h
        assert bool(allowed[h]) == (gcd(n*m, q) == 1)
        if allowed[h]:
            assert abs(F(a, b)*n-m) == F(r, b) <= F(2, 3)
            total += 1
            if not examples:
                examples.append((n, m))
    assert total
    print(f"a={a}/{b}, z={z}, T={t}: {total} surviving pairs, first {examples[0]}")


if __name__ == "__main__":
    constants()
    test_product_inequality()
    test_pair(5, 2, 19, 10000)
    test_pair(7, 3, 31, 10000)
    test_pair(17, 8, 97, 20000)
    test_pair(274, 83, 101, 50000)
