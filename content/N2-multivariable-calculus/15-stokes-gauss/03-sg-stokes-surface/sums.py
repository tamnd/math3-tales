"""The numbers of N2 15.3: four nets on one hoop, the half ball of four pieces, the bag, and the band with a half twist."""
from math import asin, cos, hypot, isclose, pi, sin, sqrt

N = 400


def water(x, y, z):
    return (z, x, y)


def drain(x, y, z):
    return (-y / (x * x + y * y), x / (x * x + y * y), 0)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def walk(field, path, n=4000):
    """The sum of the field along the path t -> path(t), t from 0 to 1."""
    total = 0
    for k in range(n):
        a, b, m = path(k / n), path((k + 1) / n), path((k + .5) / n)
        total += dot(field(*m), minus(b, a))
    return total


def through(curl, net, lo, hi, n=N):
    """The flow of a constant arrow through the piece of net (s, t) -> net(s, t), and the area of the piece."""
    (a, c), (b, d) = lo, hi
    h, k, flow, area = (b - a) / n, (d - c) / n, 0, 0
    for i in range(n):
        for j in range(n):
            s, t = a + i * h, c + j * k
            p = cross(minus(net(s + h, t + k), net(s, t)), minus(net(s, t + k), net(s + h, t)))
            flow += dot(curl, p) / 2
            area += hypot(*p) / 2
    return flow, area


def flat(s, t):
    return (s * cos(t), s * sin(t), 0)


def bell(s, t):
    return (s * cos(t), s * sin(t), 1 - s * s)


def sock(s, t):
    return (s * cos(t), s * sin(t), s * s - 1)


def half(s, t):
    """The half ball, s from 0 at the top to 1 at the hoop, by equal angles."""
    return (sin(s * pi / 2) * cos(t), sin(s * pi / 2) * sin(t), cos(s * pi / 2))


NETS = {'flat': flat, 'bell': bell, 'sock': sock, 'half': half}
AREA = {'flat': pi, 'bell': pi / 6 * (5 * sqrt(5) - 1), 'sock': pi / 6 * (5 * sqrt(5) - 1), 'half': 2 * pi}
SEAM = [-1, 1, 1, -1]                                     # from the hoop up to the top, at 0, 90, 180, 270 degrees, in quarters of pi
PIECES = [(1, SEAM[(k + 1) % 4], -SEAM[k]) for k in range(4)]   # hoop, seam up, seam down
TOGETHER = [sum(p) for p in PIECES]


def band(t, v, twist=1):
    """A strip round the upright axis: the middle line has the radius 2, v goes from -1/2 to 1/2, and it turns by half a turn."""
    a = twist * t / 2
    return ((2 + v * cos(a)) * cos(t), (2 + v * cos(a)) * sin(t), v * sin(a))


if __name__ == '__main__':
    for name, net in NETS.items():
        flow, area = through((1, 1, 1), net, (0, 0), (1, 2 * pi), 300)
        assert isclose(flow, pi, abs_tol=1e-3) and isclose(area, AREA[name], abs_tol=2e-3), name
    print({k: round(v, 2) for k, v in AREA.items()})
    assert isclose(walk(water, lambda u: half(1, 2 * pi * u)), pi, abs_tol=1e-5)
    for k in range(4):
        t = k * pi / 2
        assert isclose(walk(water, lambda u, t=t: half(1 - u, t)), SEAM[k] * pi / 4, abs_tol=1e-5)
        assert isclose(walk(water, lambda u, t=t: half(1, t + u * pi / 2)), pi / 4, abs_tol=1e-5)
        flow, _ = through((1, 1, 1), half, (0, t), (1, t + pi / 2), 200)
        assert isclose(flow, TOGETHER[k] * pi / 4, abs_tol=1e-3)
        x, y, z = half(.5, t + pi / 4)                      # the shadows: a quarter disc for each of the three directions
        assert TOGETHER[k] == (x > 0) - (x < 0) + (y > 0) - (y < 0) + 1 and z > 0
    assert TOGETHER == [3, 1, -1, 1] and sum(TOGETHER) == 4
    # the other field, (yz, xz + x, xy): on the hoop only (0, x, 0) is left, and the curl is (0, 0, 1)
    assert isclose(walk(lambda x, y, z: (y * z, x * z + x, x * y), lambda u: half(1, 2 * pi * u)), pi, abs_tol=1e-5)
    assert isclose(through((0, 0, 1), half, (0, 0), (1, 2 * pi), 300)[0], pi, abs_tol=1e-3)
    # a hoop that is bent: its height is sin(2t)/2, its shadow is the same round disc
    assert isclose(walk(lambda x, y, z: (y * z, x * z + x, x * y), lambda u: (cos(2 * pi * u), sin(2 * pi * u), sin(4 * pi * u) / 2)), pi, abs_tol=1e-5)
    # the bands round the hole: two edges without a twist, one edge with a half twist
    one = [walk(drain, lambda u, v=v: band(2 * pi * u, v, 0)) for v in (-.5, .5)]
    assert all(isclose(x, 2 * pi, abs_tol=1e-5) for x in one)
    edge = lambda u: band(4 * pi * u, .5)  # noqa: E731
    assert isclose(hypot(*minus(edge(0), edge(1))), 0, abs_tol=1e-9) and hypot(*minus(edge(0), edge(.5))) > .9
    assert isclose(walk(drain, edge, 8000), 4 * pi, abs_tol=1e-4)
    assert isclose(asin(1), pi / 2)
    print('15.3 ok')
