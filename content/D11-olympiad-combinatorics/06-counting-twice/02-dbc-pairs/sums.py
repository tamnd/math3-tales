"""The numbers of D11 6.2: five judges, eight acts, and the pairs that say the same word."""
from itertools import combinations
from math import comb

JUDGES, ACTS = 5, 8
PAIRS = list(combinations(range(JUDGES), 2))
# The evening of the story. At each act two judges say one word and three say the other word.
FEW = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3)]
WORD = [1, 0, 0, 1, 1, 0, 1, 0]  # the word of the three at each act, 1 is yes
MARKS = [[WORD[a] if j not in FEW[a] else 1 - WORD[a] for a in range(ACTS)] for j in range(JUDGES)]
SAME = [[int(MARKS[p][a] == MARKS[q][a]) for a in range(ACTS)] for p, q in PAIRS]
# Three judges who do not reach four.
THREE = [[1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 1, 0, 0]]


def agree(yes, no):
    """The pairs that say the same word, if yes judges say yes and no judges say no."""
    return comb(yes, 2) + comb(no, 2)


def least_of_most():
    """Over all mark sheets of five judges and eight acts: the least value of the largest row sum.

    An act and its opposite give the same pairs, and the order of the acts does not matter."""
    kinds = [tuple(int((w >> p & 1) == (w >> q & 1)) for p, q in PAIRS) for w in range(1 << (JUDGES - 1))]
    best, sheets = ACTS, 0

    def go(start, left, sums):
        nonlocal best, sheets
        if not left:
            sheets += 1
            best = min(best, max(sums))
            return
        for k in range(start, len(kinds)):
            go(k, left - 1, [s + t for s, t in zip(sums, kinds[k], strict=True)])
    go(0, ACTS, [0] * len(PAIRS))
    return best, sheets


if __name__ == '__main__':
    assert len(PAIRS) == 10
    assert [agree(y, 5 - y) for y in range(6)] == [10, 6, 4, 4, 6, 10]
    assert [sum(row[a] for row in SAME) for a in range(ACTS)] == [4] * 8 and sum(map(sum, SAME)) == 32
    assert sorted(map(sum, SAME)) == [2, 3, 3, 3, 3, 3, 3, 4, 4, 4] and 32 > 3 * 10
    print([(PAIRS[i], sum(r)) for i, r in enumerate(SAME)])
    assert least_of_most() == (4, comb(23, 8))

    # Question 2: a unanimous act in place of act 8 leaves no pair with five.
    other = [sum(r) - r[7] + 1 for r in SAME]
    assert max(other) == 4 and sum(other) == 38 and -(-38 // 10) == 4

    three = [sum(a == b for a, b in zip(THREE[p], THREE[q], strict=True)) for p, q in combinations(range(3), 2)]
    assert three == [3, 3, 2]
    for m in (1, 2, 3, 10):  # 2m + 1 judges
        b = 2 * m + 1
        assert min(agree(y, b - y) for y in range(b + 1)) == m * m == agree(m, m + 1)
        assert m * m * (2 * m + 1) == m * comb(b, 2)  # the share is m / (2m + 1)
    assert min(agree(y, 6 - y) for y in range(7)) == 6 and 6 * 5 == 2 * comb(6, 2)  # six judges: two fifths again
    assert [-(-8 * m * m // comb(2 * m + 1, 2)) for m in (1, 2, 3)] == [3, 4, 4]

    # Ten people on seven committees of five: each two committees sharing at most two people is impossible.
    assert 7 * 5 == 35 == 5 * 4 + 5 * 3 and 5 * comb(4, 2) + 5 * comb(3, 2) == 45 > 2 * comb(7, 2) == 42
    print('all sums agree')
