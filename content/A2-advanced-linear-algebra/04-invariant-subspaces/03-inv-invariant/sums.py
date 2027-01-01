"""The numbers of A2 4.3: chalk marks, rooms and the dials of Number Eight. All sums are exact."""
from fractions import Fraction
from itertools import product

T = ((1, -1, 1), (1, 1, 0), (0, 0, 2))            # the machine that moves the crates
INSIDE = ((1, -1), (1, 1))                        # the same machine with the door around the floor closed
ON_FLOOR, ON_LINE, ABOVE, OLIVER = (1, 0, 0), (1, 1, 2), (0, 0, 1), (0, 1, 1)


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def marks(m, v, beats):
    """The chalk mark at the start and after each beat."""
    out = [tuple(v)]
    for _ in range(beats):
        out.append(apply(m, out[-1]))
    return out


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [x - q * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def room(m, v):
    """The marks that span the smallest invariant subspace with v."""
    out = [tuple(v)]
    while rank([*out, apply(m, out[-1])]) > len(out):
        out.append(apply(m, out[-1]))
    return out


def eight(dials):
    """One beat of Number Eight, from the facts in plan.md."""
    a, b, c, _, e, f, g, h = dials
    return (b, c, 0, 0, -f, e, -h, g - h)


def knock(dial, beats):
    out = [tuple(int(i == dial) for i in range(1, 9))]
    for _ in range(beats):
        out.append(eight(out[-1]))
    return out


def derive(recipe):
    """The derivative of a recipe, given as the numbers before 1, x, x², x³."""
    return tuple(k * a for k, a in enumerate(recipe))[1:] + (0,)


if __name__ == '__main__':
    assert marks(T, ON_FLOOR, 3) == [(1, 0, 0), (1, 1, 0), (0, 2, 0), (-2, 2, 0)]
    assert marks(T, OLIVER, 2) == [(0, 1, 1), (0, 1, 2), (1, 1, 4)]
    assert marks(T, ON_LINE, 1)[1] == (2, 2, 4) and marks(T, ABOVE, 2) == [(0, 0, 1), (1, 0, 2), (3, 1, 4)]
    space = list(product(range(-4, 5), repeat=3))
    assert all(apply(T, v)[2] == 2 * v[2] for v in space)
    assert all(apply(T, (x, y, 0)) == (*apply(INSIDE, (x, y)), 0) for x, y in product(range(-4, 5), repeat=2))
    # the rods of the floor stay on the floor, and one rod of the sheet x = 0 leaves it
    assert apply(T, (1, 0, 0)) == (1, 1, 0) and apply(T, (0, 1, 0)) == (-1, 1, 0)
    # in the small box only the multiples of (1, 1, 2) are stretched, and on the floor nothing is
    kept = [v for v in space if any(v) and rank((v, apply(T, v))) == 1]
    assert kept == [(-2, -2, -4), (-1, -1, -2), (1, 1, 2), (2, 2, 4)]
    assert all((x - y) * y - (x + y) * x == -x * x - y * y for x, y in product(range(-9, 10), repeat=2))
    assert [len(room(T, v)) for v in (ON_LINE, ON_FLOOR, ABOVE)] == [1, 2, 3]
    assert tuple(2 * a - 2 * b for a, b in zip((1, 1, 0), (1, 0, 0), strict=True)) == (0, 2, 0)
    # Number Eight
    assert [[(i + 1, x) for i, x in enumerate(d) if x] for d in knock(5, 4)] == [[(5, 1)], [(6, 1)], [(5, -1)], [(6, -1)], [(5, 1)]]
    assert [[(i + 1, x) for i, x in enumerate(d) if x] for d in knock(3, 4)] == [[(3, 1)], [(2, 1)], [(1, 1)], [], []]
    start = (1,) * 8
    assert eight(start) == (1, 1, 0, 0, -1, 1, -1, 0) and eight(eight(start)) == (1, 0, 0, 0, -1, -1, 0, -1)
    assert [derive((0, 0, 0, 1)), derive((0, 0, 3, 0)), derive((0, 6, 0, 0))] == [(0, 0, 3, 0), (0, 6, 0, 0), (6, 0, 0, 0)]
    # the questions
    assert apply(((2, 1), (1, 2)), (1, 1)) == (3, 3) and apply(((1, 2), (0, 1)), (1, 1)) == (3, 1)
    swap = ((0, 1, 0), (1, 0, 0), (0, 0, 3))
    assert marks(swap, (1, 0, 0), 2) == [(1, 0, 0), (0, 1, 0), (1, 0, 0)]
    assert marks(swap, (1, 0, 1), 2) == [(1, 0, 1), (0, 1, 3), (1, 0, 9)] and len(room(swap, (1, 0, 1))) == 3 and len(room(swap, (1, 0, 0))) == 2
    print('ok')
