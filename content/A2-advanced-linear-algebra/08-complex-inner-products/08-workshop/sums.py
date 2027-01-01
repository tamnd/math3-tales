"""The numbers of the workshop of A2 Chapter 8: two hands, the ring of matches, three plates to fold, and the puzzles."""
from cmath import exp, pi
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



ONE, I, ZERO = Z(1), Z(0, 1), Z(0)
FIXED = (ONE, I)
PLACES = [ONE, I, Z(-1), Z(0, -1)]
WALKS = [(4, 1), (5, 1), (5, 2), (8, 3), (3, 1)]
P = [[Z(2), Z(1, 1), ZERO], [Z(1, -1), Z(5), Z(0, 3)], [ZERO, Z(0, -3), ONE]]
Q = [[Z(2), Z(1, 1), ZERO], [Z(1, 1), Z(5), Z(0, 3)], [ZERO, Z(0, 3), ONE]]
R = [[Z(2), Z(1, 1), ZERO], [Z(1, -1), Z(0, 5), Z(3)], [ZERO, Z(3), ONE]]
SWAP = [[ZERO, ONE], [ONE, ZERO]]
HALF_SWAP = [[Z(Fraction(a, 2), Fraction(b, 2)) for a, b in row] for row in (((1, 1), (1, -1)), ((1, -1), (1, 1)))]


def plain(u, v):
    """The old rule, without the mirror."""
    return total(a * b for a, b in zip(u, v, strict=True))


def act(a, v):
    return tuple(plain(row, v) for row in a)


def corners(n, step):
    """The walk of n matches, each turned by step of n parts of a full turn."""
    spot, out = 0j, [0j]
    for j in range(n):
        spot += exp(2j * pi * step * j / n)
        out.append(spot)
    return out


if __name__ == '__main__':
    # the play
    assert [dot(FIXED, (ONE, z)) for z in PLACES] == [Z(1, -1), Z(2), Z(1, 1), ZERO]
    assert [plain(FIXED, (ONE, z)) for z in PLACES] == [Z(1, 1), ZERO, Z(1, -1), Z(2)]
    for k in range(24):
        b = exp(2j * pi * k / 24)
        assert (abs(1 - 1j * b) < 1e-9) == (k == 18) and (abs(1 + 1j * b) < 1e-9) == (k == 6)
    # the matches
    for n, step in WALKS:
        walk = corners(n, step)
        assert abs(walk[-1]) < 1e-9 and all(abs(z) > .1 for z in walk[1:-1])
    # the plates
    assert star(P) == P and star(Q) != Q and star(R) != R and Q == [list(row) for row in zip(*Q, strict=True)]
    v = (ZERO, ONE, ZERO)
    assert act(R, v) == (Z(1, 1), Z(0, 5), Z(3)) and dot(v, act(R, v)) == Z(0, 5)
    # puzzles 1 to 5
    assert dot((Z(1, 1), Z(2), Z(0, -1)), (Z(1, 1), Z(2), Z(0, -1))) == Z(7) and dot((ONE, Z(0, -2)), (Z(2), I)) == ZERO
    assert (Z(3, -4) * Z(3, 4)).re == 25 and dot((Z(2), Z(0, -1)), (ONE, ZERO)) == Z(2) and dot((Z(2), Z(0, -1)), (ZERO, ONE)) == I
    assert star([[I, Z(2)], [ZERO, Z(1, -1)]]) == [[Z(0, -1), ZERO], [Z(2), Z(1, 1)]]
    # puzzles 6 and 7
    assert product(star(HALF_SWAP), HALF_SWAP) == [[ONE, ZERO], [ZERO, ONE]] and product(HALF_SWAP, HALF_SWAP) == SWAP
    plate, five, minus = [[ZERO, Z(1, -2)], [Z(1, 2), Z(4)]], (Z(1, -2), Z(5)), (Z(-1, 2), ONE)
    assert star(plate) == plate and act(plate, five) == times(Z(5), five) and act(plate, minus) == times(Z(-1), minus)
    assert dot(five, minus) == ZERO and Z(1, 2) * Z(-1, 2) == Z(-5)
    # puzzles 8 and 9
    rods = [times(Z(Fraction(1, 2)), tuple(PLACES[j * k % 4] for j in range(4))) for k in range(4)]
    assert [dot(f, (Z(2), ZERO, Z(2), ZERO)) for f in rods] == [Z(2), ZERO, Z(2), ZERO]
    both = [[ZERO, Z(0, -1)], [I, ZERO]]
    assert star(both) == both and product(both, both) == [[ONE, ZERO], [ZERO, ONE]]
    # the next door: eigenvectors of four machines
    a, t, old = [[Z(2), Z(1, -1)], [Z(1, 1), Z(3)]], [[ONE, I], [ZERO, Z(2)]], [[ONE, ONE], [ZERO, ONE]]
    new = [[Z(Fraction(3, 5)), Z(0, Fraction(4, 5))], [Z(0, Fraction(4, 5)), Z(Fraction(3, 5))]]
    assert act(a, (Z(-1, 1), ONE)) == (Z(-1, 1), ONE) and act(a, (Z(1, -1), Z(2))) == times(Z(4), (Z(1, -1), Z(2)))
    assert dot((Z(-1, 1), ONE), (Z(1, -1), Z(2))) == ZERO
    assert all(act(new, (ONE, s)) == times(Z(Fraction(3, 5), Fraction(4, 5) * s.re), (ONE, s)) for s in (ONE, Z(-1)))
    assert act(t, (I, ONE)) == times(Z(2), (I, ONE)) and dot((ONE, ZERO), (I, ONE)) == I
    assert act(old, (Z(3), ONE)) != (Z(3), ONE) and star(new) != new
    print('ok')
