"""The numbers of A2 2.2: two walks each, sums of cosets, a rule that fails, a tune, and the clock with five hours."""
from itertools import product

W = (2, 1)
OLIVER, ALICE = ((1, 1), (0, 2)), ((3, 2), (4, 4))
TUNES, NAME = [(2, 3, 5), (4, 5, 7)], (0, 1, 3)
HOURS, LINE = 5, (1, 2)


def slat(p):
    return 2 * p[1] - p[0]


def plus(p, q):
    return tuple(a + b for a, b in zip(p, q, strict=True))


def minus(p, q):
    return tuple(a - b for a, b in zip(p, q, strict=True))


def times(c, p):
    return tuple(c * a for a in p)


def in_w(d):
    return d == times(d[1], W)


def swap(p):
    return (p[1], p[0])


def normal(tune):
    return tuple(a - tune[0] for a in tune)


def name(p):
    """The normal form on the clock with five hours: the member of the coset of p whose first number is 0."""
    return (0, (p[1] - 2 * p[0]) % HOURS)


ENDS = [plus(*OLIVER), plus(*ALICE)]
SPAN = [tuple(t * a % HOURS for a in LINE) for t in range(HOURS)]

if __name__ == '__main__':
    assert ENDS == [(1, 3), (7, 6)] and [slat(p) for p in ENDS] == [5, 5]
    assert [slat(p) for p in OLIVER] == [slat(p) for p in ALICE] == [1, 4]
    assert [sum(map(sum, who)) for who in (OLIVER, ALICE)] == [4, 13]   # steps in all
    d1, d2 = minus(ALICE[0], OLIVER[0]), minus(ALICE[1], OLIVER[1])
    assert (d1, d2) == ((2, 1), (4, 2)) and minus(ENDS[1], ENDS[0]) == (6, 3) == plus(d1, d2) == times(3, W)
    assert times(3, (1, 1)) == (3, 3) and times(3, (3, 2)) == (9, 6) and slat((3, 3)) == slat((9, 6)) == 3
    # adding and stretching never leave the line, whoever chooses: all representatives in a window
    window = list(product(range(-3, 4), repeat=2))
    for p, q in product(window, repeat=2):
        assert slat(plus(p, q)) == slat(p) + slat(q) and slat(times(3, p)) == 3 * slat(p)
    # the rule that exchanges the two numbers fails, because it takes (2, 1) out of W
    assert swap((1, 1)) == (1, 1) and swap((3, 2)) == (2, 3) and (slat((1, 1)), slat((2, 3))) == (1, 4)
    assert swap(W) == (1, 2) and not in_w((1, 2)) and slat((1, 2)) == 3
    # each line meets the blind once, at n/2 times (0, 1): (2y - x)/2 = y - x/2
    for x, y in window:
        assert in_w(minus((2 * x, 2 * y), (0, slat((x, y)))))
    # opposite of slat 1: (-1, -1) on slat -1
    assert slat((-1, -1)) == -1
    # tunes
    assert [normal(t) for t in TUNES] == [NAME, NAME] and minus(TUNES[1], TUNES[0]) == (2, 2, 2)
    for t in product(range(-2, 4), repeat=3):
        for h in (-3, 1, 5):
            assert normal(plus(t, (h, h, h))) == normal(t) == plus(times(normal(t)[1], (0, 1, 0)), times(normal(t)[2], (0, 0, 1)))
    assert normal((1, 1, 3)) == (0, 0, 2) and plus(NAME, (0, 0, 2)) == (0, 1, 5)
    assert plus((2, 3, 5), (1, 1, 3)) == (3, 4, 8) and normal((3, 4, 8)) == (0, 1, 5)
    # the clock with five hours
    points = list(product(range(HOURS), repeat=2))
    cosets = {}
    for p in points:
        cosets.setdefault(name(p), set()).add(p)
        assert name(p) in {tuple((a + b) % HOURS for a, b in zip(p, w, strict=True)) for w in SPAN}
    assert len(points) == 25 and len(cosets) == 5 and all(len(c) == 5 for c in cosets.values())
    assert set(SPAN) == {(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)} == cosets[(0, 0)]
    assert name((1, 4)) == name((3, 3)) == (0, 2)
    # questions
    assert [slat(p) for p in ((1, 1), (3, 2))] == [1, 1] and [p[0] for p in ((1, 1), (3, 2))] == [1, 3]
    assert normal((5, 4, 9)) == normal((1, 0, 5)) == (0, -1, 4) and normal((3, 2, 6)) == (0, -1, 3)
    print('ok')
