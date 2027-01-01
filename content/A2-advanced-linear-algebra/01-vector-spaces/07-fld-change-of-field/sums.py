"""The numbers of the tale "One Dial for Them, Two for Us": turning numbers as pairs, a tower of fields, and the field with four members."""
from fractions import Fraction
from itertools import product

Z = (3, 2)
FACTOR = (1, 1)
FOUR = {(0, 0): '0', (1, 0): '1', (0, 1): 'w', (1, 1): 'w + 1'}


def times(a, b):
    """The product of two turning numbers, each as (right, up)."""
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def mirror(a):
    return a[0], -a[1]


def plate(a):
    """The day plate of 'times a': its columns are the answers to 1 and to i."""
    return tuple(zip(times(a, (1, 0)), times(a, (0, 1)), strict=True))


def run(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def four(a, b, ww=(1, 1)):
    """The product in the field with four members: (c, d) is c + dw, and w w = w + 1, on the clock with two hours."""
    c, d, e, f = *a, *b
    return (c * e + d * f * ww[0]) % 2, (c * f + d * e + d * f * ww[1]) % 2


def tower(a, b):
    """The product of two numbers with the amounts of 1, √2, √3, √6."""
    out = [0] * 4
    for (i, x), (j, y) in product(enumerate(a), enumerate(b)):
        both = i & j
        out[i ^ j] += x * y * (2 if both & 1 else 1) * (3 if both & 2 else 1)
    return tuple(out)


if __name__ == '__main__':
    box = list(product(range(-3, 4), repeat=2))
    i = (0, 1)
    assert times(i, i) == (-1, 0) and times(Z, (1, 0)) == Z
    assert plate(FACTOR) == ((1, -1), (1, 1)) and times(FACTOR, i) == (-1, 1)
    for a, v in product(box, repeat=2):
        assert plate(a) == ((a[0], -a[1]), (a[1], a[0])) and run(plate(a), v) == times(a, v)
        # the mirror keeps sums and products of two turning numbers
        assert mirror((a[0] + v[0], a[1] + v[1])) == (mirror(a)[0] + mirror(v)[0], mirror(a)[1] + mirror(v)[1])
    assert mirror(times(i, Z)) == (-2, -3) and times(i, mirror(Z)) == (2, 3)
    assert mirror(times(i, (1, 0))) == (0, -1) and times(i, mirror((1, 0))) == (0, 1)
    # the question 2
    assert plate((2, -3)) == ((2, 3), (-3, 2)) and run(plate((2, -3)), (1, 1)) == (5, -1) == times((2, -3), (1, 1))
    # the tower: √2 √3 = √6, and no number a + b√2 has the square 3 (a search beside the proof)
    assert tower((0, 1, 0, 0), (0, 0, 1, 0)) == (0, 0, 0, 1) and tower((0, 0, 0, 1), (0, 0, 0, 1)) == (6, 0, 0, 0)
    some = {Fraction(p, q) for p in range(-12, 13) for q in range(1, 13)}
    assert not any(a * a + 2 * b * b == 3 and a * b == 0 for a, b in product(some, repeat=2))
    # the field with four
    members = list(FOUR)
    plus = lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)  # noqa: E731
    for a, b, c in product(members, repeat=3):
        assert four(a, b) == four(b, a) and four(four(a, b), c) == four(a, four(b, c)) and four(a, plus(b, c)) == plus(four(a, b), four(a, c))
    w = (0, 1)
    assert four(w, w) == (1, 1) and four(w, (1, 1)) == (1, 0)
    assert all(any(four(a, b) == (1, 0) for b in members) for a in members if any(a))
    # each other choice of w w gives a product 0 of two members that are not 0
    assert four(w, w, (0, 0)) == four(w, (1, 1), w) == four((1, 1), (1, 1), (1, 0)) == (0, 0)
    assert all(any(four(a, b)) for a in members for b in members if any(a) and any(b))
    # dimensions
    powers = {p**n for p in (2, 3, 5, 7) for n in range(1, 5)}
    assert [q for q in range(2, 11) if q not in powers] == [6, 10]
    assert 8 not in {4**n for n in range(1, 5)}
    print('ok')
