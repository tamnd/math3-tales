"""The numbers of P1 1.5: a trunk that goes up on some evening, no six for ever, and rooms from n on."""
from fractions import Fraction as F
from itertools import product
from random import Random

EVENINGS = [1, 2, 3, 4, 10, 20]
THROWS = [1, 4, 10, 25, 50]


def up(n):
    """The chance that the trunk is upstairs after n evenings."""
    return 1 - F(1, 2 ** n)


def no_six(n):
    return F(5, 6) ** n


def odd(n):
    """The chance of a head within n evenings, the first of them on an odd evening."""
    return sum(F(1, 2 ** k) for k in range(1, n + 1) if k % 2)


if __name__ == '__main__':
    # all rows of up to 12 evenings
    for n in range(1, 13):
        rows = list(product('HT', repeat=n))
        assert up(n) == F(sum('H' in r for r in rows), len(rows))
        assert odd(n) == F(sum('H' in r and r.index('H') % 2 == 0 for r in rows), len(rows))
    assert [up(n) for n in EVENINGS[:5]] == [F(1, 2), F(3, 4), F(7, 8), F(15, 16), F(1023, 1024)]
    assert 2 ** 20 == 1048576
    assert [up(n) - up(n - 1) for n in (1, 2, 3, 4)] == [F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
    assert [odd(n) for n in range(1, 7)] == [F(1, 2), F(1, 2), F(5, 8), F(5, 8), F(21, 32), F(21, 32)]
    assert all(odd(n) < F(2, 3) for n in range(1, 60)) and F(2, 3) - odd(41) < F(1, 10 ** 12)
    # sixes
    assert [round(float(no_six(n)), 5) for n in THROWS] == [.83333, .48225, .16151, .01048, .00011]
    assert no_six(4) + F(671, 1296) == 1
    r = Random(5)
    trials = 20000
    late = sum(all(r.randrange(6) for _ in range(10)) for _ in range(trials)) / trials
    assert abs(late - float(no_six(10))) < 4 * (.1615 * .8385 / trials) ** .5
    # question 1: 1/2 - 1/2^(n+1) runs to 1/2, so from above 1/2 + 1/(2n) runs to 1/2
    assert [F(1, 2) + F(1, 2 * n) for n in (1, 2, 3, 10)] == [1, F(3, 4), F(2, 3), F(11, 20)]
    # question 2: heads and tails in turn
    assert [F(sum(all(x == 'HT'[i % 2] for i, x in enumerate(row)) for row in product('HT', repeat=n)), 2 ** n) for n in (1, 2, 3)] == [F(1, 2), F(1, 4), F(1, 8)]
    # a coin with one head in a thousand throws
    assert round(.999 ** 1000, 3) == .368 and round(.999 ** 10000, 6) == .000045
    print('ok')
