"""The numbers of N2 15.5: the light of a candle through globes, a cube and a snow cat, and the second field in the shell."""
from math import isclose, pi, sqrt

GLOBES = [(r, 4 * r * r, 1 / (r * r)) for r in (1, 2, 3, 10)]      # radius, area in units of pi, strength


def light(x, y, z):
    """The light of a candle at the middle: straight away from it, strength 1/r^2."""
    r = sqrt(x * x + y * y + z * z)
    return (x / r**3, y / r**3, z / r**3)


def second(x, y, z):
    """Straight away from the middle, strength r^3."""
    q = x * x + y * y + z * z
    return (q * x, q * y, q * z)


def div(field, p, h=1e-4):
    total = 0
    for i in range(3):
        a, b = list(p), list(p)
        a[i] += h
        b[i] -= h
        total += (field(*a)[i] - field(*b)[i]) / (2 * h)
    return total


def out_of_cube(field, middle, half, n=200):
    """The flux of the field out of a cube, wall by wall."""
    h, walls = 2 * half / n, []
    steps = [-half + (k + .5) * h for k in range(n)]
    for i in range(3):
        for sign in (1, -1):
            total = 0
            for s in steps:
                for t in steps:
                    p = [s, t]
                    p.insert(i, sign * half)
                    total += sign * field(*(a + b for a, b in zip(p, middle, strict=True)))[i]
            walls.append(total * h * h)
    return walls


STICK = [-2, -1, 1, 2]                                     # the four ends of the snow on the middle stick
ENDS = [x**3 * s for x, s in zip(STICK, (-1, 1, -1, 1), strict=True)]

if __name__ == '__main__':
    assert all(isclose(area * strength, 4) for _, area, strength in GLOBES)
    for p in ((1, 0, 0), (.7, -1.1, .4), (1.5, .3, 1)):
        q = sum(c * c for c in p)
        assert abs(div(light, p)) < 1e-6 and isclose(div(second, p), 5 * q, rel_tol=1e-6)
    walls = out_of_cube(light, (0, 0, 0), 1)
    assert all(isclose(w, 4 * pi / 6, rel_tol=1e-3) for w in walls)
    print('one wall', round(walls[0], 2), 'middle', light(1, 0, 0)[0], 'corner', round(light(1, 1, 1)[0], 2))
    assert isclose(sum(out_of_cube(light, (.5, .2, -.3), 1)), 4 * pi, rel_tol=2e-3)     # the candle is not in the middle
    assert abs(sum(out_of_cube(light, (3, 0, 0), 1))) < 1e-3                          # the candle stands outside
    # the second field in the shell
    assert ENDS == [8, -1, -1, 8] and sum(ENDS) == 14 == (-1 + 8) + (8 - 1)
    outer, inner = 8 * 16, -1 * 4                          # in units of pi
    n = 1000
    inside = sum(5 * r * r * 4 * r * r for r in (1 + (k + .5) / n for k in range(n))) / n
    assert outer + inner == 124 and isclose(inside, 124, rel_tol=1e-5) and 4 * (2**5 - 1) == 124
    # think about it: two candles, one of them in the hollow; a shell between 1 and 3 in the field (x, y, z)
    assert 3 * (4 * 27 - 4) / 3 == 3 * 4 * 27 / 3 - 4 == 104
    print('15.5 ok')
