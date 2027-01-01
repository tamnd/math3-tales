"""Numbers of N2 8.7: Newton's steps for two rules on a floor, and the map of three goals."""
from fractions import Fraction as Q
from math import cos, hypot, isclose, pi, sin, sqrt

GOAL = ((sqrt(6) + sqrt(2)) / 2, (sqrt(6) - sqrt(2)) / 2)
THREE = [(1, 0), (-.5, sqrt(3) / 2), (-.5, -sqrt(3) / 2)]


def rules(x, y, c=4):
    return x * x + y * y - c, x * y - 1


def table(x, y):
    return (2 * x, 2 * y), (y, x)


def solve(t, r):
    """The step (s, k) with t (s, k) = r, or None."""
    (a, b), (c, d) = t
    det = a * d - b * c
    return None if det == 0 else ((r[0] * d - b * r[1]) / det, (a * r[1] - r[0] * c) / det)


def step(x, y, c=4, fixed=None):
    f = rules(x, y, c)
    s = solve(fixed or table(x, y), (-f[0], -f[1]))
    return None if s is None else (x + s[0], y + s[1])


def walk(x, y, n=12, c=4, fixed=None):
    out = [(x, y)]
    for _ in range(n):
        q = step(*out[-1], c, fixed)
        if q is None:
            break
        out.append(q)
    return out


def off(q, goal=GOAL):
    return hypot(q[0] - goal[0], q[1] - goal[1])


def cubic(x, y):
    """One step for x^3 - 3 x y^2 = 1, 3 x^2 y - y^3 = 0."""
    a, b = 3 * x * x - 3 * y * y, 6 * x * y
    if a == b == 0:
        return None
    s = solve(((a, -b), (b, a)), (1 - x ** 3 + 3 * x * y * y, y ** 3 - 3 * x * x * y))
    return None if s is None else (x + s[0], y + s[1])


def goal(x, y, n=80):
    """Which of the three goals is reached from (x, y), or None."""
    q = (x, y)
    for _ in range(n):
        for i, g in enumerate(THREE):
            if off(q, g) < 1e-9:
                return i
        q = cubic(*q)
        if q is None or off(q) > 1e9:
            return None
    return None


if __name__ == '__main__':
    assert all(abs(v) < 1e-12 for v in rules(*GOAL)) and [round(v, 4) for v in GOAL] == [1.9319, .5176]
    assert isclose(GOAL[0], 2 * cos(pi / 12)) and isclose(GOAL[1], 2 * sin(pi / 12))
    w = walk(Q(2), Q(1), 2)
    assert w == [(2, 1), (2, Q(1, 2)), (Q(29, 15), Q(31, 60))]
    assert rules(2, 1) == (1, 1) and rules(Q(2), Q(1, 2)) == (Q(1, 4), 0)
    f = walk(2., 1., 5)
    e = [1000 * off(q) for q in f]
    assert [round(v, 1) for v in e[:3]] == [487.2, 70.4, 1.8] and .00145 < e[3] < .00155 and .9e-9 < e[4] < 1.3e-9
    assert round(1000 * off(f[3], f[2]), 1) == 1.8 and abs(1000 * off(f[3], f[2]) - e[2]) < .002
    g = walk(2., 1., 8, 4, table(2, 1))
    assert [round(1000 * off(q), 1) for q in g[:5]] == [487.2, 70.4, 28.4, 11.0, 4.6]
    assert all(.38 < off(g[i + 1]) / off(g[i]) < .43 for i in range(1, 7))
    assert abs(off(f[4]) / off(f[3]) ** 2 - .5) < .001
    for x, y in f[:3]:
        n = step(x, y)
        d = (GOAL[0] - x, GOAL[1] - y)
        t = table(x, y)
        u = (n[0] - GOAL[0], n[1] - GOAL[1])
        assert isclose(t[0][0] * u[0] + t[0][1] * u[1], d[0] ** 2 + d[1] ** 2, abs_tol=1e-12)
        assert isclose(t[1][0] * u[0] + t[1][1] * u[1], d[0] * d[1], abs_tol=1e-12)
    # the half: a mistake d becomes about d^2 / (2 v sqrt 2) * sqrt 2 = d^2 / 2
    assert isclose(2 / (2 * (GOAL[0] - GOAL[1])) / sqrt(2), .5)
    assert step(Q(1), Q(0)) == (Q(5, 2), 1) and [round(float(v), 3) for v in walk(Q(1), Q(0), 2)[2]] == [2.012, .595]
    assert off(walk(1., 0., 8)[-1]) < 1e-9 and off(walk(.2, 1.2, 8)[-1], GOAL[::-1]) < 1e-9
    assert step(1, 1) is None and rules(1, 1) == (-2, 0)
    far = walk(1., .9, 7)
    assert [round(v, 1) for v in far[1]] == [6.3, -3.8] and off(far[6]) > 1e-4 > off(far[7])
    # sum and difference: each goes its own way
    for a in ((.2, 1.2), (1., .9), (-2., .3)):
        b = step(*a)
        u, v = a[0] + a[1], a[0] - a[1]
        assert isclose(b[0] + b[1], (u + 6 / u) / 2) and isclose(b[0] - b[1], (v + 2 / v) / 2)
    # on the floor the nearest goal is reached
    four = [GOAL, GOAL[::-1], (-GOAL[0], -GOAL[1]), (-GOAL[1], -GOAL[0])]
    for i in range(-14, 15):
        for j in range(-14, 15):
            x, y = i * .21 + .01, j * .21 + .003
            e = walk(x, y, 40)[-1]
            assert off(e, four[min(range(4), key=lambda k: off((x, y), four[k]))]) < 1e-9
    # the rules that only touch: the mistake is halved
    h = [off(q, (1, 1)) for q in walk(2., 1., 10, 2)]
    assert [round(v, 3) for v in h[:5]] == [1, .373, .177, .088, .044]
    assert all(abs(h[i + 1] / h[i] - .5) < .01 for i in range(2, 10))
    # three goals: the start (0.3, 0.5) is nearest to A and goes to C
    assert all(isclose(x ** 3 - 3 * x * y * y, 1) and abs(3 * x * x * y - y ** 3) < 1e-12 for x, y in THREE)
    way = [(.3, .5)]
    for _ in range(4):
        way.append(cubic(*way[-1]))
    assert [tuple(round(v, 2) for v in q) for q in way] == [(.3, .5), (-.26, -.53), (-.75, -1.11), (-.57, -.91), (-.51, -.87)]
    near = [off(way[0], g) for g in THREE]
    assert near[0] < near[1] < near[2] and goal(*way[0]) == 2
    # a second way: z goes to z - (z^3 - 1) / (3 z^2)
    z = complex(.3, .5)
    for q in way[1:]:
        z -= (z ** 3 - 1) / (3 * z * z)
        assert isclose(z.real, q[0]) and isclose(z.imag, q[1])
    print('sums of N2 8.7 are right')
