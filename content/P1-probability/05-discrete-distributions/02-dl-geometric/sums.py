"""The numbers of P1 5.2: 243 people with a cup each, and the long bench of the lot house."""
from fractions import Fraction
from math import comb, sqrt

PEOPLE, CUP, TOWN = 243, Fraction(1, 3), Fraction(1, 500)


def geometric(p, n):
    return (1 - p) ** (n - 1) * p


def tail(p, n):
    return (1 - p) ** n


def crown(r, p, n):
    """The chance that success number r comes in trial n."""
    return comb(n - 1, r - 1) * p ** r * (1 - p) ** (n - r)


BENCH = [(n, PEOPLE * tail(CUP, n - 1), PEOPLE * geometric(CUP, n), PEOPLE * tail(CUP, n)) for n in range(1, 6)]
MARKS = [30, 347, 500, 900, 1500]
LEFT = {n: round(1000 * float(tail(TOWN, n))) for n in MARKS}

if __name__ == '__main__':
    import random
    assert BENCH == [(1, 243, 81, 162), (2, 162, 54, 108), (3, 108, 36, 72), (4, 72, 24, 48), (5, 48, 16, 32)]
    assert geometric(CUP, 3) == Fraction(2, 3) ** 2 * CUP == Fraction(4, 27) == Fraction(36, 243)
    # after two mornings the shares of the people who are left are those of the start
    assert [Fraction(BENCH[n + 2][2], 108) for n in range(3)] == [geometric(CUP, n) for n in (1, 2, 3)] == [Fraction(1, 3), Fraction(2, 9), Fraction(4, 27)]
    # the mean: people on the bench, morning after morning
    total = sum(PEOPLE * float(tail(CUP, n)) for n in range(200))
    assert abs(total - 729) < 1e-9 and 729 == 3 * PEOPLE
    assert abs(sum(n * float(geometric(CUP, n)) for n in range(1, 300)) - 3) < 1e-9
    assert abs(sum(n * n * float(geometric(CUP, n)) for n in range(1, 300)) - 9 - 6) < 1e-9 and round(sqrt(6), 2) == 2.45
    assert 81 + 54 == 135 > 243 / 2
    # Oliver's urn
    assert LEFT == {30: 942, 347: 499, 500: 368, 900: 165, 1500: 50}
    assert tail(TOWN, 346) > Fraction(1, 2) > tail(TOWN, 347) and round(1000 * (1 - float(tail(TOWN, 500)))) == 632
    assert round(sqrt(1 - .002) / .002, 1) == 499.5 and round(float(tail(TOWN, 1000)), 3) == .135
    assert tail(TOWN, 1400) / tail(TOWN, 900) == tail(TOWN, 500)
    # the second crown in the cup
    assert crown(2, CUP, 4) == Fraction(12, 81) == Fraction(4, 27) and abs(sum(n * float(crown(2, CUP, n)) for n in range(2, 300)) - 6) < 1e-9
    assert [crown(2, CUP, n) for n in (2, 3, 4)] == [Fraction(1, 9), Fraction(4, 27), Fraction(4, 27)]
    # lots that stay outside: one third, one half, certain
    assert [Fraction(1, 3 - n) for n in range(3)] == [Fraction(1, 3), Fraction(1, 2), 1]
    # a second way: a simulation with a fixed start
    rng, waits = random.Random(502), []
    for _ in range(40000):
        n = 1
        while rng.randrange(3):
            n += 1
        waits.append(n)
    assert abs(sum(waits) / len(waits) - 3) < 4 * 2.45 / 200
    long = [w - 2 for w in waits if w > 2]
    assert abs(sum(long) / len(long) - 3) < 4 * 2.45 / sqrt(len(long))
    # Fermat's throws, and the answers
    assert [geometric(Fraction(1, 6), n) for n in (1, 2, 3, 4)] == [Fraction(1, 6), Fraction(5, 36), Fraction(25, 216), Fraction(125, 1296)]
    assert round(float(tail(Fraction(1, 6), 6)), 2) == .33
    assert round(.98 ** 35, 3) == .493 and round(.98 ** 34, 3) == .503
    print('ok')
