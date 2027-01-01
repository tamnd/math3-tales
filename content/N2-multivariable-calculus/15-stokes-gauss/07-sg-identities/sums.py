"""The numbers of N2 15.7: a walk on the hill x^2 y, a cube in a field of turnings, the way back to a hill, and a recipe for a field with a given curl."""
from math import cos, isclose, pi, sin

CORNERS = [(1, 1), (2, 1), (2, 2), (1, 2)]                 # against the clock
H = 1e-4


def hill(x, y):
    return x * x * y


def arrow(x, y):
    return 2 * x * y, x * x


HEIGHTS = [hill(*p) for p in CORNERS]
RISES = [b - a for a, b in zip(HEIGHTS, HEIGHTS[1:] + HEIGHTS[:1], strict=True)]


def along(field, points, n=400):
    """The sum of a field along straight pieces, with the middle of each small step."""
    total = 0
    for p, q in zip(points, points[1:], strict=False):
        step = [(b - a) / n for a, b in zip(p, q, strict=True)]
        for k in range(n):
            total += sum(f * s for f, s in zip(field(*[a + (k + .5) * s for a, s in zip(p, step, strict=True)]), step, strict=True))
    return total


def slope(f, p, i, j):
    """The partial derivative of the coordinate i of f in the direction j at p."""
    up, down = list(p), list(p)
    up[j] += H
    down[j] -= H
    return (f(*up)[i] - f(*down)[i]) / (2 * H)


def curl(f, p):
    return tuple(slope(f, p, k, j) - slope(f, p, j, k) for j, k in ((1, 2), (2, 0), (0, 1)))


def flow(x, y, z):
    return 0, x * y * z, 0


def turning(x, y, z):
    """The curl of flow, by hand."""
    return -x * y, 0, y * z


def recipe(x, y, z):
    """A field with the curl (y, z, x)."""
    return z * z / 2 - x * y, -y * z, 0


if __name__ == '__main__':
    assert HEIGHTS == [1, 4, 8, 2] and RISES == [3, 4, -6, -1] and sum(RISES) == 0
    sides = [along(arrow, [p, q]) for p, q in zip(CORNERS, CORNERS[1:] + CORNERS[:1], strict=True)]
    assert all(isclose(a, b, abs_tol=1e-4) for a, b in zip(sides, RISES, strict=True))      # the wind along each side is the rise
    places = [(.3, -.7, 1.2), (1, 2, 3), (-1.5, .4, .9)]
    for p in places:
        assert all(abs(a - b) < 1e-6 for a, b in zip(curl(flow, p), turning(*p), strict=True))
        assert abs(sum(slope(turning, p, i, i) for i in range(3))) < 1e-6
        assert all(abs(a - b) < 1e-6 for a, b in zip(curl(recipe, p), (p[1], p[2], p[0]), strict=True))
        for same in (lambda x, y, z: (-y / 2, x / 2, 0), lambda x, y, z: (-y, 0, 0), lambda x, y, z: (0, x, 0)):
            assert all(abs(a - b) < 1e-6 for a, b in zip(curl(same, p), (0, 0, 1), strict=True))
        x, y, z = p                                        # (-y, 0, 0) minus the turning plate is the arrow of -xy/2
        assert (-y + y / 2, 0 - x / 2) == (-y / 2, -x / 2)
    # the cube from 0 to 1 in the field (-xy, 0, yz): east wall and top, the others give nothing
    n = 200
    mid = [(k + .5) / n for k in range(n)]
    east, top = sum(-y for y in mid) / n, sum(mid) / n
    assert isclose(east, -.5) and isclose(top, .5)
    # the round sums of flow round the six walls, outwards: they agree with the flux, and they fall out together
    e, t = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), (1, 0, 0)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), (0, 0, 1)]
    assert isclose(along(flow, e), -.5, abs_tol=1e-9) and isclose(along(flow, t), .5, abs_tol=1e-9)
    assert 6 * 4 == 2 * 12
    # round the pole
    ring = [(cos(2 * pi * k / 360), sin(2 * pi * k / 360)) for k in range(361)]
    assert isclose(along(lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y)), ring, 20), 2 * pi, rel_tol=1e-6)
    # a hill built by walking straight from (0, 0): for the wind (2xy, x^2) it is x^2 y again
    assert isclose(along(arrow, [(0, 0), (2, 1)], 4000), 4, rel_tol=1e-6)
    print('15.7 ok')
