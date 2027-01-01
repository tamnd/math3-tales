"""The numbers of A2 8.7: the noise 1, 2, 3, 4 in four rods that turn, the ring, and the saw with its sines."""
from cmath import exp
from fractions import Fraction
from math import log2, pi, sin


class Z:
    """A complex number as a pair of fractions."""

    def __init__(self, re=0, im=0):
        self.re, self.im = Fraction(re), Fraction(im)

    def __add__(self, o):
        return Z(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Z(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        return (self.re, self.im) == (o.re, o.im)

    def __hash__(self):
        return hash((self.re, self.im))

    def __repr__(self):
        return f'{self.re}{self.im:+}i'

    def conj(self):
        return Z(self.re, -self.im)


def total(terms):
    out = Z()
    for t in terms:
        out = out + t
    return out


def dot(u, v, weights=None):
    """The ruler: the left entry is conjugated."""
    weights = weights or [Z(1)] * len(u)
    return total(w * a.conj() * b for w, a, b in zip(weights, u, v, strict=True))


def times(c, u):
    return tuple(c * a for a in u)


def product(a, b):
    return [[total(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def star(a):
    return [[a[i][j].conj() for i in range(len(a))] for j in range(len(a[0]))]



ONE, I, HALF = Z(1), Z(0, 1), Z(Fraction(1, 2))
POWERS = [ONE, I, Z(-1), Z(0, -1)]
NOISE = tuple(Z(k) for k in (1, 2, 3, 4))
TURNS = [tuple(POWERS[j * k % 4] for j in range(4)) for k in range(4)]
RODS = [times(HALF, w) for w in TURNS]
PARTS = [dot(f, NOISE) for f in RODS]


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def built(which):
    """The noise made of some of its parts."""
    out = (Z(0),) * 4
    for k in which:
        out = add(out, times(PARTS[k], RODS[k]))
    return out


def square(v):
    return dot(v, v).re


def ring(n, step):
    """The corners of the walk 1 + q + q^2 + ..., where q is step of n parts of a full turn."""
    spot, out = 0j, [0j]
    for j in range(n):
        spot += exp(2j * pi * step * j / n)
        out.append(spot)
    return out


def saw(x, n):
    """The sum of the first n sines."""
    return sum(sin(k * x) / k for k in range(1, n + 1))


def squares(n):
    """The squares of the parts of the saw up to k = n, for k and -k together."""
    return sum(1 / (2 * k * k) for k in range(1, n + 1))


if __name__ == '__main__':
    assert [dot(w, NOISE) for w in TURNS] == [Z(10), Z(-2, 2), Z(-2), Z(-2, -2)] and PARTS == [Z(5), Z(-1, 1), Z(-1), Z(-1, -1)]
    assert all(dot(RODS[j], RODS[k]) == Z(int(j == k)) for j in range(4) for k in range(4))
    assert [(z.conj() * z).re for z in PARTS] == [25, 2, 1, 2] and square(NOISE) == 30 == 25 + 2 + 1 + 2
    assert built(range(4)) == NOISE and built((1, 3)) == (Z(-1), Z(-1), ONE, ONE) and built((0,)) == (Z(Fraction(5, 2)),) * 4
    less = built((0, 1, 3))
    assert less == (Z(Fraction(3, 2)),) * 2 + (Z(Fraction(7, 2)),) * 2 and square(add(NOISE, times(Z(-1), less))) == 1
    assert PARTS[3] == PARTS[1].conj()
    # the plate that takes the noise apart, its rows are the mirrored rods
    plate = [[z.conj() for z in f] for f in RODS]
    eye = [[Z(int(j == k)) for k in range(4)] for j in range(4)]
    assert product(star(plate), plate) == eye
    assert all(abs(ring(n, k)[-1]) < 1e-9 for n in range(2, 13) for k in range(1, n))
    # each stroke moves one place ahead, and a rod only gets a factor
    assert all(w[1:] + w[:1] == times(POWERS[k], w) for k, w in enumerate(TURNS))
    # questions
    assert [dot(f, (ONE,) * 4) for f in RODS] == [Z(2), Z(0), Z(0), Z(0)] and [dot(f, (ONE, Z(0), Z(0), Z(0))) for f in RODS] == [HALF] * 4
    # the saw: its parts by a sum with many points, the overshoot, and the squares
    n = 20000
    for k in (1, 2, 5):
        c = sum(exp(-1j * k * (j + .5) * 2 * pi / n) * (pi - (j + .5) * 2 * pi / n) / 2 for j in range(n)) / n
        assert abs(c + .5j / k) < 1e-6
    assert all(.089 < max(saw(x * pi / 4000, m) - (pi - x * pi / 4000) / 2 for x in range(1, 2000)) / pi < .09 for m in (10, 40, 80))
    assert [round(squares(m), 4) for m in (1, 2, 3, 10)] == [.5, .625, .6806, .7749] and squares(5000) < pi ** 2 / 12 < squares(5000) + .0002
    assert round(pi ** 2 / 12, 4) == .8225
    # the heights on Figure 5, and the peak above the saw
    high, at = max((saw(x * pi / 2000, 10), x * pi / 2000) for x in range(1, 2000))
    assert (round(high, 2), round((pi - at) / 2, 2), round(pi / 2, 2)) == (1.71, 1.43, 1.57)
    assert all(round(max(saw(x * pi / 4000, m) - (pi - x * pi / 4000) / 2 for x in range(1, 2000)), 2) == .28 for m in (10, 40, 80))
    assert 1024 ** 2 == 1048576 and 1024 * log2(1024) == 10240
    print('ok')
