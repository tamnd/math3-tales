"""The numbers of A2 8.1: the old rule, the ruler that conjugates the left entry, and the plate that is turned over."""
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


def old(u):
    """The rule for real numbers: square and add."""
    return total(a * a for a in u)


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


ONE, I = Z(1), Z(0, 1)
BOX, LONGER = (ONE, I), (ONE, Z(0, 2))
U, V = (Z(1, 1), Z(1, 2)), (Z(3), Z(1, -1))
PLATE = [[Z(1), I], [Z(2, -1), Z(3)]]

if __name__ == '__main__':
    assert I * I == Z(-1)
    # the reminder: 2 + i
    z = Z(2, 1)
    assert z.conj() * z == Z(5) and z.re ** 2 + z.im ** 2 == 5
    # the old rule and the new one
    assert old((Z(3), Z(4))) == Z(25) and old(BOX) == Z(0) and old(LONGER) == Z(-3)
    assert dot(BOX, BOX) == Z(2) and dot(LONGER, LONGER) == Z(5) and dot((Z(3), Z(4)), (Z(3), Z(4))) == Z(25)
    # the two orders, with the parts of the table
    assert [a.conj() * b for a, b in zip(U, V, strict=True)] == [Z(3, -3), Z(-1, -3)] and dot(U, V) == Z(2, -6)
    assert [b.conj() * a for a, b in zip(U, V, strict=True)] == [Z(3, 3), Z(-1, 3)] and dot(V, U) == Z(2, 6)
    assert dot(U, U) == Z(7) and dot(V, V) == Z(11)
    # a turn on the right goes through, a turn on the left comes out as its mirror image
    assert dot(U, times(I, V)) == Z(6, 2) == I * dot(U, V)
    assert dot(times(I, U), V) == Z(-6, -2) == I.conj() * dot(U, V)
    # the box and its quarter turn
    turned = times(I, BOX)
    assert turned == (I, Z(-1)) and dot(BOX, turned) == Z(0, 2)
    assert sum(a.re * b.re + a.im * b.im for a, b in zip(BOX, turned, strict=True)) == 0
    # the mirror image of a product is the product of the mirror images
    for p in (Z(2, 1), Z(-3, 4), Z(0, 5)):
        for q in (Z(1, -2), Z(7), Z(-1, -1)):
            assert (p * q).conj() == p.conj() * q.conj() and (p.conj() * q).re == p.re * q.re + p.im * q.im
    # the average of x from 0 to 1, by the middle of each of 100 strips
    assert sum(Fraction(2 * k + 1, 200) for k in range(100)) / 100 == Fraction(1, 2)
    # weights: 3 and 5 are a ruler, 1 and -1 are not, 1 and i are not
    w = [Z(3), Z(5)]
    assert dot(BOX, BOX, w) == Z(8) and dot(V, U, w) == dot(U, V, w).conj()
    assert dot((Z(0), ONE), (Z(0), ONE), [ONE, Z(-1)]) == Z(-1) and dot((Z(0), ONE), (Z(0), ONE), [ONE, I]) == I
    # the plate that is turned over
    assert star(PLATE) == [[Z(1), Z(2, 1)], [Z(0, -1), Z(3)]] and star(star(PLATE)) == PLATE
    assert product(star([[a] for a in U]), [[b] for b in V]) == [[Z(2, -6)]]
    # the three rules on all small arrows with entries from -1, 0, 1 in both parts
    small = [Z(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    boxes = [(a, b) for a in small for b in small]
    for p in boxes:
        q = dot(p, p)
        assert q.im == 0 and (q.re > 0) == (p != (Z(), Z()))
        assert dot(p, U) == dot(U, p).conj()
        assert dot(U, tuple(a + b for a, b in zip(p, V, strict=True))) == dot(U, p) + dot(U, V)
    # question 1 to 3
    assert dot((Z(2), Z(1, -1)), (Z(2), Z(1, -1))) == Z(6) and old((Z(2), Z(1, -1))) == Z(4, -2)
    assert dot((ONE, I), (I, ONE)) == Z(0) and dot((ONE, I), (ONE, I)) == Z(2) and dot((ONE, I), (ONE, Z(0, -1))) == Z(0)
    print('ok')
