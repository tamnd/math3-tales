"""Numbers of F1 12.6: q = 2q, one prime and many, an empty condition, three signs, a wrong definition, and one word changed."""
from fractions import Fraction


def minus(a, b):
    return max(a - b, 0)


def words_only(p):
    """The definition with a word missing: each divisor of p is 1 or p."""
    return all(d in (1, p) for d in range(100) if (p == 0 if d == 0 else p % d == 0))


def prime(p):
    return p > 1 and all(p % d for d in range(2, p))


SMALL = [(p, words_only(p), prime(p)) for p in range(6)]
PRIMES = [p for p in range(30) if prime(p)]
FRACTIONS = {Fraction(a, b) for a in range(-60, 61) for b in range(1, 30)}


if __name__ == '__main__':
    assert [q for q in FRACTIONS if q == 2 * q] == [0]
    assert prime(2) and all(any(prime(p) for p in range(n + 1, 2 * n + 3)) for n in range(300))
    assert not [n for n in range(1000) if n < 3 and 5 < n]
    assert minus(2, 5) == 0 and 7 // 2 == 3 and minus(2, 5) + 5 == 5 != 2
    assert all(minus(a, b) + b == a for a in range(60) for b in range(a + 1))
    assert SMALL == [(0, False, False), (1, True, False), (2, True, True), (3, True, True), (4, False, False), (5, True, True)]
    assert [n for n in range(100) if n * n == n + n] == [0, 2] and (1 * 1, 1 + 1) == (1, 2)
    assert not [q for q in FRACTIONS if q * q == 2] and [q for q in range(50) if q * q == 4] == [2]
    assert all((-q) * (-q) == q * q for q in FRACTIONS) and not [n for n in range(50) if n * n == 2]
    print('F1 12.6: all numbers of the tale are right')
