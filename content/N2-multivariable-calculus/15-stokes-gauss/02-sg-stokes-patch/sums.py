"""The numbers of N2 15.2: the net over the hoop, its 32 meshes, its four rings, and the hoop alone."""
from math import atan2, cos, hypot, isclose, pi, sin

RINGS, RIBS = 4, 8
S = [k / RINGS for k in range(RINGS + 1)]
T = [2 * pi * k / RIBS for k in range(RIBS + 1)]


def water(x, y, z):
    return (z, x, y)


def net(s, t):
    """The net: s is the way from the middle on the map, t the angle from the east."""
    return (s * cos(t), s * sin(t), 1 - s * s)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def along(s, t):
    return (cos(t), sin(t), -2 * s)


def round_it(s, t):
    return (-s * sin(t), s * cos(t), 0)


def thread(a, b, n=4000):
    """The water along the thread that is the straight way from a to b on the map (s, t), in the middle of n parts."""
    ds, dt = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    total = 0
    for i in range(n):
        s, t = a[0] + (i + .5) * ds, a[1] + (i + .5) * dt
        v = water(*net(s, t))
        total += dot(v, along(s, t)) * ds + dot(v, round_it(s, t)) * dt
    return total


def mesh(i, j, n=2000):
    """The walk round one mesh, with the mesh on the left as seen from above."""
    a, b, c, d = (S[i], T[j]), (S[i + 1], T[j]), (S[i + 1], T[j + 1]), (S[i], T[j + 1])
    return sum(thread(u, v, n) for u, v in ((a, b), (b, c), (c, d), (d, a)))


def mesh_exact(i, j):
    """The same number from the sum of 2s²(cos t + sin t) + s over the mesh."""
    a, b = T[j], T[j + 1]
    return 2 / 3 * (S[i + 1]**3 - S[i]**3) * (sin(b) - sin(a) - cos(b) + cos(a)) + (S[i + 1]**2 - S[i]**2) / 2 * (b - a)


MESHES = [[mesh_exact(i, j) for j in range(RIBS)] for i in range(RINGS)]
RING = [sum(row) for row in MESHES]                       # in sixteenths of pi: 1, 3, 5, 7
ROUND = [pi * s * s for s in S]                            # the walk along the ring thread at s
HOOP = pi


def drain(x, y):
    return (-y / (x * x + y * y), x / (x * x + y * y))


if __name__ == '__main__':
    for i in range(RINGS):
        for j in range(RIBS):
            assert isclose(mesh(i, j), MESHES[i][j], abs_tol=1e-6)
        assert isclose(RING[i], (2 * i + 1) * pi / 16)
        assert isclose(thread((S[i + 1], 0), (S[i + 1], 2 * pi)), ROUND[i + 1], abs_tol=1e-6)
    assert isclose(sum(RING), HOOP)
    # the printed labels, two digits each, still give the printed sum
    printed = [[round(m, 2) for m in row] for row in MESHES]
    print(*printed, sep='\n')
    print(f'sum of the printed labels {sum(map(sum, printed)):.2f}, smallest {min(map(min, printed))}')
    # the square stretch of the sum at any place of the map: curl times the small piece of the net
    for s, t in ((.3, .4), (.8, 2.5), (1, 5)):
        assert isclose(dot((1, 1, 1), cross(along(s, t), round_it(s, t))), 2 * s * s * (cos(t) + sin(t)) + s)
        h = 1e-4
        q = lambda s, t: dot(water(*net(s, t)), round_it(s, t))  # noqa: E731
        p = lambda s, t: dot(water(*net(s, t)), along(s, t))  # noqa: E731
        slope = (q(s + h, t) - q(s - h, t)) / (2 * h) - (p(s, t + h) - p(s, t - h)) / (2 * h)
        assert isclose(slope, 2 * s * s * (cos(t) + sin(t)) + s, abs_tol=1e-6)
    # the hole: the curl is 0 beside it, and the walk round it is one whole turn
    n = 3600
    P = [(cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in range(n + 1)]
    turn = sum(dot(drain((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0] - a[0], b[1] - a[1])) for a, b in zip(P, P[1:], strict=False))
    assert isclose(turn, 2 * pi, abs_tol=1e-4) and hypot(1, 0) == 1 and atan2(0, 1) == 0
    print('15.2 ok')
