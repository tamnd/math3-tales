"""The numbers of N2 16.7: the slip under the table, the thin triangle, the turn round the post, the ball in space."""
from math import atan2, cos, isclose, pi, sin


def along(form, a, b, n=2000):
    """Sum of a form (P, Q) on the straight way from a to b."""
    vx, vy = b[0] - a[0], b[1] - a[1]
    total = 0
    for k in range(n):
        t = (k + .5) / n
        p, q = form(a[0] + t * vx, a[1] + t * vy)
        total += (p * vx + q * vy) / n
    return total


def slip(x, y):
    return y * y, 2 * x * y


def turn(x, y):
    return -y / (x * x + y * y), x / (x * x + y * y)


QUARTERS = [pi / 2 * k for k in range(5)]
LAND = [(-2.6, -.3), (-1.2, -.95), (-1.5, -2), (.2, -1.15), (2.1, -1.7), (1.55, -.3), (3.1, .9), (1.2, 1), (.7, 2.1), (-.5, 1.05), (-2.2, 1.75), (-1.45, .35)]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


if __name__ == '__main__':
    assert isclose(along(slip, (0, 0), (2, 3)), 18, rel_tol=1e-6) and 2 * 3**2 == 18 and 9 * 2 + 12 * 3 == 54
    # slopes of xy^2, and the mill gives 0
    h = 1e-6
    for x, y in ((2, 3), (-1, .5)):
        assert isclose(((x + h) * y * y - (x - h) * y * y) / 2 / h, slip(x, y)[0], rel_tol=1e-6)
        assert isclose(x * ((y + h)**2 - (y - h)**2) / 2 / h, slip(x, y)[1], rel_tol=1e-6)
    # the triangle 0, p, q
    p, q = (2, 3), (2.1, 3)
    assert isclose(along(slip, p, q), .9, rel_tol=1e-9) and isclose(along(slip, (0, 0), q), 18.9, rel_tol=1e-6)
    # the land of Figure 1 is seen from the origin: the corners turn one way only
    assert all(cross(a, b) > 0 for a, b in zip(LAND, LAND[1:] + LAND[:1], strict=True))
    # quarters round the post
    c = [(cos(w), sin(w)) for w in QUARTERS]
    sums = [0]
    for a, b in zip(c, c[1:], strict=False):
        sums.append(sums[-1] + along(turn, a, b))
    assert all(isclose(s, w, abs_tol=1e-5) for s, w in zip(sums, QUARTERS, strict=True)) and [round(w, 2) for w in QUARTERS] == [0, 1.57, 3.14, 4.71, 6.28]
    # with the fence on the left the angle is a height
    for x, y in ((0, 2), (-1, 1), (-1, -1)):
        assert isclose(along(turn, (1, 0), (x, y)), atan2(y, x), abs_tol=1e-5)
    # 4 pi through a globe of any radius, strength 1 / r^2
    assert all(isclose(4 * pi * r * r / r**2, 4 * pi) for r in (.5, 1, 7)) and round(4 * pi, 2) == 12.57
    # the cone over a step: half of x dy - y dx
    assert isclose(.5 * (2 * 1 - 1 * -1), 1.5) and isclose(.5 * cross((2, 1), (1, 2)), 1.5)
    # questions
    assert isclose(along(lambda x, y: (2 * x + y, x), (0, 0), (2, 3)), 2 * 2 + 2 * 3)
    print('ok')
