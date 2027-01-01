"""The bills of tale A2 11.1. Whole numbers only."""
from itertools import product

LEFT, RIGHT = (2, 3), (6, 1)
FEES = ((1, 4), (2, 5))
MINUTES = ((2, 1), (1, 3))
DOT, AREA = ((1, 0), (0, 1)), ((0, 1), (-1, 0))
POLY = (((1, 0), (0, 0)), ((0, 1), (1, 0)), ((0, 0), (0, 1)))


def table(v, w):
    """The entry in row i and column j is v_i times w_j."""
    return tuple(tuple(a * b for b in w) for a in v)


def bill(card, t):
    return sum(c * n for row, line in zip(card, t, strict=True) for c, n in zip(row, line, strict=True))


def meet(v, w, card=FEES):
    """The bill counted meeting by meeting, without the table."""
    left = [i for i, n in enumerate(v) for _ in range(n)]
    right = [j for j, n in enumerate(w) for _ in range(n)]
    return sum(card[i][j] for i, j in product(left, right)), len(left) * len(right)


def scale(c, v):
    return tuple(c * a for a in v)


def add(v, w):
    return tuple(a + b for a, b in zip(v, w, strict=True))


TICKET = table(LEFT, RIGHT)
COSTS = tuple(tuple(c * n for c, n in zip(a, b, strict=True)) for a, b in zip(FEES, TICKET, strict=True))
BILL = bill(FEES, TICKET)

if __name__ == '__main__':
    assert TICKET == ((12, 2), (18, 3)) and COSTS == ((12, 8), (36, 15))
    assert BILL == 71 and meet(LEFT, RIGHT) == (71, 35)
    assert bill(MINUTES, TICKET) == 53 == meet(LEFT, RIGHT, MINUTES)[0]
    twice, both = scale(2, LEFT), scale(2, RIGHT)
    assert twice == (4, 6) and both == (12, 2)
    assert meet(twice, RIGHT) == (142, 70) and meet(LEFT, both) == (142, 70) and meet(twice, both) == (284, 140)
    assert bill(FEES, table(twice, both)) == 284 and table(twice, both) == ((48, 8), (72, 12))
    assert meet((1, 0), RIGHT) == (10, 7) and meet(add(LEFT, (1, 0)), RIGHT)[0] == 81
    assert meet(LEFT, (0, 0)) == (0, 0) == meet((0, 0), RIGHT)
    # single things: 2 a + 3 b with 6 c + d
    single = {(i, j): meet(((1, 0), (0, 1))[i], ((1, 0), (0, 1))[j])[0] for i in (0, 1) for j in (0, 1)}
    assert [single[k] for k in sorted(single)] == [1, 4, 2, 5]
    assert 2 * 6 * single[0, 0] + 2 * 1 * single[0, 1] + 3 * 6 * single[1, 0] + 3 * 1 * single[1, 1] == 71
    assert bill(DOT, TICKET) == 15 == 2 * 6 + 3 * 1
    assert bill(AREA, TICKET) == -16 == 2 * 1 - 3 * 6
    assert [bill(c, TICKET) for c in POLY] == [12, 20, 3]
    for t in range(-3, 4):
        assert (2 + 3 * t) * (6 + t) == 12 + 20 * t + 3 * t * t
    # rules that are not of this kind
    assert sum(LEFT) + sum(RIGHT) == 12 and sum(twice) + sum(RIGHT) == 17
    assert LEFT[0] * LEFT[1] == 6 and twice[0] * twice[1] == 24
    # no pair of bags gives 1 0 over 0 1: the corner products would be 1 = (a c)(b d) = (a d)(b c) = 0
    assert all(table((a, b), (c, d)) != ((1, 0), (0, 1)) for a, b, c, d in product(range(-6, 7), repeat=4))
    assert all(a * c * b * d == a * d * b * c for a, b, c, d in product(range(-3, 4), repeat=4))
    assert table((1, 2), (3, 5)) == ((3, 5), (6, 10)) and meet((1, 2), (3, 5))[0] == 85
    assert meet(scale(3, LEFT), scale(5, RIGHT))[0] == 1065 == 15 * 71
    print('ok')
