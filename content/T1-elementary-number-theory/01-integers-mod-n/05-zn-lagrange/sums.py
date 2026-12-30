"""The sums of T1 1.5: roots of polynomials, taking out factors, and Wilson's theorem."""
from math import factorial, isqrt


def value(f, x, n):
    """f is a list of coefficients, the highest power first."""
    out = 0
    for c in f:
        out = (out * x + c) % n
    return out


def roots(f, n):
    return [x for x in range(n) if value(f, x, n) == 0]


def takeout(f, a, n):
    """f(x) = (x - a) g(x) + r. Gives g and r."""
    out = [f[0] % n]
    for c in f[1:]:
        out.append((out[-1] * a + c) % n)
    return out[:-1], out[-1]


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


SQUARES = {n: [x * x % n for x in range(n)] for n in (7, 8)}
LINE = [(3 * x + 2) % 7 for x in range(5)]
SENT = [2, 5, 6, 4, 0]
PAIRS13 = [(a, b) for a in range(1, 13) for b in range(a, 13) if a * b % 13 == 1]
LEFT = {n: factorial(n - 1) % n for n in range(4, 14)}

if __name__ == '__main__':
    assert roots([1, 0, -1], 8) == [1, 3, 5, 7] and all(roots([1, 0, -1], p) == [1, p - 1] for p in (3, 5, 7, 11, 13))
    assert SQUARES[7] == [0, 1, 4, 2, 2, 4, 1] and roots([1, 0, -3], 7) == [] and roots([1, 0, -2], 7) == [3, 4]
    # x^3 = 1 at seven: 1, 2, 4
    assert roots([1, 0, 0, -1], 7) == [1, 2, 4]
    assert takeout([1, 0, 0, -1], 1, 7) == ([1, 1, 1], 0) and takeout([1, 1, 1], 2, 7) == ([1, 3], 0) and takeout([1, 3], 4, 7) == ([1], 0)
    # at most d roots, by trying all polynomials of degree at most 3 at 5 and at 3
    for p in (3, 5):
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for d in range(1, 4):
                        f = [0] * (3 - d) + [1, a, b, c][:d + 1]
                        assert len(roots(f, p)) <= d
    assert LINE == [2, 5, 1, 4, 0] and SENT[2] != LINE[2]
    fits = [(a, b) for a in range(7) for b in range(7) if sum((a * x + b) % 7 == SENT[x] for x in range(5)) >= 4]
    assert fits == [(3, 2)]
    # Wilson
    assert PAIRS13 == [(1, 1), (2, 7), (3, 9), (4, 10), (5, 8), (6, 11), (12, 12)]
    assert factorial(12) == 479001600 and (factorial(12) + 1) % 13 == 0
    assert LEFT == {4: 2, 5: 4, 6: 0, 7: 6, 8: 0, 9: 0, 10: 0, 11: 10, 12: 0, 13: 12}
    assert all((factorial(n - 1) % n == n - 1) == prime(n) for n in range(2, 300))
    assert prime(101) and all(101 % d for d in (2, 3, 5, 7)) and 11 * 11 > 101
    # the questions
    assert roots([1, 1, 0], 7) == [0, 6] and roots([1, 1, 0], 6) == [0, 2, 3, 5]
    assert roots([1, 0, -1, 0], 6) == [0, 1, 2, 3, 4, 5]
    assert factorial(18) % 19 == 18 and factorial(17) % 19 == 1
    # Wilson primes
    assert [p for p in range(2, 600) if prime(p) and (factorial(p - 1) + 1) % (p * p) == 0] == [5, 13, 563]
    print('ok')
