"""The numbers of N1 5.5: a boat for hire, a drop of ink and a barrel that only fills."""
from fractions import Fraction as F
from math import ceil


def boat(t):
    """The price in coins for t hours, t > 0. Each hour that has begun costs 2 coins."""
    return 2 * ceil(t)


def friday(t):
    return 230 if t < 0 else 238


def barrel(t):
    """The level in the rain barrel in centimetres, t hours after noon, from -4 to 4. Two buckets are poured in, at noon and at 2."""
    if t < 0:
        return 40 + 5 * t
    return 52 + 3 * t if t < 2 else 66 + 2 * (t - 2)


def halves(n):
    """The times and the leaps of the first n buckets. Each bucket fills half of what is still empty."""
    return [(2 - F(1, 2 ** k), F(100, 2 ** (k + 1))) for k in range(n)]


def near(a, d, n=400):
    return [a + s * d * F(k, n) for k in range(1, n) for s in (-1, 1)]


if __name__ == '__main__':
    assert boat(F(59, 60)) == 2 and boat(1) == 2 and boat(F(61, 60)) == 4 and boat(F(5, 2)) == 6
    assert all(boat(t) == (2 if t < 1 else 4) for t in near(1, F(1)))
    # A drop at 234 is wrong by 4 on both sides, and no other drop does better.
    assert abs(friday(-1) - 234) == abs(friday(1) - 234) == 4
    assert min(max(abs(v - 230), abs(v - 238)) for v in (F(k, 10) for k in range(2200, 2500))) == 4
    # A mended hole.
    assert all((t * t - 1) / (t - 1) == t + 1 for t in near(1, F(1)))
    # The barrel only rises. Before noon the least upper bound of the levels is 40.
    times = [F(k, 100) for k in range(-400, 401)]
    assert all(barrel(s) <= barrel(t) for s, t in zip(times, times[1:], strict=False))
    assert [barrel(-4), barrel(0), barrel(F(2)), barrel(4)] == [20, 52, 66, 70] and 52 + 3 * 2 == 58
    assert all(39 < barrel(t) < 40 for t in near(0, F(1, 5)) if t < 0) and barrel(F(-1, 5)) == 39
    # Leaps of more than 1/n centimetre in a barrel of 100 centimetres: fewer than 100 n.
    for n in range(1, 50):
        assert (100 * n) * F(1, n) == 100
    assert F(3, 10) > F(1, 4) and F(3, 10) < F(1, 3)
    # The buckets that fill half of the rest.
    b = halves(30)
    assert [float(x) for x in (b[0][1], b[1][1], b[2][1], b[3][1])] == [50, 25, 12.5, 6.25]
    assert [b[0][0], b[1][0], b[2][0], b[3][0]] == [1, F(3, 2), F(7, 4), F(15, 8)] and sum(x for _, x in b) < 100 and b[-1][0] < 2
    assert [k for k, (_, x) in enumerate(b, 1) if x > 1][-1] == 6
    print('N1 5.5: all numbers are right')
