"""The numbers of A2 5.6: two porters who change hats, on the fractions and on two clocks."""
from fractions import Fraction
from itertools import product

SWAP = [[0, 1], [1, 0]]
FORGET = [[1, 0], [0, 0]]
SHEAR = [[1, 1], [0, 1]]
TURN = [[0, -1], [1, 0]]
D = [[2, 0, 0], [0, 2, 0], [0, 0, 3]]
J = [[2, 1, 0], [0, 2, 0], [0, 0, 3]]
PUSH, SAME, OTHER = (5, 1), (3, 3), (2, -2)


def go(a, v, clock=0):
    out = tuple(sum(p * q for p, q in zip(row, v, strict=True)) for row in a)
    return tuple(u % clock for u in out) if clock else out


def mul(a, b, clock=0):
    cols = [go(a, c, clock) for c in zip(*b, strict=True)]
    return [list(r) for r in zip(*cols, strict=True)]


def less(a, c, clock=0):
    out = [[u - c * (i == j) for j, u in enumerate(row)] for i, row in enumerate(a)]
    return [[u % clock for u in row] for row in out] if clock else out


def silent(a, roots, clock=0):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for c in roots:
        out = mul(out, less(a, c, clock), clock)
    return not any(any(row) for row in out)


def shares(v):
    """The part of v that the swap keeps, and the part whose sign it turns."""
    w = go(SWAP, v)
    return tuple(tuple(Fraction(p + s * q, 2) for p, q in zip(v, w, strict=True)) for s in (1, -1))


def kept(a, clock):
    """The pushes other than 0 that stay on their line, with the number of their beat."""
    return {v: c for v in product(range(clock), repeat=2) if any(v) for c in range(clock) if go(a, v, clock) == tuple(c * u % clock for u in v)}


def value(p, x, clock):
    return sum(k * x ** i for i, k in enumerate(p)) % clock


if __name__ == '__main__':
    assert go(SWAP, PUSH) == (1, 5) and shares(PUSH) == (SAME, OTHER)
    assert shares((4, 0)) == ((2, 2), (2, -2)) and shares((0, 2)) == ((1, 1), (-1, 1))
    for v in product(range(-4, 5), repeat=2):
        p, q = shares(v)
        assert go(SWAP, p) == p and go(SWAP, q) == tuple(-u for u in q) and tuple(a + b for a, b in zip(p, q, strict=True)) == v
    # the table of machines: what silences each of them, and that nothing shorter does
    assert silent(SWAP, [1, -1]) and not silent(SWAP, [1]) and not silent(SWAP, [-1])
    assert silent(FORGET, [0, 1]) and not silent(FORGET, [0]) and not silent(FORGET, [1])
    assert silent(SHEAR, [1, 1]) and not silent(SHEAR, [1])
    assert silent(D, [2, 3]) and not silent(J, [2, 3]) and silent(J, [2, 2, 3])
    # the clock with two hours
    assert kept(SWAP, 2) == {(1, 1): 1} and silent(SWAP, [1, 1], 2) and not silent(SWAP, [1], 2)
    assert tuple(u % 2 for u in PUSH) == (1, 1) and (-1) % 2 == 1
    assert [[u % 2 for u in row] for row in TURN] == SWAP
    # the quarter turn: no line over the real numbers, two over the complex ones and on five hours
    assert go(TURN, (1, -1j)) == (1j, 1) and 1j * -1j == 1
    assert go(TURN, (1, 1j)) == (-1j, 1) and -1j * 1j == 1
    assert go(TURN, (1, 3), 5) == (2, 1) and kept(TURN, 5)[(1, 3)] == 2 and kept(TURN, 5)[(1, 2)] == 3
    assert len(kept(TURN, 5)) == 8 and [x for x in range(5) if value((1, 0, 1), x, 5) == 0] == [2, 3]
    assert [x for x in range(3) if value((1, 0, 1), x, 3) == 0] == [] and kept(TURN, 3) == {}
    # the questions
    assert go([[0, 1], [4, 0]], (1, 2)) == (2, 4) and go([[0, 1], [4, 0]], (1, -2)) == (-2, 4)
    assert silent([[0, 1], [4, 0]], [2, -2])
    assert kept(SWAP, 3) == {(1, 1): 1, (2, 2): 1, (1, 2): 2, (2, 1): 2}
    print('ok')
