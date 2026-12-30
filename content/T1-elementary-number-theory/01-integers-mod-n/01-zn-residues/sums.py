"""The numbers of T1 1.1: chairs, classes, products of classes, full tables and zero divisors."""
from math import gcd

GUESTS = (6, 13, 47, 83, 84, 100)


def chair(a, n=7):
    return a % n


def times_table(n):
    return [[a * b % n for b in range(1, n)] for a in range(1, n)]


def image(a, n):
    """Where the guests 0, 1, ..., n - 1 sit after a multiplication by a."""
    return [a * k % n for k in range(n)]


def digits(a):
    return sum(map(int, str(a)))


if __name__ == '__main__':
    assert [divmod(g, 7) for g in GUESTS] == [(0, 6), (1, 6), (6, 5), (11, 6), (12, 0), (14, 2)]
    assert 83 - 6 == 77 == 11 * 7
    assert {chair(k) for k in (-8, -1, 6, 13, 20, 83)} == {6}
    # the rectangle of 83 rows of 47: two parts are whole dishes of seven, and the corner is 30
    assert 83 * 47 == 3901 == 77 * 47 + 6 * 42 + 6 * 5 and 77 * 47 % 7 == 0 and 6 * 42 % 7 == 0
    assert 3901 == 557 * 7 + 2 and 30 == 4 * 7 + 2 and (-1) * (-2) == 2
    assert (83 + 47) % 7 == 130 % 7 == 11 % 7 == (-3) % 7 == 4
    for n in range(2, 30):  # sums and products of classes do not depend on the members
        for a in range(n):
            for b in range(n):
                for i, j in ((3, 5), (-2, 7)):
                    assert (a + i * n + b + j * n) % n == (a + b) % n and (a + i * n) * (b + j * n) % n == a * b % n
    assert 2**8 == 256 == 36 * 7 + 4 and 2**1 % 7 == 2 and 8 % 7 == 1
    # the bill and the nine chairs
    assert digits(83) == digits(47) == 11 and 11 % 9 == 2 and digits(3901) == 13 and 13 % 9 == 4 == 2 * 2 and 3910 % 9 == 4
    assert all(k % 9 == digits(k) % 9 for k in range(5000))
    assert image(3, 7) == [0, 3, 6, 2, 5, 1, 4] and image(2, 6) == [0, 2, 4, 0, 2, 4]
    assert sorted(k % 7 for k in range(-3, 4)) == list(range(7))
    for n in range(2, 40):
        for a in range(1, n):
            d = gcd(a, n)
            assert (len(set(image(a, n))) == n) == (d == 1)
            assert any(a * b % n == 0 for b in range(1, n)) == (d > 1)
            for b in range(n):
                for c in range(n):
                    assert (a * b % n == a * c % n) == ((b - c) % (n // d) == 0)
    for n in range(2, 60):  # the first return to chair 0 in strides of a: n = m * q, and q is the greatest common divisor
        for a in range(1, n):
            m = next(k for k in range(1, n + 1) if a * k % n == 0)
            assert m * gcd(a, n) == n and all((a * k % n == 0) == (k % m == 0) for k in range(3 * n))
    assert 83 == 8 * 10 + 3 and 10 % 9 == 1
    assert 3 * 4 % 12 == 3 * 8 % 12 == 0 and 8 * 3 == 24
    assert sum(row.count(0) for row in times_table(12)) == 17 and sum(row.count(0) for row in times_table(7)) == 0
    assert 1000 == 142 * 7 + 6
    print('ok')
