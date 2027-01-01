"""The numbers of N2 5.6: one hat with three names, fields between rings and rays, a balloon, and slopes in two languages."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin, sqrt

HAT = (-1, sqrt(3))
TURNS = {'keeper': 2 * pi / 3, 'neighbour': -4 * pi / 3}
TWELFTH = pi / 6
SPOT, EAST, NORTH = (3, 4), 10, 5
R = 5
COS, SIN = F(3, 5), F(4, 5)
OUT = COS * EAST + SIN * NORTH
ROUND = -4 * EAST + 3 * NORTH
BALLOON = dict(rho=10, phi=pi / 6)


def place(r, turn):
    return r * cos(turn), r * sin(turn)


def field(a, b, turn=TWELFTH):
    """The area between the rings a and b and two rays."""
    return (b * b - a * a) * turn / 2


def ball(rho, phi, turn):
    """The place with the distance rho, the turn phi from straight up and the turn in the plane."""
    return rho * sin(phi) * cos(turn), rho * sin(phi) * sin(turn), rho * cos(phi)


def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def slopes(f, at, h=1e-5):
    """The Jacobian matrix of f, from small steps."""
    cols = []
    for k in range(len(at)):
        a, b = list(at), list(at)
        a[k] += h
        b[k] -= h
        u, v = f(*a), f(*b)
        cols.append([(p - q) / (2 * h) for p, q in zip(u, v, strict=True)])
    return [list(row) for row in zip(*cols, strict=True)]


def model(x, y):
    return x ** 3 - 3 * x * y * y


if __name__ == '__main__':
    for w in (*TURNS.values(), 2 * pi / 3 + 2 * pi):
        assert all(isclose(a, b) for a, b in zip(place(2, w), HAT, strict=True))
    assert round(sqrt(3), 2) == 1.73 and isclose(hypot(*HAT), 2) and round(2 * pi, 2) == 6.28 and round(2 * pi / 3, 2) == 2.09
    # the fields: exact area = middle distance times the two steps
    assert round(TWELFTH, 2) == .52
    for a, area in ((0, .26), (1, .79), (3, 1.83)):
        assert round(field(a, a + 1), 2) == area and isclose(field(a, a + 1), (a + .5) * 1 * TWELFTH)
    assert isclose(field(3, 4) / field(0, 1), 7)
    m = slopes(place, (2, 2 * pi / 3))
    want = [[-1 / 2, -sqrt(3)], [sqrt(3) / 2, -1]]
    assert all(isclose(m[i][j], want[i][j], abs_tol=1e-6) for i in range(2) for j in range(2))
    assert isclose(.5 + 1.5, 2) and isclose(want[0][0] * want[1][1] - want[0][1] * want[1][0], 2)
    # the field as a difference of two sectors, and the matrix at (3, 4)
    assert F(4 * 4 - 3 * 3, 2) == F(7, 2) == F(3 + 4, 2) * (4 - 3)
    assert (-R * SIN, R * COS) == (-4, 3)
    # the balloon
    rho, phi = BALLOON['rho'], BALLOON['phi']
    assert isclose(rho * sin(phi), 5) and round(rho * cos(phi), 2) == 8.66
    from math import atan2
    b = ball(rho, phi, atan2(4, 3))
    assert isclose(b[0], 3) and isclose(b[1], 4)
    sides = (F(1, 10), F(10, 100), F(5, 100))
    assert [100 * s for s in sides] == [10, 10, 5] and sides[0] * sides[1] * sides[2] * 10 ** 6 == 500
    d, e = .05, .005
    exact = ((rho + d) ** 3 - (rho - d) ** 3) / 3 * (cos(phi - e) - cos(phi + e)) * .01 * 10 ** 6
    assert abs(exact - 500) < .1
    det = det3(slopes(ball, (rho, phi, .7)))
    assert isclose(det, rho ** 2 * sin(phi), rel_tol=1e-6) and isclose(rho ** 2 * sin(phi), 50)
    # the slopes in two languages
    assert SPOT[0] ** 2 + SPOT[1] ** 2 == R * R and (OUT, ROUND, F(ROUND, R)) == (10, -25, -5)
    assert OUT ** 2 + F(ROUND, R) ** 2 == 125 == EAST ** 2 + NORTH ** 2 and round(sqrt(125), 1) == 11.2
    assert (OUT * COS + 5 * SIN, OUT * SIN - 5 * COS) == (10, 5)
    at = slopes(lambda r, w: (EAST * place(r, w)[0] + NORTH * place(r, w)[1],), (R, atan2(4, 3)))[0]
    assert isclose(at[0], 10, rel_tol=1e-6) and isclose(at[1], -25, rel_tol=1e-6)
    # the model of 5.5 in the new language
    for k in range(40):
        r, w = .3 + k / 9, k * .7
        x, y = place(r, w)
        assert isclose(model(x, y), r ** 3 * cos(3 * w), abs_tol=1e-9)
        assert isclose(hypot(3 * x * x - 3 * y * y, -6 * x * y), 3 * r * r)
    assert hypot(9, 12) == 15 == 3 * 5 and 3 * 9 == 27 and 3 * 36 == 108
    # think about it
    assert isclose(hypot(1, 1), sqrt(2)) and field(4, 5, .1) - .45 < 1e-12
    assert (F(4, 5) * 2 + F(3, 5) * 1, -3 * 2 + 4 * 1) == (F(11, 5), -2) and F(11, 5) ** 2 + F(2, 5) ** 2 == 5
    print('ok')
