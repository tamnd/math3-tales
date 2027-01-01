"""The numbers of A2 8.6: the plate 2, 1 - i over 1 + i, 3, the plate without a mirror, the quarter turn, and a machine in two parts."""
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
A = [[Z(2), Z(1, -1)], [Z(1, 1), Z(3)]]
LOW, HIGH = (Z(-1, 1), ONE), (Z(1, -1), Z(2))
TESTED = [(ONE, Z(0)), (ONE, ONE), (ONE, I), (ONE, Z(-1)), LOW, HIGH]
NOTMIRRORED = [[ONE, I], [I, ONE]]
QUARTER = [[Z(0), Z(-1)], [ONE, Z(0)]]
T = [[Z(1, 1), Z(2)], [Z(0), Z(2, -1)]]
REAL, IMAGINARY = [[ONE, ONE], [ONE, Z(2)]], [[ONE, Z(0, -1)], [I, Z(-1)]]


def act(a, v):
    return tuple(total(x * y for x, y in zip(row, v, strict=True)) for row in a)


def number(a, v):
    """What the ruler shows between v and a v."""
    return dot(v, act(a, v))


def share(a, v):
    """The same, divided by the square of the length, for a machine that is its own partner."""
    z = number(a, v)
    assert z.im == 0
    return z.re / dot(v, v).re


def poly(a):
    """Trace and determinant of a plate with two rows."""
    return a[0][0] + a[1][1], a[0][0] * a[1][1] + Z(-1) * a[0][1] * a[1][0]


if __name__ == '__main__':
    half = Fraction(1, 2)
    assert star(A) == A and poly(A) == (Z(5), Z(4)) and 1 + 4 == 5 and 1 * 4 == 4
    assert act(A, LOW) == LOW and act(A, HIGH) == times(Z(4), HIGH) == (Z(4, -4), Z(8)) and dot(LOW, HIGH) == Z(0)
    assert [number(A, v) for v in TESTED] == [Z(2), Z(7), Z(7), Z(3), Z(3), Z(24)] and [dot(v, v).re for v in TESTED] == [1, 2, 2, 2, 3, 6]
    assert [share(A, v) for v in TESTED] == [2, 7 * half, 7 * half, 3 * half, 1, 4]
    small = [Z(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    boxes = [(a, b) for a in small for b in small if (a, b) != (Z(0), Z(0))]
    assert all(1 <= share(A, v) <= 4 for v in boxes)
    # the plate with two i and no mirror
    assert star(NOTMIRRORED) != NOTMIRRORED and act(NOTMIRRORED, (ONE, ONE)) == times(Z(1, 1), (ONE, ONE))
    assert act(NOTMIRRORED, (ONE, Z(-1))) == times(Z(1, -1), (ONE, Z(-1)))
    # the quarter turn: 0 for all real arrows, and not for (1, i)
    assert all(number(QUARTER, (Z(a), Z(b))) == Z(0) for a in range(-3, 4) for b in range(-3, 4)) and number(QUARTER, (ONE, I)) == Z(0, -2)
    # four numbers <x, Tx> give <u, Tw>
    for u in boxes[::7]:
        for w in boxes[::5]:
            acc, power = Z(0), ONE
            for _ in range(4):
                x = tuple(power * a + b for a, b in zip(u, w, strict=True))
                acc, power = acc + power * number(T, x), power * I
            assert acc * Z(Fraction(1, 4)) == dot(u, act(T, w))
    # the partner gives the mirror image of the same number
    assert all(number(star(T), v) == number(T, v).conj() for v in boxes)
    # the two parts
    assert star(REAL) == REAL and star(IMAGINARY) == IMAGINARY
    for j in range(2):
        for k in range(2):
            t, s = T[j][k], star(T)[j][k]
            assert (t + s) * Z(half) == REAL[j][k] and (t + Z(-1) * s) * Z(0, -half) == IMAGINARY[j][k] and REAL[j][k] + I * IMAGINARY[j][k] == t
    assert all(number(T, v).re == number(REAL, v).re and number(T, v).im == number(IMAGINARY, v).re for v in boxes)
    assert poly(REAL) == (Z(3), ONE) and poly(IMAGINARY) == (Z(0), Z(-2))
    low, high = (3 - 5 ** .5) / 2, (3 + 5 ** .5) / 2
    assert abs(low + high - 3) < 1e-12 and abs(low * high - 1) < 1e-12 and round(low, 2) == .38 and round(high, 2) == 2.62 and round(2 ** .5, 2) == 1.41
    # a question
    q = [[ONE, Z(0, -2)], [Z(0, 2), ONE]]
    assert star(q) == q and act(q, (ONE, I)) == times(Z(3), (ONE, I)) and act(q, (ONE, Z(0, -1))) == times(Z(-1), (ONE, Z(0, -1)))
    print('ok')
