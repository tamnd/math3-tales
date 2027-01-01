"""The numbers of tale 12.2: the table for one night, for two and for four, and a ferry for which the product is wrong."""
from fractions import Fraction as F
from itertools import product

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
H, E, T = F(1, 2), F(1, 8), F(1, 3)
P = [[H, E, E, E, E], [T, 0, T, 0, T], [T, T, 0, T, 0], [T, 0, T, 0, T], [T, T, 0, T, 0]]
N = range(5)


def times(a, b):
    """The product of two tables: along a row of a, down a column of b."""
    return [[sum((F(a[i][k]) * b[k][j] for k in range(len(b))), F(0)) for j in range(len(b[0]))] for i in range(len(a))]


P2 = times(P, P)
P4 = times(P2, P2)
SQUARED = [[F(x) ** 2 for x in row] for row in P]  # what Oliver did first
START = [[0, 0, H, H, 0]]                       # a print at the kite loft or in the orchard
BOAT = [[0, 1, 0], [H, 0, H], [0, 1, 0]]          # town bank, middle, far bank


def garden_after(nights):
    """The chance of the garden after 1, 2 ... nights, for a start in the garden and at the tea house."""
    rows, table = [], P
    for _ in range(nights):
        rows.append((F(table[0][0]), F(table[1][0])))
        table = times(table, P)
    return rows


if __name__ == '__main__':
    assert P2[0] == [F(5, 12)] + [F(7, 48)] * 4
    assert P2[1] == [F(7, 18), F(19, 72), F(1, 24), F(19, 72), F(1, 24)]
    assert [x * 144 for x in P2[0]] == [60, 21, 21, 21, 21] and [x * 144 for x in P2[1]] == [56, 38, 6, 38, 6]
    # a second way: add up all paths over the place in between
    for i, j in product(N, N):
        assert P2[i][j] == sum(F(P[i][k]) * P[k][j] for k in N)
        assert P4[i][j] == sum(F(P[i][a]) * P[a][b] * P[b][c] * P[c][j] for a, b, c in product(N, repeat=3))
    assert all(sum(row) == 1 for m in (P, P2, P4) for row in m)
    assert [sum(row) for row in SQUARED] == [F(5, 16)] + [F(1, 3)] * 4
    assert P4[0][0] == F(5, 12) ** 2 + 4 * F(7, 48) * F(7, 18) == F(25, 144) + F(49, 216) == F(173, 432)
    assert [tuple(round(float(x), 3) for x in r) for r in garden_after(4)] == [(.5, .333), (.417, .389), (.403, .398), (.4, .4)]
    assert F(56, 144) == F(7, 18) and [(F(x) ** 2) for x in (H, E)] == [F(1, 4), F(1, 64)]
    assert times(START, P) == [[T, F(1, 6), F(1, 6), F(1, 6), F(1, 6)]]
    assert times(BOAT, BOAT)[0] == [H, 0, H]      # and the real boat is at the far bank for sure
    assert F(1, 8) * T + F(1, 8) * T == F(1, 12) and 1 - F(5, 12) == F(7, 12)
    print('ok')
