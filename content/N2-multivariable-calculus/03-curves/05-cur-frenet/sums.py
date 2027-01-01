"""The numbers of N2 3.5: the sticks on the flat path and on the stairs, the circles of their tips, the account, and the walk with closed eyes."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin, sqrt

R, C = 4, 3  # the tower: metres from the middle, metres up for the angle 1
W = hypot(R, C)  # metres of stairs for the angle 1


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def plus(*pairs):
    """The sum of number times vector."""
    return tuple(sum(k * v[i] for k, v in pairs) for i in range(3))


def stairs(s, r=R, c=C):
    """The place after s metres of stairs."""
    w = hypot(r, c)
    return r * cos(s / w), r * sin(s / w), c * s / w


def sticks(s, r=R, c=C):
    """The first, the second and the third stick after s metres of stairs."""
    w = hypot(r, c)
    a = s / w
    first, second = (-r * sin(a) / w, r * cos(a) / w, c / w), (-cos(a), -sin(a), 0)
    return first, second, cross(first, second)


def bend(r, c):
    return F(r, r * r + c * c)


def twist(r, c):
    return F(c, r * r + c * c)


def blind(bends, twists, metres, step=.01, place=(R, 0, 0), frame=None):
    """Walk with closed eyes: only the two numbers at each metre and the table of changes. All places on the way."""
    t, n, b = frame or sticks(0)
    places = [place]
    for k in range(round(metres / step)):
        s = (k + .5) * step
        k1, t1 = bends(s), twists(s)
        # the change is taken in the middle of the step, and then the sticks are made square and of length 1 again
        half = [plus((1, v), (step / 2, d)) for v, d in zip((t, n, b), ((plus((k1, n))), plus((-k1, t), (t1, b)), plus((-t1, n))), strict=True)]
        place = plus((1, place), (step, half[0]))
        t, n = plus((1, t), (step * k1, half[1])), plus((1, n), (-step * k1, half[0]), (step * t1, half[2]))
        t = plus((1 / sqrt(dot(t, t)), t))
        n = plus((1, n), (-dot(n, t), t))
        n = plus((1 / sqrt(dot(n, n)), n))
        b = cross(t, n)
        places.append(place)
    return places


ROUND = 2 * pi * W
FIRST, SECOND, THIRD = sticks(0)
ONE = plus((1, FIRST), (.16, SECOND)), plus((1, SECOND), (-.16, FIRST), (.12, THIRD)), plus((1, THIRD), (-.12, SECOND))

if __name__ == '__main__':
    near = lambda a, b, e=1e-9: all(isclose(x, y, abs_tol=e) for x, y in zip(a, b, strict=True))
    assert W == 5 and bend(4, 3) == F(4, 25) and twist(4, 3) == F(3, 25)
    assert 1 / .16 == 6.25 and round(2 * pi * 6.25, 1) == 39.3 and round(ROUND, 1) == 31.4
    # the three sticks at each quarter of a round
    assert near(sticks(0)[0], (0, .8, .6)) and near(sticks(0)[1], (-1, 0, 0)) and near(sticks(0)[2], (0, -.6, .8))
    q = ROUND / 4
    assert near(sticks(q)[0], (-.8, 0, .6)) and near(sticks(q)[1], (0, -1, 0)) and near(sticks(q)[2], (.6, 0, .8))
    assert near(sticks(2 * q)[0], (0, -.8, .6)) and near(sticks(2 * q)[1], (1, 0, 0)) and near(sticks(2 * q)[2], (0, .6, .8))
    assert [round(stairs(k * q)[2], 1) for k in range(5)] == [0, 4.7, 9.4, 14.1, 18.8]
    # the tips go round circles of radius 0.8, 1 and 0.6 in one round of stairs
    assert [round(2 * pi * r / ROUND, 2) for r in (.8, 1, .6)] == [.16, .2, .12] and isclose(hypot(.16, .12), .2)
    h = 1e-5
    for s in (0, 3, 11.7):
        t, n, b = sticks(s)
        d = [plus((1 / (2 * h), u), (-1 / (2 * h), v)) for u, v in zip(sticks(s + h), sticks(s - h), strict=True)]
        assert near(d[0], plus((.16, n)), 1e-6) and near(d[1], plus((-.16, t), (.12, b)), 1e-6) and near(d[2], plus((-.12, n)), 1e-6)
    # one metre with the table, and the true sticks
    assert near(ONE[0], (-.16, .8, .6)) and near(ONE[1], (-1, -.2, 0)) and near(ONE[2], (.12, -.6, .8))
    true = [tuple(round(v, 2) for v in u) for u in sticks(1)]
    print(true)
    assert true == [(-.16, .78, .6), (-.98, -.2, 0), (.12, -.59, .8)]
    # with closed eyes: with both numbers one arrives above the start, with the bend alone one goes round a flat circle
    both = blind(lambda s: .16, lambda s: .12, ROUND)[-1]
    print(both)
    assert near(both, (4, 0, 6 * pi), .01)
    flat = blind(lambda s: .16, lambda s: 0, 2 * pi * 6.25, frame=((0, 1, 0), (-1, 0, 0), (0, 0, 1)))
    assert near(flat[-1], flat[0], .02) and max(abs(p[2]) for p in flat) == 0 and isclose(min(p[0] for p in flat), 4 - 12.5, abs_tol=.01)
    # the steps exactly as the tale tells them: change all sticks by the table, and go one centimetre along the first stick
    place, (t, n, b) = (R, 0, 0), sticks(0)
    for _ in range(3142):
        t, n, b = plus((1, t), (.0016, n)), plus((1, n), (-.0016, t), (.0012, b)), plus((1, b), (-.0012, n))
        place = plus((1, place), (.01, t))
    print(place)
    assert [round(v, 2) + 0 for v in place] == [4.03, 0, 18.85]
    # the other way round the tower: a screw with a minus
    t, n, b = sticks(0, 4, -3)
    d = plus((1 / (2 * h), sticks(h, 4, -3)[2]), (-1 / (2 * h), sticks(-h, 4, -3)[2]))
    assert near(d, plus((.12, n)), 1e-6)
    # questions: radius 1 with 1 up, a stretched spring, and the sticks of the flat bend y = x^2 at x = 1/2
    assert bend(1, 1) == F(1, 2) == twist(1, 1)
    assert near(sticks(0, 1, 1)[2], (0, -sqrt(.5), sqrt(.5)))
    assert near(cross((sqrt(.5), sqrt(.5), 0), (-sqrt(.5), sqrt(.5), 0)), (0, 0, 1)) and cross((1, 0, 0), (0, -1, 0)) == (0, 0, -1)
    assert [float(bend(4, c)) for c in (0, 4)] == [.25, .125] and twist(4, 0) == 0
    print('ok')
