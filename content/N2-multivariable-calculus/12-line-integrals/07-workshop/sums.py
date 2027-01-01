"""The numbers of the workshop of Chapter 12: walks along the vanes, the eight, the leaves and the puzzles."""
import importlib.util
from itertools import permutations
from math import cos, hypot, isclose, pi, sin
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('winding', Path(__file__).parent.parent / '06-li-winding' / 'sums.py')
WINDING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WINDING)

STEPS = {'E': (1, 0), 'N': (0, 1), 'W': (-1, 0), 'S': (0, -1)}
WALKS = ['EEENN', 'NNEEE', 'ENENE', 'EEENNWWWSS', 'NNEEESSWWW']
PLACES = {'A': (-1.1, 0), 'B': (1.1, 0), 'C': (0, -.8)}


def hill(x, y):
    return y, x


def ring(x, y):
    return -y, x


def legs(wind, walk, at=(0, 0)):
    """What each step gives. On such a step the part of the wind along it stays the same."""
    (x, y), out = at, []
    for c in walk:
        dx, dy = STEPS[c]
        u, v = wind(x + dx / 2, y + dy / 2)
        out.append(u * dx + v * dy)
        x, y = x + dx, y + dy
    return out


def along(wind, path, n=20000):
    """The integral along a path with t from 0 to 1, by many small pieces."""
    total, (a, b) = 0, path(0)
    for k in range(1, n + 1):
        c, d = path(k / n)
        u, v = wind((a + c) / 2, (b + d) / 2)
        total += u * (c - a) + v * (d - b)
        a, b = c, d
    return total


def eight(t):
    return 2 * sin(t), sin(2 * t)


def box(wind, c, d, a, b):
    """Once round the field with the corner (c, d) and the sides a and b, counterclockwise."""
    corners = [(c, d), (c + a, d), (c + a, d + b), (c, d + b), (c, d)]
    return [along(wind, lambda t, p=p, q=q: (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), 50) for p, q in zip(corners, corners[1:], strict=False)]


if __name__ == '__main__':
    assert [sum(legs(hill, w)) for w in WALKS] == [6, 6, 6, 0, 0]
    assert [sum(legs(ring, w)) for w in WALKS] == [6, -6, 0, 12, -12]
    assert legs(ring, 'ENENE') == [0, 1, -1, 2, -2] and legs(hill, 'ENENE') == [0, 1, 1, 2, 2]
    for name, want in (('A', 1), ('B', -1), ('C', 0)):
        assert abs(WINDING.rounds(eight, PLACES[name]) - want) < 1e-4 and isclose(WINDING.by_angles(eight, PLACES[name]), want, abs_tol=1e-9)
    # the leaves: length of the round divided by the speed
    assert [round(2 * pi * r / r, 6) for r in (1, 2)] == [round(2 * pi, 6)] * 2 and isclose(2 * pi * 2 / (1 / 2), 4 * 2 * pi)
    # puzzles
    assert isclose(along(lambda x, y: (3, 0), lambda t: (4 * t, 5 * t * t)), 12)
    assert isclose(along(hill, lambda t: (1 + 2 * t, 2 + 2 * t)), 10) and 3 * 4 - 1 * 2 == 10
    far = lambda x, y: (2 * x, 2 * y)
    assert abs(along(far, lambda t: (cos(pi * t), sin(pi * t)))) < 1e-9 and abs(along(far, lambda t: (1 - 2 * t, 0))) < 1e-9
    assert isclose(along(far, lambda t: (1 - t, 0)), -1)
    e = 1e-5
    fields = [(lambda x, y: (x, y), lambda x, y: (x * x + y * y) / 2), (lambda x, y: (2 * x * y + 1, x * x), lambda x, y: x * x * y + x),
              (lambda x, y: (cos(y), -x * sin(y)), lambda x, y: x * cos(y))]
    for f, h in fields:
        for x, y in ((.3, .8), (-1.2, 2)):
            assert hypot((h(x + e, y) - h(x - e, y)) / (2 * e) - f(x, y)[0], (h(x, y + e) - h(x, y - e)) / (2 * e) - f(x, y)[1]) < 1e-8
    for c, d, a, b in ((0, 0, 3, 2), (5, 7, 3, 2), (-2, 1, 1.5, 4)):
        got = box(ring, c, d, a, b)
        assert all(isclose(g, w, abs_tol=1e-9) for g, w in zip(got, (-d * a, (c + a) * b, (d + b) * a, -c * b), strict=True)) and isclose(sum(got), 2 * a * b)
    assert sorted({sum(legs(ring, w)) for w in permutations('EEENN')}) == [-6, -4, -2, 0, 2, 4, 6]
    assert sum(legs(ring, 'ENWS')) == 2 and sum(legs(ring, 'ENWS' + 'SWNE')) == 2 - 2
    assert sorted({a + b + c for a in (1, -1) for b in (1, -1) for c in (1, -1)}) == [-3, -1, 1, 3]
    print('ok')
