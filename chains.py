"""Check finite examples and rational majorants in the separated-products proof.

Python 3.10+, standard library. The existence of a point outside all strips
is proved in the paper. This program works with the integer lists before
they are stretched and perturbed, not with a finite proxy for all products.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def primes_through(y):
    flags = bytearray(b"\x01") * (y + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(y) + 1):
        if flags[p]:
            flags[p*p::p] = bytes(1 + (y - p*p)//p)
    return [p for p in range(2, y + 1) if flags[p]]


def make_chain(p):
    return [p[0]] + [x*y*y for x, y in zip(p, p[1:])] + [p[-1]]


def primitive_relation(length):
    # Dotting this vector with the log letters gives zero.
    return [-1] + [(-2)**i for i in range(length)]


def check_small():
    primes = primes_through(23)
    for length in range(2, 9):
        b = make_chain(primes[:length])
        z = primitive_relation(length)
        a = prod(q**e for q, e in zip(b, z) if e > 0)
        c = prod(q**(-e) for q, e in zip(b, z) if e < 0)
        assert a == c and abs(z[-1]) == 2**(length-1)
    # For length 3 the first possible last coordinate is 4.
    b = make_chain([2, 3, 5])
    counts = []
    for cap in (3, 4):
        values = [prod(t**e for t, e in zip(b, u))
                  for u in product(range(cap+1), repeat=len(b))]
        counts.append(len(values) - len(set(values)))
    assert counts[0] == 0 < counts[1]
    print("Toy chain", b, "duplicate counts with exponent caps 3 and 4:", counts)


def check_parameters(m):
    # H = m^5, R = H - m^3. No floating-point logarithms are needed.
    assert m >= 64
    h, r = m**5, m**5 - m**3
    delta = F(2, m*m)
    assert (1+delta)*r-h == m**3-2*m
    # log m <= ceil(log_2 m), exp(-H) <= 1/H.
    assert delta*(m-1).bit_length() + F(1, h) < F(1, m+1)
    # 2H exp(-m^3)/log(2) <= 96 H / m^12 by the fourth Taylor term.
    assert F(96*h, m**12) <= F(1, m**3)
    assert (1+F(1, m*m))*(1-F(1, m**3)) > 1
    # Log of first union bound and log of its successive ratio.
    assert 3*(r+1) <= m**6
    assert 2 + 24*m*m - m**3 + 2*m < -2
    assert F(4*m, r+1)-1 < -F(3, 4)  # log 2 < 3/4
    assert 1 + F(3, 4) + F(3, 4)**2/2 > 2


def illustrate(m, y):
    check_parameters(m)
    assert 2 <= y and y**3 <= m
    # The identity ceil(log2 n) = bit_length(n - 1) is exact.
    length = 1 + (m**6 - 1).bit_length()
    all_p = primes_through(y)
    groups = len(all_p)//length
    z = primitive_relation(length)
    assert z[0]+z[1] == 0
    assert all(2*x+y0 == 0 for x, y0 in zip(z[1:], z[2:]))
    assert abs(z[-1]) >= m**6
    assert abs(z[-1])//2 > m**5
    letters = []
    for i in range(groups):
        p = all_p[i*length:(i+1)*length]
        b = make_chain(p)
        assert len(b) == length+1 and max(b) <= y**3
        letters.extend(b)
    assert len(set(letters)) == len(letters) == groups*(length+1)
    assert groups >= 2
    print(f"M={m}, Y={y}, pi(Y)={len(all_p)}, L={length}, g={groups}")
    print(f"  A(x)-pi(x) >= {groups-1} throughout [{y**3+1}, {m+1}]")


if __name__ == "__main__":
    check_small()
    for size in range(64, 1001):
        check_parameters(size)
    print("Rational inequalities checked for each integer M from 64 to 1000.")
    illustrate(10**12, 5000)
    illustrate(10**15, 10000)
    illustrate(10**18, 1000000)
    illustrate(2**256, 50000)
