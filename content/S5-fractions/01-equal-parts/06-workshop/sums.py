"""The numbers of the workshop of S5 Chapter 1: the cakes of the play with every cut, the game, the strips and the puzzles."""
from fractions import Fraction
from itertools import combinations

# The five paper cakes of the play, seen from above. Each has eight marks A to H on its edge, with the clock. The same numbers stand in play.js.
CAKES = {
    'oblong': ([(0, 0), (240, 0), (240, 120), (0, 120)], [(60, 0), (120, 0), (180, 0), (240, 60), (180, 120), (120, 120), (60, 120), (0, 60)]),
    'square': ([(0, 0), (180, 0), (180, 180), (0, 180)], [(0, 0), (90, 0), (180, 0), (180, 90), (180, 180), (90, 180), (0, 180), (0, 90)]),
    'leaning': ([(60, 0), (240, 0), (180, 120), (0, 120)], [(60, 0), (150, 0), (240, 0), (210, 60), (180, 120), (90, 120), (0, 120), (30, 60)]),
    'triangle': ([(120, 0), (240, 180), (0, 180)], [(120, 0), (180, 90), (240, 180), (180, 180), (120, 180), (60, 180), (0, 180), (60, 90)]),
    'house': ([(90, 0), (180, 60), (180, 180), (0, 180), (0, 60)], [(90, 0), (180, 60), (180, 120), (180, 180), (90, 180), (0, 180), (0, 120), (0, 60)]),
}
LETTERS = 'ABCDEFGH'


def side(points, p):
    """Where p lies on the edge: the number of the side and how far along."""
    for i, (a, b) in enumerate(zip(points, points[1:] + points[:1], strict=True)):
        if (b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0]):
            t = Fraction((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1]), (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
            if 0 <= t < 1:
                return i + t
    raise ValueError(p)


def cut(name, one, two):
    """The two pieces after the cut from one letter to the other, or None if the line only runs along the edge."""
    points, marks = CAKES[name]
    p, q = marks[LETTERS.index(one)], marks[LETTERS.index(two)]
    s, t = side(points, p), side(points, q)
    n = len(points)

    def walk(s, p, t, q):
        out, i = [p], int(s) + 1
        while (i - s) < ((t - s) % n):
            out.append(points[i % n])
            i += 1
        return out + [q]
    a, b = walk(s, p, t, q), walk(t, q, s, p)
    return None if not area(a) or not area(b) else (a, b)


def area(points):
    return abs(sum(Fraction(a[0] * b[1] - b[0] * a[1]) for a, b in zip(points, points[1:] + points[:1], strict=True))) / 2


def middle(points):
    """The balance point of a piece."""
    x = y = w = Fraction(0)
    for a, b in zip(points, points[1:] + points[:1], strict=True):
        c = Fraction(a[0] * b[1] - b[0] * a[1])
        x, y, w = x + (a[0] + b[0]) * c, y + (a[1] + b[1]) * c, w + c
    return x / (3 * w), y / (3 * w)


def covers(a, b):
    """The ways (half turn, flip) in which b lies exactly on a."""
    (ax, ay), (bx, by) = middle(a), middle(b)
    still = {(x - ax, y - ay) for x, y in a}
    ways = []
    for turn in (0, 1):
        for flip in (0, 1):
            h, v = -1 if turn != flip else 1, -1 if turn else 1
            if {((x - bx) * h, (y - by) * v) for x, y in b} == still:
                ways.append((turn, flip))
    return ways


def alike(a, b):
    """Is there any move at all, with any turn and any flip, that lays b on a? The test compares the distances of all corners."""
    far = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    n = len(a)
    if n != len(b):
        return False
    return any(all(far(a[i], a[j]) == far(c[i], c[j]) for i in range(n) for j in range(n))
               for d in (b, b[::-1]) for k in range(n) for c in [d[k:] + d[:k]])


def verdicts(name):
    """Every line between two letters: what the play says about it."""
    out = dict(cover=[], same=[], edge=[], other=[])
    for one, two in combinations(LETTERS, 2):
        both = cut(name, one, two)
        if both is None:
            out['edge'].append(one + two)
        elif covers(*both):
            out['cover'].append(one + two)
        else:
            out['same' if area(both[0]) == area(both[1]) else 'other'].append(one + two)
    return out


def once_more(name, line, corner, a, b):
    """Halves that do not cover each other: the piece with this corner is cut from a to b.

    The small bit is turned half round about b, and then it covers the other piece."""
    marks = CAKES[name][1]
    at = lambda c: marks[LETTERS.index(c)]
    both = cut(name, *line)
    here, other = both if at(corner) in both[0] else both[::-1]
    rest = [c for c in line if c != a][0]
    (ax, ay), (bx, by) = at(a), at(b)
    assert at(corner) in here and (2 * bx - at(corner)[0], 2 * by - at(corner)[1]) == at(rest)     # the bit closes along the other half of its edge
    return alike([at(rest), at(a), (2 * bx - ax, 2 * by - ay)], other)


TABLE = {
    'oblong': (['AE', 'BF', 'CG', 'DH'], []),
    'square': (['AE', 'BF', 'CG', 'DH'], []),
    'leaning': (['AE', 'BF', 'CG', 'DH'], []),
    'triangle': (['AE'], ['BG', 'CH']),
    'house': (['AE'], []),
}

STRIP = 24
FOLDS = (2, 4, 8, 3, 6, 12)                                  # in the order of the folding
GAME = (Fraction(27, 2), Fraction(21, 2))                    # the two pieces of the strip in the picture of the game, in cm
CAKE = 60
TAGS = [(5, 8), (3, 5)]                                      # the tags with a wiped number
PIECE = 10                                                   # the piece on the long tray
TABLES = (2, 3, 5)                                           # who sits at the three tables already
GRID = dict(A=(4, 3), B=(3, 4), C=(2, 5))                    # the cakes under the cloth: into how many parts, and how many squares one part is long
YELLOW, BLUE = 3, 5
ELEPHANTS, MICE, WEIGHS = 2, 4, 4

if __name__ == '__main__':
    for name, (points, marks) in CAKES.items():
        for m in marks:
            side(points, m)
        v = verdicts(name)
        print(name, v)
        assert (v['cover'], v['same']) == TABLE[name]
        for one, two in combinations(LETTERS, 2):
            both = cut(name, one, two)
            if both:
                assert area(both[0]) + area(both[1]) == area(points)
                assert alike(*both) == bool(covers(*both)), (name, one, two)     # a half turn and a flip are enough in the play
    assert once_more('triangle', 'BG', 'C', 'B', 'E') and once_more('triangle', 'CH', 'G', 'H', 'E')
    assert sum(GAME) == STRIP and GAME[0] - GAME[1] == 3
    assert [Fraction(STRIP, n) for n in FOLDS] == [12, 6, 3, 8, 4, 2]
    assert Fraction(CAKE, 2) / 3 == PIECE == Fraction(1, 6) * CAKE
    assert [Fraction(CAKE, n + 1) for n in TABLES] == [20, 15, 10]
    assert [n * k for n, k in GRID.values()] == [12, 12, 10]
    assert YELLOW + BLUE == 8
    assert (ELEPHANTS + MICE) == 3 * 2 and ELEPHANTS * WEIGHS + MICE == 3 * 4
    print('S5 1.6: the numbers are right')
