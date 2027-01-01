"""The numbers of A2 5.5: the plate 4 -2 over 1 1, and Number Eight behind three curtains."""
from fractions import Fraction


def mul(a, b):
    return [[sum(u * v for u, v in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def go(a, v, beats=1):
    for _ in range(beats):
        v = [sum(p * q for p, q in zip(row, v, strict=True)) for row in a]
    return v


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def times(p, q):
    """The product of two recipes, from the constant term up."""
    out = [0] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            out[i + j] += u * v
    return out


def feed(c, a, v):
    """The recipe c in the machine a for the push v."""
    out = [0] * len(v)
    for k in c:
        out, v = [o + k * u for o, u in zip(out, v, strict=True)], go(a, v)
    return out


def rank(rows):
    rows, r = [[Fraction(v) for v in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            f = rows[i][c] / rows[r][c]
            rows[i] = [u - f * v for u, v in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


A = [[4, -2], [1, 1]]
PUSH = [5, 3]
SHARE3 = feed([-2, 1], A, PUSH)   # silenced by x - 3
SHARE2 = feed([3, -1], A, PUSH)   # silenced by x - 2
SHEAR = [[2, 1], [0, 2]]

EIGHT = [[0] * 8 for _ in range(8)]
EIGHT[0][1] = EIGHT[1][2] = 1
EIGHT[4][5], EIGHT[5][4] = -1, 1
EIGHT[6][7], EIGHT[7][6], EIGHT[7][7] = -1, 1, -1
STAIR, TURN, THIRD = [0, 0, 0, 1], [1, 0, 1], [1, 1, 1]
ONES = [1] * 8
LEFT = {'stair': feed(times(TURN, THIRD), EIGHT, ONES), 'turn': feed(times(STAIR, THIRD), EIGHT, ONES), 'third': feed(times(STAIR, TURN), EIGHT, ONES)}
SIX, TWELVE = go(EIGHT, ONES, 6), go(EIGHT, ONES, 12)


def shares(v):
    rows = list(zip(v, go(EIGHT, v, 6), go(EIGHT, v, 12), strict=True))
    return [[a - c for a, _, c in rows], [Fraction(c - b, 2) for _, b, c in rows], [Fraction(b + c, 2) for _, b, c in rows]]


if __name__ == '__main__':
    units = one(8)
    assert go(A, PUSH) == [14, 8] and SHARE3 == [4, 2] and SHARE2 == [1, 1]
    assert go(A, [4, 2]) == [12, 6] and go(A, [1, 1]) == [2, 2]
    for v in ([1, 0], [0, 1], [5, 3]):
        a, b = feed([-2, 1], A, v), feed([3, -1], A, v)
        assert [p + q for p, q in zip(a, b, strict=True)] == v
        assert not any(feed([-3, 1], A, a)) and not any(feed([-2, 1], A, b)) and not any(feed([6, -5, 1], A, v))
    assert feed([-2, 1], A, [1, 0]) == [2, 1] and feed([3, -1], A, [1, 0]) == [-1, -1]
    assert feed([-2, 1], A, [0, 1]) == [-2, -1] and feed([3, -1], A, [0, 1]) == [2, 2]
    # one factor twice: the plate minus 2I makes (b, 0) of (a, b), and its square is 0
    assert feed([-2, 1], SHEAR, [7, 4]) == [4, 0] and not any(feed([4, -4, 1], SHEAR, [7, 4])) and go(SHEAR, [0, 1]) == [1, 2]
    # Number Eight: the recipes of single dials, and of the whole
    assert [go(EIGHT, units[2], k) for k in (1, 2, 3)] == [units[1], units[0], [0] * 8] and not any(go(EIGHT, units[3]))
    for k in (4, 5):
        assert not any(feed(TURN, EIGHT, units[k])) and any(go(EIGHT, units[k]))
    for k in (6, 7):
        assert not any(feed(THIRD, EIGHT, units[k]))
    whole = times(STAIR, times(TURN, THIRD))
    assert whole == [0, 0, 0, 1, 1, 2, 1, 1] and all(not any(feed(whole, EIGHT, e)) for e in units)
    # the rule of one beat, as the tale prints it, and why three beats bring dials 7 and 8 back
    d = [3, 1, 4, 1, 5, 9, 2, 6]
    assert go(EIGHT, d) == [d[1], d[2], 0, 0, -d[5], d[4], -d[7], d[6] - d[7]]
    assert times([-1, 1], THIRD) == [-1, 0, 0, 1] and all(go(EIGHT, units[k], 3) == units[k] for k in (6, 7))
    # two parts fed: what is left, and how many directions
    assert LEFT == {'stair': [4, 2, 1, 1, 0, 0, 0, 0], 'turn': [0, 0, 0, 0, 1, 1, 0, 0], 'third': [0, 0, 0, 0, 0, 0, 1, 0]}
    for pair, size in ((times(TURN, THIRD), 4), (times(STAIR, THIRD), 2), (times(STAIR, TURN), 2)):
        assert rank([feed(pair, EIGHT, e) for e in units]) == size
    assert SIX == [0, 0, 0, 0, -1, -1, 1, 1] and TWELVE == [0, 0, 0, 0, 1, 1, 1, 1]
    for v in units + [ONES, [3, 1, 4, 1, 5, 9, 2, 6]]:
        s = shares(v)
        assert s == [v[:4] + [0] * 4, [0] * 4 + v[4:6] + [0] * 2, [0] * 6 + v[6:]]
    # the clock with five hours: x^2 + 1 = (x + 2)(x + 3) gives two rooms in the place of one; x^2 + x + 1 has no root there
    assert [(x * x + 1) % 5 for x in range(5)].count(0) == 2 and all((x * x + x + 1) % 5 for x in range(5))
    # the questions: 1 1 over 0 2, and the quarter turn with a still axis
    q = [[1, 1], [0, 2]]
    assert feed([-1, 1], q, [1, 3]) == [3, 3] and feed([2, -1], q, [1, 3]) == [-2, 0]
    r = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
    assert go(r, [3, 4, 5], 2) == [-3, -4, 5]
    print('ok')
