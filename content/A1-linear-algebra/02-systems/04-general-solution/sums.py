"""The numbers of A1 2.4: receipts for cakes with no answer, one answer, or infinitely many."""
from fractions import Fraction as F

PAIR = [[1, 1, 10], [2, 2, 20]]
THREE = [[1, 1, 1, 15], [1, 1, 2, 20]]
ALICE, OLIVER = (7, 3), (2, 8)  # two price lists that fit the receipts
PRICES = (6, 4, 5)  # apple, pear, plum


def stairs(rows):
    """An echelon form and the columns of its pivots."""
    rows, top, places = [[F(v) for v in r] for r in rows], 0, []
    for j in range(len(rows[0]) - 1):
        k = next((i for i in range(top, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[top], rows[k] = rows[k], rows[top]
        for i in range(top + 1, len(rows)):
            c = rows[i][j] / rows[top][j]
            rows[i] = [a - c * b for a, b in zip(rows[i], rows[top], strict=True)]
        places.append(j)
        top += 1
    return rows, places


def fate(rows):
    """'none', 'one' or 'many'."""
    done, places = stairs(rows)
    if any(r[-1] and not any(r[:-1]) for r in done):
        return 'none'
    return 'one' if len(places) == len(rows[0]) - 1 else 'many'


def fits(rows, x):
    return all(sum(a * b for a, b in zip(r, x, strict=False)) == r[-1] for r in rows)


def mix(p, q, t):
    return tuple((1 - t) * a + t * b for a, b in zip(p, q, strict=True))


if __name__ == '__main__':
    assert stairs(PAIR)[0][1] == [0, 0, 0] and fate(PAIR) == 'many'
    assert all(fits(PAIR, (10 - t, t)) for t in (0, 3, 4, 5, 10, F(5, 2)))
    # the same boxes for 21 coins, and another box for 16 coins
    assert stairs([[1, 1, 10], [2, 2, 21]])[0][1] == [0, 0, 1] and fate([[1, 1, 10], [2, 2, 21]]) == 'none'
    assert fate([[1, 1, 10], [2, 1, 16]]) == 'one' and fits([[1, 1, 10], [2, 1, 16]], (6, 4))
    # two price lists and what is between them
    assert fits(PAIR, ALICE) and fits(PAIR, OLIVER)
    assert mix(ALICE, OLIVER, F(1, 2)) == (F(9, 2), F(11, 2))
    assert mix(ALICE, OLIVER, F(-2, 5)) == (9, 1)  # a share below nought: outside the two lists
    assert all(fits(PAIR, mix(ALICE, OLIVER, F(k, 7))) for k in range(-7, 15))
    # three kinds of cake: the pivots are in columns 1 and 3, so the second unknown is free
    done, places = stairs(THREE)
    assert done == [[1, 1, 1, 15], [0, 0, 1, 5]] and places == [0, 2] and fate(THREE) == 'many'
    assert all(fits(THREE, (10 - t, t, 5)) for t in range(11)) and fits(THREE, PRICES)
    # whole coins, and no price below 0
    assert len([t for t in range(-5, 16) if 10 - t >= 0 and t >= 0]) == 11
    # one receipt for three kinds: two free unknowns
    assert len(stairs([[1, 1, 1, 15]])[1]) == 1
    # think about it
    assert fits([[1, 2, 8], [3, 6, 24]], (8 - 2 * 3, 3)) and stairs([[1, 2, 8], [3, 6, 24]])[0][1] == [0, 0, 0]
    system = [[1, 2, 0, 1, 4], [0, 0, 1, 3, 5]]
    assert stairs(system)[1] == [0, 2] and all(fits(system, (4 - 2 * s - t, s, 5 - 3 * t, t)) for s in range(3) for t in range(3))
    print('ok')
