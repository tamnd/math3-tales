"""The numbers of A2 8.2: the plane, the rest at a right angle, four lengths, and coordinates with two rods."""
from fractions import Fraction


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


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


ONE, I, HALF = Z(1), Z(0, 1), Fraction(1, 2)
A1, A2 = (ONE, I, Z(0)), (Z(0), ONE, ONE)
FACTOR = Z(0, -HALF)
CURL = times(FACTOR, A1)
REST = add(A2, times(Z(-1), CURL))
WRONG = add(A2, times(Z(0, -HALF), A1))
# the rods without their factor 1 over the root of 2, and the root of 6
ROD1, ROD2 = (ONE, I), (ONE, Z(0, -1))
Q2 = (I, ONE, Z(2))
BOX = (Z(3), ONE)
POWERS = [Z(1), I, Z(-1), Z(0, -1)]


def size2(z):
    return z.re ** 2 + z.im ** 2


FOUR = [size2(p * ONE + I) for p in POWERS]

if __name__ == '__main__':
    assert dot(A1, A2) == Z(0, -1) and dot(A1, A1) == Z(2) and dot(A2, A2) == Z(2)
    assert FACTOR * dot(A1, A1) == dot(A1, A2)
    assert CURL == (Z(0, -HALF), Z(HALF), Z(0)) and REST == (Z(0, HALF), Z(HALF), ONE) and times(Z(2), REST) == Q2
    assert dot(A1, Q2) == Z(0) and dot(A1, REST) == Z(0) and add(CURL, REST) == A2
    # the wrong order: the factor is <a2, a1> / <a1, a1> = i/2
    assert dot(A2, A1) == I and WRONG == (Z(0, -HALF), Z(Fraction(3, 2)), ONE) and dot(A1, WRONG) == Z(0, -2)
    # the squares of the three lengths
    assert dot(CURL, CURL) == Z(HALF) and dot(REST, REST) == Z(Fraction(3, 2)) and dot(Q2, Q2) == Z(6)
    # Cauchy and Schwarz here, and on all small arrows
    assert size2(dot(A1, A2)) == 1 and dot(A1, A1).re * dot(A2, A2).re == 4
    small = [Z(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    for a in small:
        for b in small:
            for u in ((ONE, I), (Z(1, 1), Z(2, -1))):
                v = (a, b)
                assert size2(dot(u, v)) <= dot(u, u).re * dot(v, v).re
                assert dot(add(u, v), add(u, v)).re == dot(u, u).re + 2 * dot(u, v).re + dot(v, v).re
                back = total(p * dot(add(times(p, u), v), add(times(p, u), v)) for p in POWERS)
                assert back == Z(4) * dot(u, v)
    # the three columns of polarization
    assert total(POWERS) == Z(0) and [p * p.conj() for p in POWERS] == [ONE] * 4 and [p * p for p in POWERS] == [ONE, Z(-1), ONE, Z(-1)]
    # the trap: 1 and i
    assert size2(ONE + I) == 2 and ONE.conj() * I == I and FOUR == [2, 4, 2, 0]
    assert total(p * Z(q) for p, q in zip(POWERS, FOUR, strict=True)) == Z(0, 4)
    # coordinates of (3, 1): the products with the rods, without the factor 1 over the root of 2
    c, d = dot(ROD1, BOX), dot(ROD2, BOX)
    assert (c, d) == (Z(3, -1), Z(3, 1)) and dot(ROD1, ROD2) == Z(0) and dot(ROD1, ROD1) == Z(2) == dot(ROD2, ROD2)
    assert times(Z(HALF), add(times(c, ROD1), times(d, ROD2))) == BOX
    assert size2(c) / 2 == 5 == size2(d) / 2 and dot(BOX, BOX) == Z(10)
    # the nearest point to (0, 0, 1) in the plane of the two rods in three dials
    top = (Z(0), Z(0), ONE)
    assert dot(A1, top) == Z(0) and dot(Q2, top) == Z(2)
    foot = times(Z(Fraction(1, 3)), Q2)
    gap = add(top, times(Z(-1), foot))
    assert foot == (Z(0, Fraction(1, 3)), Z(Fraction(1, 3)), Z(Fraction(2, 3))) and dot(gap, gap) == Z(Fraction(1, 3)) and dot(foot, foot) == Z(Fraction(2, 3))
    assert dot(A1, gap) == Z(0) == dot(Q2, gap)
    # questions
    w = (ONE, ONE)
    assert dot((ONE, I), w) == Z(1, -1) and add(w, times(Z(-HALF, HALF), (ONE, I))) == (Z(HALF, HALF), Z(HALF, -HALF))
    assert dot(ROD1, (ONE, Z(0))) == ONE == dot(ROD2, (ONE, Z(0)))
    print('ok')
