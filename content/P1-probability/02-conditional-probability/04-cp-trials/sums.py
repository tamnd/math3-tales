"""The numbers of P1 2.4: rows of coins, the first head, and twenty-four buttons for a double six. Exact chances, and one long row of games as a check."""
import random
from fractions import Fraction as F
from itertools import product

SIX, DOUBLE = F(1, 6), F(1, 36)
WORDS = [''.join(w) for w in product('HT', repeat=3)]


def weight(word, p):
    """The weight of a row: p for each head and 1 - p for each tail, all multiplied."""
    k = word.count('H')
    return p**k * (1 - p) ** (len(word) - k)


def none(p, n):
    return (1 - p) ** n


def some(p, n):
    return 1 - none(p, n)


def first(p, n):
    return (1 - p) ** (n - 1) * p


if __name__ == '__main__':
    assert all(weight(w, F(1, 2)) == F(1, 8) for w in WORDS) and sum(weight(w, F(1, 3)) for w in WORDS) == 1
    assert [27 * weight(w, F(1, 3)) for w in ('HHH', 'HHT', 'HTT', 'TTT')] == [1, 2, 4, 8] and 1 + 3 * 2 + 3 * 4 + 8 == 27
    # after any row the next throw is as before: all rows of four, and a coin with 1/3
    for p in (F(1, 2), F(1, 3)):
        for w in product('HT', repeat=4):
            w = ''.join(w)
            assert weight(w + 'H', p) / (weight(w + 'H', p) + weight(w + 'T', p)) == p
    assert weight('TTTTH', F(1, 2)) == weight('TTTTT', F(1, 2)) == F(1, 32)
    # the first success
    assert [first(F(1, 2), n) for n in (1, 2, 3, 4)] == [F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
    assert [round(float(first(DOUBLE, n)), 4) for n in (1, 2, 3, 4)] == [.0278, .0270, .0263, .0255]
    for p in (F(1, 2), DOUBLE):
        assert all(sum(first(p, k) for k in range(1, n + 1)) == some(p, n) for n in (1, 5, 40))
    assert none(F(1, 2), 10) == F(1, 1024) and none(DOUBLE, 1000) < F(1, 10**12)
    # one die in four throws, two dice in twenty-four
    assert some(SIX, 4) == F(671, 1296) and round(671 / 1296, 3) == .518 and none(SIX, 4) == F(625, 1296)
    assert [round(float(some(DOUBLE, n)), 3) for n in (6, 24, 25, 36, 100, 200)] == [.156, .491, .506, .637, .940, .996]
    assert round(float(none(DOUBLE, 6)), 3) == .844
    assert round(float(none(DOUBLE, 24)), 3) == .509 and round(float(none(DOUBLE, 25)), 3) == .494 and round(float(none(DOUBLE, 200)), 4) == .0036
    assert next(n for n in range(1, 99) if some(DOUBLE, n) > F(1, 2)) == 25 and next(n for n in range(1, 99) if some(SIX, n) > F(1, 2)) == 4
    assert round(float(some(DOUBLE, 6)), 4) == .1555 and round(1 / 6, 4) == .1667 and round(float(none(DOUBLE, 36)), 3) == .363
    # think about it
    assert first(F(1, 2), 4) == F(1, 16) and none(SIX, 6) == F(15625, 46656) and round(15625 / 46656, 3) == .335
    assert F(1, 2) / (1 - F(1, 4)) == F(2, 3)  # the first head at the throw 1, 3, 5, ...
    # an estimate as a second way: 100000 games with 24 throws, fixed start
    rng = random.Random(24)
    won = sum(any(rng.randrange(36) == 0 for _ in range(24)) for _ in range(100_000))
    assert abs(won / 100_000 - .4914) < .006
