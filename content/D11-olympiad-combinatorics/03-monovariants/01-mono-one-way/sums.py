"""The numbers of D11 3.1: the Grumbler with its twelve discs, every way of mending it, and the frames of the puzzles."""
from itertools import product

START = ((-5, -5, 4, 6), (3, 1, 1, -6), (2, 4, -4, 1))
WAY = (('r', 1), ('c', 0), ('c', 1), ('c', 2), ('r', 2), ('c', 2))      # Oliver's six turns


def total(t): return sum(map(sum, t))


def sizes(t): return sum(abs(v) for row in t for v in row)


def lines(t):
    """The sum of each row and each column."""
    return {('r', i): sum(row) for i, row in enumerate(t)} | {('c', j): sum(c) for j, c in enumerate(zip(*t, strict=True))}


def bad(t): return [m for m, s in lines(t).items() if s < 0]


def flip(t, m):
    k, n = m
    return tuple(tuple(-v if (i if k == 'r' else j) == n else v for j, v in enumerate(row)) for i, row in enumerate(t))


def states(way=WAY, t=START):
    out = [t]
    for m in way: out.append(flip(out[-1], m))
    return out


def ways(t, memo):
    """Fewest turns, most turns and all quiet frames that one can reach by turning a grumbling line."""
    if t not in memo:
        r = [ways(flip(t, m), memo) for m in bad(t)]
        memo[t] = (1+min(x[0] for x in r), 1+max(x[1] for x in r), set().union(*(x[2] for x in r))) if r else (0, 0, {t})
    return memo[t]


if __name__ == '__main__':
    s = states()
    for a, m, b in zip(s, WAY, s[1:], strict=False):
        assert m in bad(a) and total(b) == total(a)-2*lines(a)[m] > total(a)
        print(m, lines(a)[m], '->', total(b), [(x, lines(b)[x]) for x in bad(b)], b)
    assert [total(t) for t in s] == [2, 4, 16, 20, 22, 24, 38] and not bad(s[-1])
    assert {sizes(t) for t in s} == {42} and s[-1] == ((5, 5, 4, 6), (3, 1, -1, 6), (2, 4, 4, -1))
    assert [len(bad(t)) for t in s] == [1, 3, 3, 2, 1, 1, 0] and len(set(s)) == 7
    memo = {}; few, most, ends = ways(START, memo)
    print('fewest', few, 'most', most, 'ends', ends, [total(e) for e in ends])
    assert (few, most, len(ends)) == (3, 6, 2)
    assert (42-2)//2 == 20 and all(total(t) % 2 == 0 for t in memo)
    # the same again with every frame of two rows and two columns: a turn of a grumbling line lifts the sum by 2 or more
    n = 0
    for v in product(range(-3, 4), repeat=4):
        t = (v[:2], v[2:])
        for m in bad(t): assert total(flip(t, m)) >= total(t)+2; n += 1
    print('checked', n, 'turns')
    # puzzles
    p = ((-5, 4), (2, -2)); print('puzzle 1', lines(p), ways(p, {}))
    q = ((1, -2), (-2, 1)); print('puzzle 1b', lines(q), ways(q, {}))
