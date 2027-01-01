"""All numbers of D11 12.5. Two piles on two tables, and a number for each position."""
from functools import cache

LEFT, RIGHT = (1, 2), (1, 2, 3)         # what one may take
START, FIRST = (5, 7), (5, 6)
OLIVER = [(5, 7), (3, 7), (3, 4), (1, 4), (0, 4), (0, 3), (0, 0)]
GAME = [(5, 7), (5, 6), (5, 3), (5, 2), (3, 2), (3, 0), (2, 0), (0, 0)]
ANSWER = {(4, 6): (4, 5), (3, 6): (3, 4), (5, 5): (4, 5), (5, 4): (3, 4), (5, 3): (5, 2)}


def mex(s):
    """The smallest natural number that is missing in s."""
    n = 0
    while n in s:
        n += 1
    return n


@cache
def number(n, take):
    return mex({number(n - k, take) for k in take if k <= n})


def numbers(p):
    return number(p[0], LEFT), number(p[1], RIGHT)


def moves(p):
    return [(p[0] - k, p[1]) for k in LEFT if k <= p[0]] + [(p[0], p[1] - k) for k in RIGHT if k <= p[1]]


@cache
def bad(p, last_wins=True):
    """True if the person who has to move can't force a win. All cases are tried."""
    if p == (0, 0):
        return last_wins
    return all(not bad(q, last_wins) for q in moves(p))


def wins(p):
    return [q for q in moves(p) if bad(q)]


@cache
def value(p):
    """The number of both tables together, found like any other number."""
    return mex({value(q) for q in moves(p)})


if __name__ == '__main__':
    assert [number(n, LEFT) for n in range(6)] == [0, 1, 2, 0, 1, 2]
    assert [number(n, RIGHT) for n in range(8)] == [0, 1, 2, 3, 0, 1, 2, 3]
    for x in range(40):
        for y in range(40):
            a, b = numbers((x, y))
            assert bad((x, y)) == (a == b) and value((x, y)) == a ^ b
    assert numbers(START) == (2, 3) and wins(START) == [FIRST]
    assert len(moves(START)) == 5 and wins((3, 7)) == [(3, 4)]
    for g in (OLIVER, GAME):
        assert all(b in moves(a) for a, b in zip(g, g[1:], strict=False))
    assert all(bad(p) for p in OLIVER[2::2]) and all(bad(p) for p in GAME[1::2])
    assert len(moves(FIRST)) == 5 and set(moves(FIRST)) == set(ANSWER)
    for p, q in ANSWER.items():
        assert q in wins(p)
        assert numbers(p)[0] != numbers(p)[1] and numbers(q)[0] == numbers(q)[1]
    assert sum(bad((x, y)) for x in range(6) for y in range(8)) == 12
    # small pairs: good or bad, each table on its own, and both together
    assert bad((1, 1)) and not bad((2, 1)) and not bad((1, 0)) and bad((3, 4)) and not bad((3, 1))
    # the last move loses: equal numbers are once good and once bad
    assert not bad((1, 1), False) and bad((2, 2), False)
    # heaps 1, 1 and 3 with at most two pebbles (12.4)
    assert [number(n, LEFT) for n in (1, 1, 3)] == [1, 1, 0]
    # the questions
    assert mex({0, 2, 3}) == 1 and mex({1, 2}) == 0 and mex(set()) == 0
    assert wins((4, 6)) == [(2, 6), (4, 5)] and numbers((10, 11)) == (1, 3) and wins((10, 11)) == [(10, 9)]
    print('12.5 ok')
