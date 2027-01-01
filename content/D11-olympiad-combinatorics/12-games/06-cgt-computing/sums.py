"""All numbers of D11 12.6. A ball knocks down one skittle or two that stand side by side; the last one wins."""
from functools import cache

ONE_FOUR = (1, 4)
ANSWER = {(4,): (1, 1), (1, 3): (1, 1), (1, 1, 2): (1, 1), (1, 2): (1, 1), (1, 1, 1): (1, 1)}
# the same five cases skittle by skittle: 0 is the single one, 2 to 5 is the row of four; what falls first, what falls then
SHOTS = [((0,), (3, 4)), ((5,), (3, 4)), ((3,), (4, 5)), ((4, 5), (3,)), ((3, 4), (5,))]
WINS = [(5, 5), (3, 6), (2, 7), (1, 8)]
START, PERIOD, ENOUGH = 71, 12, 167


def splits(n):
    """What one ball can leave of a row of n: (left rest, right rest), each pair once, the shorter part first."""
    return [(a, n - t - a) for t in (1, 2) if t <= n for a in range((n - t) // 2 + 1)]


def mex(s):
    n = 0
    while n in s:
        n += 1
    return n


def table(top):
    """The numbers K(0), K(1), ..., K(top)."""
    k = []
    for n in range(top + 1):
        k.append(mex({k[a] ^ k[b] for a, b in splits(n)}))
    return k


K = table(2000)


def clean(p):
    return tuple(sorted(r for r in p if r))


def moves(p):
    return {clean(p[:i] + p[i + 1:] + s) for i, r in enumerate(p) for s in splits(r)}


@cache
def bad(p):
    """True if the person who has to move can't force a win. All cases are tried, without the numbers."""
    return all(not bad(q) for q in moves(p))


def wins(p):
    return sorted(q for q in moves(clean(p)) if bad(q))


def rows(places):
    """The lengths of the rows, if skittles stand on these places."""
    out, before = [], None
    for i in sorted(places):
        if before is not None and i == before + 1:
            out[-1] += 1
        else:
            out.append(1)
        before = i
    return tuple(sorted(out))


LAST = [K[84 + r] for r in range(PERIOD)]
ODD = [n for n in range(200) if K[n] != LAST[n % PERIOD]]

if __name__ == '__main__':
    assert K[:13] == [0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6, 4]
    for a in range(12):
        assert bad(clean((a,))) == (a == 0)
        for b in range(9):
            assert bad(clean((a, b))) == (K[a] == K[b])
    assert bad(ONE_FOUR) and moves(ONE_FOUR) == set(ANSWER)
    for p, q in ANSWER.items():
        assert q in wins(p)
    for (first, then), p in zip(SHOTS, ANSWER, strict=True):
        left = [i for i in (0, 2, 3, 4, 5) if i not in first]
        assert rows(left) == p and rows([i for i in left if i not in then]) == ANSWER[p]
    # a row of 11: the middle one, and the other winning moves
    assert wins((11,)) == sorted(WINS) and (5, 5) in wins((11,)) and (4, 4) in wins((10,))
    for n, reach in ((3, [2, 0, 1]), (4, [3, 3, 2, 0]), (5, [1, 2, 0, 3, 3]), (6, [4, 0, 1, 1, 2, 0])):
        assert [K[a] ^ K[b] for a, b in splits(n)] == reach
    assert wins((4, 7)) == [(2, 3, 4), (2, 7)]
    # the repetition
    assert ODD == [0, 3, 6, 9, 11, 15, 18, 21, 22, 28, 34, 39, 57, 70]
    assert all(K[n] == K[n - PERIOD] for n in range(START + PERIOD, 2001)) and K[70] != K[82]
    assert 0 not in K[1:]
    # the longer part of a row of more than 167 has at least 83 skittles, and one of a row that is twelve shorter at least 77
    assert min(b for a, b in splits(ENOUGH + 1)) == START + PERIOD and min(b for a, b in splits(ENOUGH + 1 - PERIOD)) >= START
    assert 1000 - 76 == 77 * PERIOD and K[1000] == K[76] == 1
    assert wins((1, 11)) == [(1, 3, 7)] and wins((2, 3)) == [(2, 2)] and not wins((1, 8))
    print('12.6 ok')
