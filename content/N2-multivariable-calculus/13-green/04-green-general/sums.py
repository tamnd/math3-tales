"""The fence with a hundred bends of N2 13.4, the crossings of straight ways out of it, and the wind of the turn round a pole.

The fence is a long bent corridor round the goat. Its corners are noise with a fixed seed, and the program checks that no two sides meet.
"""
import random
import sys
from fractions import Fraction as F
from itertools import combinations
from math import atan2, cos, hypot, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import along, shoelace

GOAT, SCARECROW = (0.0, 0.0), (0.2, 1.72)
SHIFT = (1.65, .1)  # the goat stands in the corridor, and its pole is the origin


def fence(seed=22):
    """A hundred corners, counterclockwise: out along the outer side of a spiral corridor and back along its inner side."""
    rng = random.Random(seed)
    outer, inner = [], []
    for k in range(50):
        a = -.4 + k * 3.15 * pi / 49
        middle, half = .8 + .27 * a, .46
        u, v = rng.uniform(-.2, .2), rng.uniform(-.2, .2)
        b = a + rng.uniform(-.05, .05)
        outer.append(((middle + half + u) * cos(b), (middle + half + u) * sin(b)))
        inner.append(((middle - half + v) * cos(a), (middle - half + v) * sin(a)))
    return [(round(x + SHIFT[0], 2), round(y + SHIFT[1], 2)) for x, y in outer + inner[::-1]]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def meet(a, b, c, d):
    """Do the ways a b and c d cross? A corner that lies on a way counts with its left side, so no crossing is counted twice."""
    return (cross(a, b, c) < 0) != (cross(a, b, d) < 0) and (cross(c, d, a) < 0) != (cross(c, d, b) < 0)


def sides_of(corners):
    return list(zip(corners, corners[1:] + corners[:1], strict=True))


def crossings(corners, a, far):
    """The places where the straight way from a to far crosses the fence, as parts of the way, in order."""
    found = []
    for c, d in sides_of(corners):
        if meet(a, far, c, d):
            m, n = cross(c, d, a), cross(c, d, far)
            found.append(m / (m - n))
    return sorted(found)


def turns(corners, pole):
    """The turn of a string from the pole to a walker, after each side. This is the sum along the walk in the wind of the turn."""
    total, out = 0.0, [0.0]
    for (a, b), (c, d) in sides_of(corners):
        u, v, w, z = a - pole[0], b - pole[1], c - pole[0], d - pole[1]
        total += atan2(u * z - v * w, u * w + v * z)
        out.append(total)
    return out


def triangles(corners):
    """Cut off one corner after the other, always along a straight way inside the field."""
    left, out = list(corners), []
    while len(left) > 3:
        for k in range(len(left)):
            a, b, c = left[k - 1], left[k], left[(k + 1) % len(left)]
            if cross(a, b, c) <= 0:
                continue
            others = [p for p in left if p not in (a, b, c)]
            if any(cross(a, b, p) >= 0 and cross(b, c, p) >= 0 and cross(c, a, p) >= 0 for p in others):
                continue
            out.append((a, b, c))
            left.pop(k)
            break
        else:
            raise ValueError('no corner can be cut off')
    return [*out, tuple(left)]


def pole_wind(x, y):
    r = x * x + y * y
    return -y / r, x / r


FENCE = fence()
FAR = {'north': (0, 9), 'east': (9, 0), 'south': (0, -9), 'west': (-9, 0)}


def ways(a):
    return {k: len(crossings(FENCE, a, (a[0] + d[0], a[1] + d[1]))) for k, d in FAR.items()}


GOAT_TURNS, SCARECROW_TURNS = turns(FENCE, GOAT), turns(FENCE, SCARECROW)


def square(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


if __name__ == '__main__':
    assert len(FENCE) == len(set(FENCE)) == 100
    for (i, (a, b)), (j, (c, d)) in combinations(enumerate(sides_of(FENCE)), 2):
        assert j - i in (1, 99) or not meet(a, b, c, d)
    assert ways(GOAT) == {'north': 3, 'east': 5, 'south': 1, 'west': 3}
    assert ways(SCARECROW) == {'north': 2, 'east': 6, 'south': 2, 'west': 2}
    # the string turns once round the goat and not at all round the scarecrow
    assert abs(GOAT_TURNS[-1] - 2 * pi) < 1e-9 and abs(SCARECROW_TURNS[-1]) < 1e-9
    assert 1.5 < max(GOAT_TURNS) / (2 * pi) < 1.55 and min(GOAT_TURNS) >= 0
    print('scarecrow', min(SCARECROW_TURNS) / 2 / pi, max(SCARECROW_TURNS) / 2 / pi)
    whole = sum(along(pole_wind, lambda t, a=a, b=b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), 0, 1, 400) for a, b in sides_of(FENCE))
    assert abs(whole - 2 * pi) < 1e-3
    assert min(hypot(x, y) for x, y in FENCE) > .2  # the small circle round the pole fits in
    cut = triangles(FENCE)
    assert len(cut) == 98 and abs(sum(cross(*t) for t in cut) - sum(shoelace(FENCE))) < 1e-9
    # the wind of the turn: both slopes at (2, 1), and three circles
    h = 1e-5
    q_x = (pole_wind(2 + h, 1)[1] - pole_wind(2 - h, 1)[1]) / (2 * h)
    p_y = (pole_wind(2, 1 + h)[0] - pole_wind(2, 1 - h)[0]) / (2 * h)
    assert abs(q_x - float(F(-3, 25))) < 1e-8 and abs(p_y - float(F(-3, 25))) < 1e-8
    for r in (1, 2, .1):
        assert abs(along(pole_wind, lambda t, r=r: (r * cos(t), r * sin(t)), 0, 2 * pi) - 2 * pi) < 1e-4
    # questions
    assert abs(turns(square(1, 3, -1, 1), GOAT)[-1]) < 1e-9 and abs(turns(square(-1, 1, -1, 1), GOAT)[-1] - 2 * pi) < 1e-9
    assert abs(along(pole_wind, lambda t: (3 * cos(t), -sin(t)), 0, 2 * pi) + 2 * pi) < 1e-4
    print('ok')
