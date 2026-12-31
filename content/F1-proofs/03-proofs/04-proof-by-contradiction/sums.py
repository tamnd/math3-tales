"""The numbers of F1 3.4: the near misses for the root of 2, cancelling, the parity steps, and the plank that is missing for the root of 4."""
from fractions import Fraction
from math import gcd, isqrt, sqrt

TRIES = [(7, 5), (17, 12), (41, 29), (99, 70)]


def row(p, q):
    """The square of the upper number, twice the square of the lower one, and the difference."""
    return p*p, 2*q*q, p*p-2*q*q


def cancel(p, q):
    """All stages of cancelling by the smallest common factor."""
    out = [(p, q)]
    while (g := gcd(p, q)) > 1:
        d = next(k for k in range(2, g+1) if g % k == 0)
        p, q = p//d, q//d
        out.append((p, q))
    return out


if __name__ == '__main__':
    assert [row(*t) for t in TRIES] == [(49, 50, -1), (289, 288, 1), (1681, 1682, -1), (9801, 9800, 1)]
    assert [round(p/q, 4) for p, q in TRIES] == [1.4, 1.4167, 1.4138, 1.4143] and round(sqrt(2), 4) == 1.4142
    assert cancel(42, 30) == [(42, 30), (21, 15), (7, 5)]
    # a test, not a proof: no fraction with a denominator up to 20 000 has the square 2
    assert all(isqrt(2*q*q)**2 != 2*q*q for q in range(1, 20001))
    assert Fraction(2, 1)**2 == 4 and [(p, q) for q in range(1, 50) for p in range(1, 120) if p*p == 4*q*q and gcd(p, q) == 1] == [(2, 1)]
    assert all(2*k != 2*j+1 for k in range(-50, 51) for j in range(-50, 51))  # a test, not a proof
    assert 4*(1/2) == 2  # the square on the diagonal is made of four halves of the frame
    print('ok')
