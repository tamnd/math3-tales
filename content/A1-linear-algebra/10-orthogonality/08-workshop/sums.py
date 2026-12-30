"""The numbers of the workshop of A1 10: a mirror on a pivot, a raisin, three secrets and nine puzzles."""
from fractions import Fraction as F
from itertools import product
from math import atan2, cos, degrees, hypot, isclose, radians, sin, sqrt

POST = (3, 4)
TARGETS = {'garden': (5, 0), 'cupboard': (-5, 0), 'plums': (0, 5), 'lamp': (4, 4)}
START = 80                                     # the first position of the mirror, in degrees
RAISIN, ALONG = 12, (0, 1, 2, 5, 9, 16)        # centimetres
PATTERNS = ((1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
SECRETS = (2, 3, 5)
LEANING = (1, 1, 1, -1)


def dot(u, v, weights=None):
    return sum(a * b * w for a, b, w in zip(u, v, weights or [1] * len(u), strict=True))


def image(x, degree):
    """The arrow x in a mirror through 0 whose glass runs in the direction of this angle."""
    t = radians(2 * degree)
    return cos(t) * x[0] + sin(t) * x[1], sin(t) * x[0] - cos(t) * x[1]


def glass(x, y):
    """The angle of the mirror that sends x to y."""
    return degrees(atan2(x[1] + y[1], x[0] + y[0])) % 180


def mix(numbers, patterns):
    return tuple(sum(n * p[k] for n, p in zip(numbers, patterns, strict=True)) for k in range(4))


def threads():
    return [hypot(RAISIN, k) for k in ALONG]


STRIP = mix(SECRETS, PATTERNS)

if __name__ == '__main__':
    # the mirror on the pivot
    assert [round(glass(POST, TARGETS[k]), 1) for k in ('garden', 'cupboard', 'plums')] == [26.6, 116.6, 71.6]
    for k in ('garden', 'cupboard', 'plums'):
        near = min(hypot(*(a - b for a, b in zip(image(POST, d / 2), TARGETS[k], strict=True))) for d in range(361))
        assert near < .05, k                     # the steps of the slider are half a degree
    assert [tuple(a - b for a, b in zip(POST, TARGETS[k], strict=True)) for k in ('garden', 'cupboard', 'plums')] == [(-2, 4), (8, 4), (3, -1)]
    lamp = min(hypot(*(a - b for a, b in zip(image(POST, d / 2), TARGETS['lamp'], strict=True))) for d in range(361))
    assert round(hypot(4, 4), 2) == 5.66 and .65 < lamp < .67
    a, b = image(POST, START), image(POST, START + 10)
    turn = degrees(atan2(b[1], b[0]) - atan2(a[1], a[0]))
    assert isclose(turn, 20) and [round(c, 1) for c in a] == [-1.5, 4.8]
    assert (round(degrees(atan2(4, 3))), round(degrees(atan2(a[1], a[0]))), round(degrees(atan2(b[1], b[0])))) == (53, 107, 127)
    # the raisin
    assert [f'{t:.2f}' for t in threads()] == ['12.00', '12.04', '12.17', '13.00', '15.00', '20.00']
    # three secrets on one strip
    assert STRIP == (10, -6, -4, 0) and sum(STRIP) == 0
    assert all(dot(p, q) == (4 if p is q else 0) for p, q in product((*PATTERNS, (1, 1, 1, 1)), repeat=2))
    assert [dot(p, STRIP) for p in PATTERNS] == [8, 12, 20]
    smudged = (10, -6, -3, 0)
    assert [F(dot(p, smudged), 4) for p in PATTERNS] == [F(7, 4), F(13, 4), F(19, 4)] and sum(smudged) == 1
    lean = (*PATTERNS[:2], LEANING)
    other = mix(SECRETS, lean)
    assert other == (10, 4, 6, -10) and dot(PATTERNS[0], LEANING) == 2 == dot(PATTERNS[1], LEANING)
    assert [F(dot(p, other), 4) for p in lean] == [F(9, 2), F(11, 2), F(15, 2)]
    # the puzzles
    assert dot((1, 2, 3), (4, 1, -2)) == 0                                                      # 1
    assert dot(STRIP, STRIP) == 152 == 4 * (2**2 + 3**2 + 5**2)                                 # 3
    assert tuple(a - 1 for a in (3, 1, 0, 0)) == (2, 0, -1, -1) and dot((1, 1, 1, 1), (2, 0, -1, -1)) == 0  # 4
    assert F(1, 2) - F(1, 2) == 0 and F(1, 3) - F(1, 2) * F(1, 2) == F(1, 12)                    # 5: the squared error of t and 1/2
    once = tuple(round(c, 9) for c in image(POST, glass(POST, (5, 0))))
    twice = tuple(round(c, 9) for c in image(once, glass(POST, (-5, 0))))
    assert once == (5, 0) and twice == (-3, -4)                                                 # 7
    w, a, b = (1, 4), (2, 1), (4, 3)
    c = F(dot(a, b, w), dot(a, a, w))
    p = tuple(c * x for x in a)
    e = tuple(x - y for x, y in zip(b, p, strict=True))
    assert c == F(5, 2) and p == (5, F(5, 2)) and dot(a, e, w) == 0 and dot(e, e, w) == 2       # 8
    old = (F(-2, 5), F(4, 5))
    assert dot(old, old, w) == F(68, 25) and round(sqrt(F(68, 25)), 2) == 1.65 and round(sqrt(2), 2) == 1.41
    triangles = [(p, q, r) for p, q, r in product((-1, 0, 1), repeat=3) if p * p == 1 and p * q == 0 and q * q + r * r == 1]
    assert len(triangles) == 4 and all(q == 0 for _, q, _ in triangles)                         # 9
    print('ok')
