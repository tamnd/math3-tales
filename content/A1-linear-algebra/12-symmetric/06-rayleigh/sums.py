"""Check the numbers of A1 12.6: the plate from the fire, the reading along and across a spoke, and the Jacobi turn."""
from fractions import Fraction as F
from math import atan2, cos, degrees, hypot, isclose, pi, radians, sin, sqrt

S = [[F(8, 10), F(1, 10)], [F(1, 10), F(8, 10)]]


def app(M, v):
    return [sum(a * b for a, b in zip(r, v, strict=True)) for r in M]


def R(M, v):
    w = app(M, v)
    return sum(a * b for a, b in zip(v, w, strict=True)) / sum(a * a for a in v)


def eig(a, b, d):
    r = sqrt(((a - d) / 2) ** 2 + b * b)
    return (a + d) / 2 + r, (a + d) / 2 - r


# the first mark, ten fingers to the right, ends 8 along and 1 to the side; the seventh mark does the same upwards
assert app(S, [10, 0]) == [8, 1] and app(S, [0, 10]) == [1, 8]
along, side = [], []
for k in range(24):
    t = radians(15 * k)
    x, y = app([[.8, .1], [.1, .8]], [10 * cos(t), 10 * sin(t)])
    along.append(x * cos(t) + y * sin(t)); side.append(-x * sin(t) + y * cos(t))
    assert isclose(along[-1], 8 + sin(2 * t)) and isclose(side[-1], cos(2 * t), abs_tol=1e-12)
# what Oliver reads, in fingers and tenths, for the first thirteen marks
assert [round(a, 1) for a in along[:13]] == [8.0, 8.5, 8.9, 9.0, 8.9, 8.5, 8.0, 7.5, 7.1, 7.0, 7.1, 7.5, 8.0]
assert along[:12] == along[:12] and all(isclose(along[k], along[k + 12]) for k in range(12))
# the sideways part goes through nought at the fourth and the tenth mark only (counted from one)
assert [k + 1 for k in range(12) if abs(side[k]) < 1e-9] == [4, 10] and side[2] > 0 > side[4]
# where the ruler with tenths says 9.0: from 36 to 54 degrees, which is about three fingers of the rim
nine = [d / 10 for d in range(0, 900) if round(8 + sin(2 * radians(d / 10)), 1) == 9.0]
assert 35.5 < nine[0] < 36.1 and 53.9 < nine[-1] < 54.5 and 3 < 10 * radians(nine[-1] - nine[0]) < 3.3
# the two roads
assert app(S, [1, 1]) == [F(9, 10), F(9, 10)] and app(S, [1, -1]) == [F(7, 10), F(-7, 10)] and eig(8, 1, 8) == (9, 7)
# table of the errors: 15, 5 and 1 degrees off
assert [round(8 + cos(2 * radians(d)), 4) for d in (15, 5, 1)] == [8.8660, 8.9848, 8.9994]
assert [round(sin(2 * radians(d)), 3) for d in (15, 5, 1)] == [.5, .174, .035]
# the plate for the next time: seven along the strong road and nine across, and the fire makes 6.3 both ways
assert F(9, 10) * 7 == F(7, 10) * 9 == F(63, 10)
# puzzle 1
A = [[3, 1], [1, 3]]
assert [R(A, v) for v in ([1, 0], [1, 1], [1, -1], [2, 1])] == [3, 4, 2, 3.8] and eig(3, 1, 3) == (4, 2)
# puzzle 2: between 2 and 7, the number 5 with weights 3/5 and 2/5
assert F(3, 5) * 7 + F(2, 5) * 2 == 5
# puzzle 3, the Jacobi turn: sum 3, squares 17, tan 2t = 4/3, road (2, 1)
assert app([[3, 2], [2, 0]], [2, 1]) == [8, 4] and app([[3, 2], [2, 0]], [-1, 2]) == [1, -2] and 9 + 0 + 2 * 4 == 16 + 1 and 4 - 1 == 3
assert isclose(2 * atan2(1, 2), atan2(4, 3)) and round(degrees(atan2(1, 2)), 1) == 26.6
c, s = 2 / sqrt(5), 1 / sqrt(5)
assert isclose(c * (3 * -s + 2 * c) + s * (2 * -s), 0, abs_tol=1e-12)
# puzzle 4: 9 along and 6 across needs 6 along and 9 across, and the fire makes 5.4
assert F(9, 10) * 6 == F(6, 10) * 9 == F(54, 10)
# the turn in the plate: 45 degrees, tan 2t is without bound because 8 = 8, and the square sum 64+64+1+1 = 81+49
assert 64 + 64 + 1 + 1 == 81 + 49
# the play: three plates (long, short, road in degrees); the next plate is off by about 2 (long - short) sin(error)
for lo, sh, d in ((9, 7, 45), (9.5, 7.5, 20), (9, 8, 125)):
    m, r = (lo + sh) / 2, (lo - sh) / 2
    best = max(range(0, 180, 5), key=lambda u, m=m, r=r, d=d: m + r * cos(2 * radians(u - d)))
    assert best == d
    assert round(m + r * cos(2 * radians(5)), 1) == round(lo, 1)      # five degrees off: the ruler does not see it
    # press the next plate short along the chosen road, then fire it, and compare its longest and shortest half
    for e in (0, 5, 10, 15):
        t = radians(d + e)
        def fire(u, lo=lo, sh=sh, d=d, t=t):
            x, y = cos(u), sin(u)
            p, q = sh * (x * cos(t) + y * sin(t)), lo * (-x * sin(t) + y * cos(t))
            x, y = p * cos(t) - q * sin(t), p * sin(t) + q * cos(t)
            g = radians(d)
            p, q = lo / 10 * (x * cos(g) + y * sin(g)), sh / 10 * (-x * sin(g) + y * cos(g))
            return hypot(p, q)
        L = [fire(pi * k / 1800) for k in range(1800)]
        if e == 0: assert max(L) - min(L) < 1e-9
        else: assert max(L) - min(L) > .1
