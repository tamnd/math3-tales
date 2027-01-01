"""The numbers of the tale "Small Machines on a Shelf": plates 3 by 2, their sums, six small ones, and machines on recipes."""
from fractions import Fraction
from itertools import product

S = ((1, 0), (2, 1), (0, 3))
T = ((0, 1), (1, 0), (1, -1))
PAIR = (1, 2)
UNITS = {(i, j): tuple(tuple(int((r, c) == (i, j)) for c in (1, 2)) for r in (1, 2, 3)) for i in (1, 2, 3) for j in (1, 2)}
WISH = (2, 5)
TURN = ((0, -1), (1, -1))


def run(plate, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in plate)


def add(*plates):
    return tuple(tuple(sum(c) for c in zip(*rows, strict=True)) for rows in zip(*plates, strict=True))


def times(c, plate):
    return tuple(tuple(c * a for a in row) for row in plate)


def compose(a, b):
    """First b, then a."""
    return tuple(zip(*(run(a, col) for col in zip(*b, strict=True)), strict=True))


def answer(v):
    """The machine with one drawer that answers 2 to (1, 0) and 5 to (0, 1)."""
    return run((WISH,), v)[0]


def read(rule, n):
    """What a machine on recipes answers to 1, x, x^2 and so on, n of them. A recipe is the list of its amounts."""
    return [rule([0] * k + [1]) for k in range(n)]


def at(x):
    return lambda f: sum(a * x**k for k, a in enumerate(f))


def slope(x):
    return lambda f: sum(k * a * x ** (k - 1) for k, a in enumerate(f) if k)


if __name__ == '__main__':
    assert run(S, PAIR) == (1, 4, 6) and run(T, PAIR) == (2, 1, -1)
    assert add(S, T) == ((1, 1), (3, 1), (1, 2)) and run(add(S, T), PAIR) == (3, 5, 5)
    box = list(product(range(-3, 4), repeat=2))
    for v in box:
        assert run(add(S, T), v) == tuple(a + b for a, b in zip(run(S, v), run(T, v), strict=True))
        assert run(times(3, S), v) == tuple(3 * a for a in run(S, v))
    assert answer((1, 1)) == 7 and answer((3, 2)) == 16
    assert all(answer((a + c, b + d)) == answer((a, b)) + answer((c, d)) for (a, b), (c, d) in product(box, repeat=2))
    # each plate from the six, in one way: on a clock with three hours all 729 mixtures are different
    assert add(*(times(S[i - 1][j - 1], e) for (i, j), e in UNITS.items())) == S
    assert [(k, S[k[0] - 1][k[1] - 1]) for k in UNITS if S[k[0] - 1][k[1] - 1]] == [((1, 1), 1), ((2, 1), 2), ((2, 2), 1), ((3, 2), 3)]
    plates = {add(*(times(c, e) for c, e in zip(cs, UNITS.values(), strict=True))) for cs in product(range(3), repeat=6)}
    assert len(plates) == 3**6
    for (i, j), e in UNITS.items():
        for k in (1, 2):
            v = tuple(int(c == k) for c in (1, 2))
            assert run(e, v) == tuple(int(r == i and k == j) for r in (1, 2, 3))
    # recipes
    assert read(at(1), 6) == [1] * 6 and read(at(0), 6) == [1, 0, 0, 0, 0, 0] and read(slope(1), 7) == [0, 1, 2, 3, 4, 5, 6]
    # question 1
    half = Fraction(1, 2)
    a, b = half * (3 + 1), half * (3 - 1)
    assert (a, b) == (2, 1) and a + b == 3 and a - b == 1
    # question 2: undone means that no two of the four pairs get the same answer
    square = list(product(product((0, 1), repeat=2), repeat=2))
    assert len(square) == 16
    good = [m for m in square if len({tuple(x % 2 for x in run(m, v)) for v in product((0, 1), repeat=2)}) == 4]
    assert len(good) == 6 and all((a * d - b * c) % 2 for (a, b), (c, d) in good)
    # question 3
    one = ((1, 0), (0, 1))
    assert compose(TURN, TURN) == ((-1, 1), (-1, 0)) and add(one, TURN, compose(TURN, TURN)) == ((0, 0), (0, 0))
    print('ok')
