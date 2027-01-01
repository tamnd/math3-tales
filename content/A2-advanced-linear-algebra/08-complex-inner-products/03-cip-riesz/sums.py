"""The numbers of A2 8.3: a gauge and the arrow behind its glass, value at 0, and the short recipes that no arrow can serve."""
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


ONE, I = Z(1), Z(0, 1)
HIDDEN, GUESS = (ONE, Z(0, -1)), (ONE, I)
ARROW = (Z(2), Z(1, 1))
TESTS = [(ONE, Z(0)), (Z(0), ONE), GUESS, ARROW]


def gauge(z):
    """The first number plus i times the second."""
    return z[0] + I * z[1]


# recipes are lists of coefficients: [4, -6] is 4 - 6x
def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += Fraction(a) * b
    return out


def value(p, x):
    return sum(Fraction(a) * Fraction(x) ** k for k, a in enumerate(p))


def area(p, a=0, b=1):
    return sum(Fraction(c) * (Fraction(b) ** (k + 1) - Fraction(a) ** (k + 1)) / (k + 1) for k, c in enumerate(p))


RECIPE = [4, -6]
PRODUCT = mul(RECIPE, [1, 1])


def power(n):
    """(1 - x) to the n."""
    out = [1]
    for _ in range(n):
        out = mul(out, [1, -1])
    return out


SHORT = {n: area(mul(power(n), power(n))) for n in (1, 4, 12)}

if __name__ == '__main__':
    assert gauge(ARROW) == Z(1, 1) == dot(HIDDEN, ARROW)
    assert [gauge(z) for z in TESTS] == [ONE, I, Z(0), Z(1, 1)] == [dot(HIDDEN, z) for z in TESTS]
    assert [dot(GUESS, z) for z in TESTS] == [ONE, Z(0, -1), Z(2), Z(3, -1)]
    # no other arrow with small entries gives the same readings
    small = [Z(a, b) for a in range(-2, 3) for b in range(-2, 3)]
    same = [(a, b) for a in small for b in small if all(dot((a, b), z) == gauge(z) for z in TESTS)]
    assert same == [HIDDEN]
    # the real gauge 2x + y: at most the root of 5 on arrows of length 1, shown with exact points of the circle
    for m in range(-20, 21):
        for n in range(1, 21):
            q = m * m + n * n
            x, y = Fraction(m * m - n * n, q), Fraction(2 * m * n, q)
            assert x * x + y * y == 1 and (2 * x + y) ** 2 <= 5
    # value at 0
    assert area(RECIPE) == 1 and area(mul(RECIPE, [0, 1])) == 0
    assert PRODUCT == [4, -2, -6] and area(PRODUCT) == 1 == value([1, 1], 0) and value(PRODUCT, Fraction(2, 3)) == 0
    assert area(PRODUCT, 0, Fraction(2, 3)) == Fraction(44, 27) and area(PRODUCT, Fraction(2, 3), 1) == Fraction(-17, 27)
    for a in range(-3, 4):
        for b in range(-3, 4):
            assert area(mul(RECIPE, [a, b])) == a
    assert area(mul(RECIPE, RECIPE)) == 4
    # the second dial counts twice
    w = [Z(1), Z(2)]
    assert all(dot((ONE, Z(0, Fraction(-1, 2))), z, w) == gauge(z) for z in TESTS)
    # short recipes with the value 1 at 0
    assert SHORT == {1: Fraction(1, 3), 4: Fraction(1, 9), 12: Fraction(1, 25)} and all(value(power(n), 0) == 1 for n in SHORT)
    # questions
    third = lambda z: Z(2) * z[0] + Z(0, -1) * z[2]
    axes = [(ONE, Z(0), Z(0)), (Z(0), ONE, Z(0)), (Z(0), Z(0), ONE)]
    assert all(dot((Z(2), Z(0), I), e) == third(e) for e in axes)
    assert all(dot(times(Z(0, -1), HIDDEN), z) == I * gauge(z) for z in TESTS) and times(Z(0, -1), HIDDEN) == (Z(0, -1), Z(-1))
    # the area from 0 to 1 is the gauge that hides the recipe 1
    assert all(area([a, b]) == area(mul([1], [a, b])) for a in range(3) for b in range(3))
    print('ok')
