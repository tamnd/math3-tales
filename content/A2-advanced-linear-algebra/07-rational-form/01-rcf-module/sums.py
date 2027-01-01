"""The numbers of A2 7.1: a recipe times an arrow. A recipe is the list of its coefficients, the constant first."""
from itertools import product

TURN = ((0, -1), (1, 0))  # the quarter turn to the left
SPREAD = ((2, 0), (0, 3))  # dial 1 times 2, dial 2 times 3
RIGHT = ((0, 1), (-1, 0))  # the quarter turn after the two dials were swapped
SWAP = ((0, 1), (1, 0))


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def mul(m, n):
    return tuple(zip(*(use(m, c) for c in zip(*n, strict=True)), strict=True))


def times(p, v, m):
    """The recipe p times the arrow v on the machine m: copies of the beats, added up."""
    total = (0,) * len(v)
    for c in p:
        total = tuple(t + c * a for t, a in zip(total, v, strict=True))
        v = use(m, v)
    return total


def recipe_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for (i, a), (j, b) in product(enumerate(p), enumerate(q)):
        out[i + j] += a * b
    return tuple(out)


def rest(p, q):
    """The remainder of p after division by q, whose leading coefficient is 1."""
    p = list(p)
    while len(p) >= len(q):
        c = p[-1]
        for k in range(1, len(q) + 1):
            p[-k] -= c * q[-k]
        p.pop()
    return tuple(p)


SLIPS = {'3': (3,), 'x': (0, 1), 'x^2': (0, 0, 1), '1+x': (1, 1), '3+2x': (3, 2)}
LONG = (0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1)  # x^10 + 3x
KILL_TURN, KILL_SPREAD = (1, 0, 1), (6, -5, 1)

if __name__ == '__main__':
    assert [times(p, (1, 0), TURN) for p in SLIPS.values()] == [(3, 0), (0, 1), (-1, 0), (1, 1), (3, 2)]
    # two slips one after the other, and one slip with the product
    assert times((1, 1), (1, 0), TURN) == (1, 1) and times((1, 1), (1, 1), TURN) == (0, 2)
    assert recipe_mul((1, 1), (1, 1)) == (1, 2, 1) and times((1, 2, 1), (1, 0), TURN) == (0, 2)
    small = list(product(range(-2, 3), repeat=2))
    for p, q, v, m in product(small, small, small, (TURN, SPREAD)):
        assert times(recipe_mul(p, q), v, m) == times(p, times(q, v, m), m)
        assert times(tuple(a + b for a, b in zip(p, q, strict=True)), v, m) == tuple(a + b for a, b in zip(times(p, v, m), times(q, v, m), strict=True))
    # the empty box
    assert times((0, 0, 1), (3, 2), TURN) == (-3, -2) and times(KILL_TURN, (3, 2), TURN) == (0, 0)
    assert all(times(KILL_TURN, v, TURN) == (0, 0) for v in small)
    # no shorter recipe empties each box, and none but 0 with degree 1 or less empties the box of (1, 0)
    assert all(times(p, (1, 0), TURN) != (0, 0) for p in small if p != (0, 0))
    # long slips
    assert rest(LONG, KILL_TURN) == (-1, 3) and times(LONG, (1, 0), TURN) == (-1, 3)
    # the other machine
    assert times((3, 2), (1, 1), TURN) == (1, 5) and times((3, 2), (1, 1), SPREAD) == (7, 9) == (3 + 2 * 2, 3 + 2 * 3)
    assert recipe_mul((-2, 1), (-3, 1)) == KILL_SPREAD and all(times(KILL_SPREAD, v, SPREAD) == (0, 0) for v in small)
    assert all(times((-2, 1), (a, b), SPREAD) == (0, b) for a, b in small)
    # a quarter turn keeps no line: v and x times v are at right angles and equally long
    assert all(a * -b + b * a == 0 and a * a + b * b == (-b) ** 2 + a ** 2 for a, b in small)
    # the dials swapped
    assert mul(SWAP, TURN) == mul(RIGHT, SWAP) == ((1, 0), (0, -1))
    assert times((3, 2), (0, 1), RIGHT) == (2, 3) and use(SWAP, (3, 2)) == (2, 3)
    assert all(use(SWAP, times(p, v, TURN)) == times(p, use(SWAP, v), RIGHT) for p in small for v in small)
    # each arrow comes from (1, 0)
    assert all(times((a, b), (1, 0), TURN) == (a, b) for a, b in small)
    # think about it
    assert times((1, 1), (2, 1), TURN) == (1, 3)
    assert rest((0, 0, 0, 0, 0, 0, 0, 1), KILL_TURN) == (0, -1) and times((0,) * 7 + (1,), (1, 0), TURN) == (0, -1)
    assert times((5, 3), (4, 7), ((0, 1), (0, 0))) == (41, 35) and times((0, 0, 1), (4, 7), ((0, 1), (0, 0))) == (0, 0)
    print('ok')
