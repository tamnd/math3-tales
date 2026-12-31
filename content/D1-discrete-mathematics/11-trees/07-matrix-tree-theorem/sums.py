"""Every number of D1 11.7: tables of bridges, their determinants, and the nets counted one by one."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

BRIDGES = ['AB', 'AD', 'BC', 'BD', 'BE', 'CE', 'CF', 'CG', 'DE', 'EF', 'FG']
FIVE = ['AB', 'AD', 'BD', 'BE', 'DE']
ALL = ['AB', 'AD', 'AE', 'BD', 'BE', 'DE']
ROUND = ['AB', 'BE', 'DE', 'AD']
APART = ['AB', 'DE']
CUT = [b for b in FIVE if b != 'BE']
PULLED = ['AE', 'AD', 'DE', 'DE']  # B lies on E now: A-B has become A-E, and B-D has become a second D-E


def table(isles, bridges):
    """Degrees on the diagonal, and minus the number of bridges between two islands elsewhere."""
    return [[sum(v in b for b in bridges) if v == w else -sum(set(b) == {v, w} for b in bridges) for w in isles] for v in isles]


def strike(isles, bridges, gone):
    left = [v for v in isles if v not in gone]
    full = table(isles, bridges)
    return left, [[full[isles.index(v)][isles.index(w)] for w in left] for v in left]


def det(m):
    """Clear the first column with multiples of the first row, multiply, and go on with the rest."""
    if not m:
        return 1
    k = next((i for i, r in enumerate(m) if r[0]), None)
    if k is None:
        return 0
    m = [m[k], *m[:k], *m[k + 1:]]
    rest = [[Q(x) - Q(r[0]) / m[0][0] * y for x, y in zip(r[1:], m[0][1:], strict=True)] for r in m[1:]]
    return (-1)**k * m[0][0] * det(rest)


def nets(isles, bridges):
    """The number of nets, by trying all choices. Two bridges between the same islands are two bridges."""
    many = 0
    for pick in combinations(range(len(bridges)), len(isles) - 1):
        part = {v: v for v in isles}
        for i in pick:
            a, b = bridges[i]
            a, b = part[a], part[b]
            if a == b:
                break
            part = {v: a if p == b else p for v, p in part.items()}
        else:
            many += 1
    return many


def clear(m, row):
    """Add multiples of one row to the rows below it, until its column holds zeros there."""
    return [r if i <= row else [x - r[row] / m[row][row] * y for x, y in zip(r, m[row], strict=True)] for i, r in enumerate(m)]


ORDER = 'AGDFBCE'
LEFT, BIG = strike(ORDER, BRIDGES, 'E')
STAGES = [[[Q(x) for x in r] for r in BIG]]
for _row in range(4):
    STAGES.append(clear(STAGES[-1], _row))
CLEARED = STAGES[-1]

if __name__ == '__main__':
    four = 'ABDE'
    assert table(four, FIVE) == [[2, -1, -1, 0], [-1, 3, -1, -1], [-1, -1, 3, -1], [0, -1, -1, 2]]
    assert det(table(four, FIVE)) == 0 and det(table('ABCDEFG', BRIDGES)) == 0
    assert strike(four, FIVE, 'E')[1] == [[2, -1, -1], [-1, 3, -1], [-1, -1, 3]]
    half = Q(1, 2)
    assert 3 - half == Q(5, 2) and -1 - half == -Q(3, 2) and 2 * (Q(5, 2) * Q(5, 2) - Q(3, 2) * Q(3, 2)) == 2 * (Q(25, 4) - Q(9, 4)) == 8
    assert all(det(strike(four, FIVE, v)[1]) == 8 for v in four) and nets(four, FIVE) == 8

    assert strike('ABD', ['AB', 'AD', 'BD'], 'D')[1] == [[2, -1], [-1, 2]] and 2 * 2 - 1 == 3 == nets('ABD', ['AB', 'AD', 'BD'])

    # Cut the bridge B-E, or pull it tight.
    assert strike(four, CUT, 'E')[1] == [[2, -1, -1], [-1, 2, -1], [-1, -1, 3]] and det(strike(four, CUT, 'E')[1]) == nets(four, CUT) == 3
    assert 2 * (Q(3, 2) * Q(5, 2) - Q(9, 4)) == 3
    assert strike('ADE', PULLED, 'E')[1] == [[2, -1], [-1, 3]] and 2 * 3 - 1 == det([[2, -1], [-1, 3]]) == nets('ADE', PULLED) == 5
    assert 3 + 5 == 8

    # The same rule for the determinant, for every table of the chapter and every diagonal number.
    for isles, bridges in ((four, FIVE), (four, ALL), ('ABCDEFG', BRIDGES)):
        for r in isles:
            left, m = strike(isles, bridges, r)
            for i in range(len(left)):
                less = [[x - (a == i == b) for b, x in enumerate(row)] for a, row in enumerate(m)]
                small = [[x for b, x in enumerate(row) if b != i] for a, row in enumerate(m) if a != i]
                assert det(m) == det(less) + det(small)

    assert det(strike(four, ALL, 'E')[1]) == nets(four, ALL) == 16 == 4**2
    assert 3 * (Q(8, 3)**2 - Q(4, 3)**2) == 16
    assert strike(four, ROUND, 'E')[1] == [[2, -1, -1], [-1, 2, 0], [-1, 0, 2]]
    assert det(strike(four, ROUND, 'E')[1]) == nets(four, ROUND) == 4 == 2 * (Q(9, 4) - Q(1, 4))
    assert strike(four, APART, 'E')[1] == [[1, -1, 0], [-1, 1, 0], [0, 0, 1]] and det(strike(four, APART, 'E')[1]) == nets(four, APART) == 0

    # The seven islands, with Eld struck out.
    assert LEFT == list('AGDFBC') and [BIG[i][i] for i in range(6)] == [2, 2, 3, 3, 4, 4]
    diagonal = [CLEARED[i][i] for i in range(4)]
    assert diagonal == [2, 2, Q(5, 2), Q(5, 2)]
    assert [r[4:] for r in CLEARED[4:]] == [[Q(13, 5), -1], [-1, Q(13, 5)]]
    assert Q(7, 2) - Q(3, 5) * Q(3, 2) == Q(13, 5) and Q(13, 5)**2 - 1 == Q(576, 100)
    assert 2 * 2 * Q(5, 2) * Q(5, 2) == 25 and 25 * Q(576, 100) == 144
    assert all(det(strike('ABCDEFG', BRIDGES, v)[1]) == 144 for v in 'ABCDEFG') and nets('ABCDEFG', BRIDGES) == 144
    assert comb(11, 6) == comb(11, 5) == 462 and 462 - 144 == 318
    assert nets('ABC', ['AB', 'BC']) == 1 and strike('ABC', ['AB', 'BC'], 'B')[1] == [[1, 0], [0, 1]]
    assert nets('ABCDE', ['AB', 'BC', 'AC', 'CD', 'DE', 'CE']) == 9 == det(strike('ABCDE', ['AB', 'BC', 'AC', 'CD', 'DE', 'CE'], 'C')[1])
    print('ok')
