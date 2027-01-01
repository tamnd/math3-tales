"""The numbers of D11 1.2: pegs on a hoop. Each hoop is cut with its strings, one after the other, and the parts are counted."""
from itertools import combinations
from math import comb, cos, hypot, radians, sin

SIX = [6, 60, 131, 184, 259, 312]  # degrees on the hoop. No three strings meet inside, and each part is large enough for a number
EVEN = [90, 30, 330, 270, 210, 150]
SHIFTED = [90, 30, 346, 270, 210, 150]  # the even hoop after one peg has moved a little
TEN = [93, 52, 20, -18, -49, -88, 236, 193, 161, 124]
SMALL = [[90], [90, 250], [90, 330, 200], [100, 20, 290, 200], [90, 15, 305, 230, 155]]
GUESSES = [2 ** (n - 1) for n in range(1, 11)]


def place(angle):
    return cos(radians(angle)), sin(radians(angle))


def cut(parts, a, b):
    """Cut all parts with the straight line through a and b."""
    after = []
    for part in parts:
        side = [(b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) for x, y in part]
        if max(side) < 1e-9 or min(side) > -1e-9:
            after.append(part)
            continue
        left, right = [], []
        for k, (p, s) in enumerate(zip(part, side, strict=True)):
            q, t = part[(k + 1) % len(part)], side[(k + 1) % len(part)]
            if s > -1e-9:
                left.append(p)
            if s < 1e-9:
                right.append(p)
            if (s > 1e-9 and t < -1e-9) or (s < -1e-9 and t > 1e-9):
                u = s / (s - t)
                c = (p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1]))
                left.append(c)
                right.append(c)
        after += [left, right]
    return after


def parts(pegs):
    """All parts of the round board, as polygons. The round edge has 360 corners and the pegs are among them."""
    parts_ = [[place(a) for a in sorted({k % 360 for k in range(360)} | {p % 360 for p in pegs})]]
    for p, q in combinations(pegs, 2):
        parts_ = cut(parts_, place(p), place(q))
    return parts_


def crossings(pegs):
    """The points inside where two strings cross: one for each pair of strings that separate each other's ends."""
    found = []
    order = sorted(p % 360 for p in pegs)
    for a, b, c, d in combinations(order, 4):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = map(place, (a, c, b, d))
        low = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        m, n = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
        found.append(((m * (x3 - x4) - (x1 - x2) * n) / low, (m * (y3 - y4) - (y1 - y2) * n) / low))
    return found


def rule(n):
    return 1 + comb(n, 2) + comb(n, 4)


if __name__ == '__main__':
    assert [len(parts(h)) for h in SMALL] == [1, 2, 4, 8, 16]
    assert len(parts(SIX)) == 31 and len(parts(EVEN)) == 30 and len(parts(SHIFTED)) == 31 and len(parts(TEN)) == 256
    assert [rule(n) for n in range(1, 11)] == [1, 2, 4, 8, 16, 31, 57, 99, 163, 256] and GUESSES[5] == 32 and GUESSES[9] == 512
    for n in range(1, 11):
        pegs = TEN[:n]
        points = crossings(pegs)
        assert len(points) == comb(n, 4) and len(parts(pegs)) == rule(n)
        assert all(hypot(a - c, b - d) > 1e-4 for (a, b), (c, d) in combinations(points, 2))  # no three strings in one point
    even = crossings(EVEN)
    assert sum(hypot(x, y) < 1e-9 for x, y in even) == 3  # three crossings fall on the middle
    assert 10 * 9 // 2 == 45 and 10 * 9 * 8 * 7 // 24 == 210 and 6 * 5 * 4 * 3 // 24 == 15 and 7 * 6 * 5 * 4 // 24 == 35
    for a, b, c, d in combinations(range(6), 4):  # of the three ways to make two strings from four pegs, one crosses
        ways = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
        assert [(p < r < q) != (p < s < q) for (p, q), (r, s) in ways] == [False, True, False]
    assert all(all((n * n - n + 41) % d for d in range(2, 41)) for n in range(1, 41)) and 41 * 41 - 41 + 41 == 41 * 41
    assert [n * n - n + 41 for n in (1, 2, 3)] == [41, 43, 47]
    print('ok')
