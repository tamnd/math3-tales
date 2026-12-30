"""T1 4.4: the choir in the cave. Voice a is an arrow of length 1 turned by a of p equal parts of a round."""
from cmath import exp, pi
from math import cos, gcd, radians, sqrt


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def sign(a, n):
    """1 for a square on the dial with n marks, -1 for another number without a common factor with n, 0 for the rest."""
    return 0 if gcd(a, n) > 1 else 1 if a % n in {x * x % n for x in range(1, n)} else -1


def arrow(a, n):
    return exp(2j * pi * a / n)


def chord(n, b=1):
    return sum(sign(a, n) * arrow(a * b, n) for a in range(n))


def pairs(p):
    """The sum of the signs of all pairs (a, b), sorted by a + b on the dial."""
    out = [0] * p
    for a in range(1, p):
        for b in range(1, p):
            out[(a + b) % p] += sign(a, p) * sign(b, p)
    return out


TABLE = [(p, abs(chord(p)), sign(-1, p)) for p in (3, 5, 7, 11, 13, 17)]

if __name__ == '__main__':
    def near(x, y):
        return abs(x - y) < 1e-9
    assert near(sum(arrow(a, 5) for a in range(5)), 0) and near(abs(sum(arrow(a, 5) for a in range(4))), 1)
    one, two = 2 * cos(radians(72)), -2 * cos(radians(144))
    assert (round(one, 3), round(two, 3), round(one + two, 3)) == (.618, 1.618, 2.236) and near((one + two) ** 2, 5) and near(chord(5), sqrt(5))
    assert [round(v, 3) for _, v, _ in TABLE] == [1.732, 2.236, 2.646, 3.317, 3.606, 4.123] and [e for *_, e in TABLE] == [-1, 1, -1, -1, 1, 1]
    assert pairs(5) == [4, -1, -1, -1, -1] and pairs(7) == [-6] + [1] * 6
    one7 = [(a, (1 - a) % 7) for a in range(2, 7)]
    assert one7 == [(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)] and [sign(a, 7) * sign(b, 7) for a, b in one7] == [-1, 1, 1, 1, -1]
    assert (3 * 2 % 7, 3 * 6 % 7) == (6, 4) and (6 + 4) % 7 == 3
    for p in primes(80)[1:]:
        e = sign(-1, p)
        g = chord(p)
        assert e == (1 if p % 4 == 1 else -1) and pairs(p) == [e * (p - 1)] + [-e] * (p - 1)
        assert near(g * g, e * p) and near(g, sqrt(p) if e == 1 else 1j * sqrt(p))
        assert all(abs(chord(p, b) - sign(b, p) * g) < 1e-8 for b in range(1, p))
    assert near(chord(5, 2), -sqrt(5)) and near(chord(5, 4), sqrt(5)) and [2 * a % 5 for a in (1, 2, 3, 4)] == [2, 4, 1, 3]
    assert [a for a in range(9) if sign(a, 9) == 1] == [1, 4, 7] and [a for a in range(9) if sign(a, 9) == -1] == [2, 5, 8] and near(chord(9), 0)
    # 15 has a chord with these signs, but its square is no longer plus or minus 15
    assert abs(abs(chord(15)) ** 2 - 15) > 1
    # the questions at the end
    assert [a for a in range(7) if sign(a, 7) == 1] == [1, 2, 4] and near(chord(7, 3), -1j * sqrt(7)) and near(chord(3), 1j * sqrt(3))
    print('ok')
