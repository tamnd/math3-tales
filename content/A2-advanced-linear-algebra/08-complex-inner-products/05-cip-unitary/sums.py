"""The numbers of A2 8.5: the machine from the letter, the plate 3 4i over 4i 3 divided by 5, and dials 5 to 8 of Number Eight."""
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
FIFTH = Fraction(1, 5)
U = [[Z(3 * FIFTH), Z(0, 4 * FIFTH)], [Z(0, 4 * FIFTH), Z(3 * FIFTH)]]
LETTER = [[ONE, ONE], [Z(0), ONE]]
PLAIN = [[Z(3 * FIFTH), Z(4 * FIFTH)], [Z(4 * FIFTH), Z(3 * FIFTH)]]
TESTED = [(ONE, Z(0)), (Z(0), ONE), (ONE, ONE), (Z(2), I)]
EYE = [[ONE, Z(0)], [Z(0), ONE]]
QUARTER = [[Z(0), Z(-1)], [ONE, Z(0)]]
THIRD = [[Z(0), Z(-1)], [ONE, Z(-1)]]


def act(a, v):
    return tuple(total(x * y for x, y in zip(row, v, strict=True)) for row in a)


def square(v):
    """The square of the length."""
    z = dot(v, v)
    assert z.im == 0
    return z.re


def column(a, k):
    return tuple(row[k] for row in a)


SQUARES = {'before': [square(v) for v in TESTED], 'letter': [square(act(LETTER, v)) for v in TESTED], 'U': [square(act(U, v)) for v in TESTED]}
VALUES = [Z(3 * FIFTH, 4 * FIFTH), Z(3 * FIFTH, -4 * FIFTH)]


def beats(a, v, n):
    """The squares of the length during n beats."""
    out = [square(v)]
    for _ in range(n):
        v = act(a, v)
        out.append(square(v))
    return out


if __name__ == '__main__':
    assert SQUARES == {'before': [1, 1, 2, 5], 'letter': [1, 2, 5, 6], 'U': [1, 1, 2, 5]}
    assert act(U, (Z(2), I)) == (Z(2 * FIFTH), Z(0, 11 * FIFTH)) and Fraction(4 + 121, 25) == 5
    for a, good in ((U, True), (LETTER, False), (PLAIN, False), (QUARTER, True), (THIRD, False)):
        c, d = column(a, 0), column(a, 1)
        assert (square(c) == square(d) == 1 and dot(c, d) == Z(0)) == good == (product(star(a), a) == EYE)
    assert dot(column(U, 0), column(U, 1)) == Z(0) and dot(column(PLAIN, 0), column(PLAIN, 1)) == Z(Fraction(24, 25))
    assert square(column(PLAIN, 0)) == 1 == square(column(PLAIN, 1))
    assert dot(column(LETTER, 0), column(LETTER, 1)) == ONE and square(column(LETTER, 1)) == 2
    assert act(PLAIN, (ONE, ONE)) == (Z(7 * FIFTH), Z(7 * FIFTH)) and square(act(PLAIN, (ONE, ONE))) == Fraction(98, 25)
    small = [Z(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    boxes = [(a, b) for a in small for b in small]
    c, d = column(LETTER, 0), column(LETTER, 1)
    for a, b in boxes:
        cross = a.conj() * b * dot(c, d)
        assert square(act(LETTER, (a, b))) == square((a,)) * square(c) + 2 * cross.re + square((b,)) * square(d)
        assert square(act(U, (a, b))) == square((a, b))
        for q in ((ONE, Z(2, 1)), (I, Z(-1, 1))):
            assert dot(act(U, (a, b)), act(U, q)) == dot((a, b), q)
    # the partner takes the machine back
    assert star(U) == [[Z(3 * FIFTH), Z(0, -4 * FIFTH)], [Z(0, -4 * FIFTH), Z(3 * FIFTH)]] and act(star(U), act(U, (Z(2), I))) == (Z(2), I)
    # arrows that only get a factor
    assert act(U, (ONE, ONE)) == times(VALUES[0], (ONE, ONE)) and act(U, (ONE, Z(-1))) == times(VALUES[1], (ONE, Z(-1)))
    assert dot((ONE, ONE), (ONE, Z(-1))) == Z(0) and all((z * z.conj()) == ONE for z in VALUES)
    assert act(QUARTER, (ONE, Z(0, -1))) == times(I, (ONE, Z(0, -1))) and act(QUARTER, (ONE, I)) == times(Z(0, -1), (ONE, I))
    assert dot((ONE, Z(0, -1)), (ONE, I)) == Z(0)
    # the other copy without i, and the new rods: P is the plate of plus and minus signs over the root of 2
    minus = [[Z(3 * FIFTH), Z(-4 * FIFTH)], [Z(4 * FIFTH), Z(3 * FIFTH)]]
    assert product(star(minus), minus) == EYE
    signs, half = [[ONE, ONE], [ONE, Z(-1)]], Z(Fraction(1, 2))
    assert [times(half, r) for r in product(star(signs), product(U, signs))] == [(VALUES[0], Z(0)), (Z(0), VALUES[1])]
    for w, v in ((TESTED[2], TESTED[3]), (TESTED[3], (I, ONE))):
        for a in (EYE, U):
            x, y = act(a, w), act(a, v)
            four = [p * Z(square(tuple(p * m + n for m, n in zip(x, y, strict=True)))) for p in (ONE, I, Z(-1), Z(0, -1))]
            assert total(four) == Z(4) * dot(w, v)
    # Number Eight, dials 5 to 8
    assert act(THIRD, (ONE, ONE)) == (Z(-1), Z(0)) and act(THIRD, (Z(-1), Z(0))) == (Z(0), Z(-1)) and act(THIRD, (Z(0), Z(-1))) == (ONE, ONE)
    assert beats(QUARTER, (ONE, ONE), 3) == [2, 2, 2, 2] and beats(THIRD, (ONE, ONE), 3) == [2, 1, 1, 2]
    assert product(THIRD, product(THIRD, THIRD)) == EYE and square(column(THIRD, 1)) == 2
    # questions
    q1 = [[ONE, I], [I, ONE]]
    assert square(column(q1, 0)) == 2 == square(column(q1, 1)) and dot(column(q1, 0), column(q1, 1)) == Z(0)
    turn = [[I, Z(0)], [Z(0), Z(-1)]]
    assert product(star(turn), turn) == EYE
    print('ok')
