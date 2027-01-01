"""The numbers of A2 8.4: a machine on the right of the ruler, its partner on the left, and what never comes out."""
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


ONE, I = Z(1), Z(0, 1)
T = [[ONE, I], [Z(0), Z(2)]]
W, V = (I, ONE), (ONE, ONE)


def act(a, v):
    return tuple(total(x * y for x, y in zip(row, v, strict=True)) for row in a)


def turned(a):
    """Turned over, without the mirror."""
    return [list(col) for col in zip(*a, strict=True)]


CASES = {'T on the right': dot(W, act(T, V)), 'T on the left': dot(act(T, W), V), 'turned over': dot(act(turned(T), W), V),
             'turned and mirrored': dot(act(star(T), W), V)}

# a machine with one direction, and a second machine for the rule of the order
FLAT = [[ONE, I], [I, Z(-1)]]
SECOND = [[ONE, Z(0)], [Z(1, 1), I]]
REAL = [[2, 4], [1, 2]]

# Number Eight
EIGHT = [[0] * 8 for _ in range(8)]
for row, col, entry in ((1, 2, 1), (2, 3, 1), (5, 6, -1), (6, 5, 1), (7, 8, -1), (8, 7, 1), (8, 8, -1)):
    EIGHT[row - 1][col - 1] = entry


def real(a, v):
    return [sum(x * y for x, y in zip(row, v, strict=True)) for row in a]


if __name__ == '__main__':
    assert act(T, V) == (Z(1, 1), Z(2)) and act(T, W) == (Z(0, 2), Z(2)) and act(turned(T), W) == (I, ONE)
    assert star(T) == [[ONE, Z(0)], [Z(0, -1), Z(2)]] and act(star(T), W) == (I, Z(3))
    assert list(CASES.values()) == [Z(3, -1), Z(2, -2), Z(1, -1), Z(3, -1)]
    rods = [(ONE, Z(0)), (Z(0), ONE)]
    for j in range(2):
        for k in range(2):
            assert dot(rods[j], act(T, rods[k])) == T[j][k] and dot(act(star(T), rods[j]), rods[k]) == star(T)[k][j].conj()
    small = [Z(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    boxes = [(a, b) for a in small for b in small]
    for p in boxes:
        for q in ((ONE, Z(2, 1)), (Z(0, 1), Z(-1, 1))):
            assert dot(p, act(T, q)) == dot(act(star(T), p), q)
            assert dot(p, act(SECOND, act(T, q))) == dot(act(star(T), act(star(SECOND), p)), q)
            assert dot(p, act([times(I, r) for r in T], q)) == dot(times(Z(0, -1), act(star(T), p)), q)
    assert star(product(SECOND, T)) == product(star(T), star(SECOND)) != product(star(SECOND), star(T)) and star(star(T)) == T
    # the ruler that counts the second dial twice, and the machine e2 -> e1, e1 -> 0
    w, shift, half = [ONE, Z(2)], [[Z(0), ONE], [Z(0), Z(0)]], [[Z(0), Z(0)], [Z(Fraction(1, 2)), Z(0)]]
    assert all(dot(p, act(shift, q), w) == dot(act(half, p), q, w) for p in boxes for q in rods)
    assert dot((ONE, Z(0)), act(shift, (Z(0), ONE)), w) == ONE and dot(act(star(shift), (ONE, Z(0))), (Z(0), ONE), w) == Z(2)
    # what never comes out
    for q in boxes:
        c = q[0] + I * q[1]
        assert act(FLAT, q) == (c, I * c) and dot((ONE, Z(0, -1)), act(FLAT, q)) == Z(0)
        assert (act(star(FLAT), q) == (Z(0), Z(0))) == (q[0] == I * q[1])
    assert star(FLAT) == [[ONE, Z(0, -1)], [Z(0, -1), Z(-1)]] and act(star(FLAT), (ONE, Z(0, -1))) == (Z(0), Z(0))
    assert dot((ONE, Z(0, -1)), (Z(2), Z(0, 2))) == Z(0) and act(FLAT, (Z(2), Z(0))) == (Z(2), Z(0, 2)) and dot((ONE, Z(0, -1)), (ONE, Z(0))) == ONE
    assert [dot((ONE, Z(0, -1)), b) for b in ((Z(2), Z(0, 2)), (ONE, Z(0)), (ONE, ONE), (I, Z(-1)))] == [Z(0), ONE, Z(1, 1), Z(0)]
    assert act(FLAT, (I, Z(0))) == (I, Z(-1))
    assert real(REAL, [1, 1]) == [6, 3] and real(turned(REAL), [1, -2]) == [0, 0]
    # Number Eight and its partner
    back = turned(EIGHT)
    unit = [[int(i == j) for i in range(8)] for j in range(8)]
    assert real(EIGHT, [1] * 8) == [1, 1, 0, 0, -1, 1, -1, 0]
    assert real(back, unit[0]) == unit[1] and real(back, unit[1]) == unit[2] and real(back, unit[2]) == [0] * 8 == real(back, unit[3])
    assert real(EIGHT, unit[2]) == unit[1] and real(EIGHT, unit[1]) == unit[0] and real(EIGHT, unit[0]) == [0] * 8
    assert all(real(EIGHT, u)[2] == 0 == real(EIGHT, u)[3] for u in unit)
    # the door: T and then its partner
    assert act(star(T), act(T, (ONE, Z(0)))) == (ONE, Z(0, -1))
    # question 1 and 3
    q1 = [[Z(2), I], [ONE, Z(1, -1)]]
    assert star(q1) == [[Z(2), ONE], [Z(0, -1), Z(1, 1)]]
    print('ok')
