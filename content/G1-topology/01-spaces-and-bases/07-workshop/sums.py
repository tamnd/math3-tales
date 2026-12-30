"""The workshop of G1 1: the towns of three houses by size, a balloon, seven cups with two stamps, and the answers of the puzzles."""
from itertools import chain, combinations, product


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def lawful(points, opens):
    opens = {frozenset(u) for u in opens}
    return frozenset() in opens and frozenset(points) in opens and all(a | b in opens and a & b in opens for a in opens for b in opens)


def towns(n):
    """All towns of n houses, each by its smallest districts (section 1.4)."""
    points = range(n)
    choices = [[frozenset({x, *s}) for s in subsets(set(points) - {x})] for x in points]
    return [near for near in product(*choices) if all(near[y] <= near[x] for x in points for y in near[x])]


def districts(near):
    out = {frozenset()}
    for tile in near:
        out |= {u | tile for u in out}
    return out


def close(near, m):
    return frozenset(x for x in range(len(near)) if near[x] & m)


def swap(near, m):
    return frozenset(range(len(near))) - m


def run(near, start, first=close, steps=7):
    """The sheets that one gets from a start if the two stamps take turns."""
    out, stamp = [frozenset(start)], first
    for _ in range(steps):
        out.append(stamp(near, out[-1]))
        stamp = swap if stamp is close else close
    return out


def sheets(near, start):
    return set(run(near, start)) | set(run(near, start, swap))


SIZES = {2: 1, 3: 6, 4: 9, 5: 6, 6: 6, 7: 0, 8: 1}
SHOW = {2: ('', 'ABC'), 3: ('', 'A', 'ABC'), 4: ('', 'A', 'BC', 'ABC'), 5: ('', 'A', 'B', 'AB', 'ABC'),
        6: ('', 'A', 'B', 'AB', 'BC', 'ABC'), 8: ('', 'A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC')}
BALLOON = {'AB': (2, 8), 'BC': (3, 6), 'CD': (2, 3)}             # centimetres on the flat balloon and on the full one
CUPS = tuple(map(frozenset, (range(7), (1, 2), (2,), (3, 4), (4,), (5, 6), (5, 6))))
ORBITS = {2: 2, 4: 20, 6: 20, 8: 22, 10: 40, 12: 16, 14: 8}       # number of sheets: number of starts
FULL = [{2, 3, 5}, {2, 3, 6}, {1, 4, 5}, {1, 4, 6}]               # these, and the same with cup 0
MOST = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}                            # the same search with 6 cups gives 12 (all 209527 towns, 80 seconds)


if __name__ == '__main__':
    eight = subsets('ABC')
    good = [f for f in subsets(range(8)) if lawful('ABC', [eight[i] for i in f])]
    assert len(good) == 29 and SIZES == {k: sum(len(f) == k for f in good) for k in range(2, 9)}
    assert all(lawful('ABC', town) and len(set(town)) == k for k, town in SHOW.items())
    # with four houses there is no town with 13, 14 or 15 districts, and there is one with 12
    four = {len(districts(near)) for near in towns(4)}
    assert max(four - {16}) == 12
    # the balloon: the nearest house of B changes, the districts do not
    assert BALLOON['AB'][0] < BALLOON['BC'][0] and BALLOON['AB'][1] > BALLOON['BC'][1]
    # the cups
    assert all(x in CUPS[x] and all(CUPS[y] <= CUPS[x] for y in CUPS[x]) for x in range(7))
    count = {s: len(sheets(CUPS, s)) for s in subsets(range(7))}
    assert {k: list(count.values()).count(k) for k in set(count.values())} == ORBITS and sum(ORBITS.values()) == 128
    assert {s for s, k in count.items() if k == 14} == {frozenset(s | z) for s in FULL for z in (set(), {0})}
    assert [count[frozenset({x})] for x in range(7)] == [4, 6, 6, 6, 6, 8, 8] and max(count[s] for s in count if len(s) == 2) == 12
    assert [sorted(s) for s in run(CUPS, {1})] == [[1], [0, 1], [2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5, 6], [], [], [0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5, 6]]
    assert run(CUPS, {1}, swap)[1:3] == [frozenset({0, 2, 3, 4, 5, 6}), frozenset(range(7))] and count[frozenset({1})] == 6
    assert {n: max(len(sheets(near, s)) for near in towns(n) for s in subsets(range(n))) for n in MOST} == MOST
    # puzzle 1: the town of A, AB, AC
    near = (frozenset({0}), frozenset({0, 1}), frozenset({0, 2}))
    assert len(districts(near)) == 5 and close(near, {0}) == {0, 1, 2} and close(near, {1}) == {1} and frozenset({0}) in districts(near)
    # puzzle 2: ten houses, each alone
    assert len(districts([frozenset({x}) for x in range(10)])) == 1024
    # puzzle 3: the nine towns with four districts are of two kinds
    kinds = [sorted(map(len, (eight[i] for i in f))) for f in good if len(f) == 4]
    assert kinds.count([0, 1, 2, 3]) == 9
    ladders = [f for f in good if len(f) == 4 and all(eight[i] <= eight[j] or eight[j] <= eight[i] for i in f for j in f)]
    assert len(ladders) == 6
    # puzzle 6: the wishes {1, 2}, {2, 3}, {3, 4} ... on the first nine houses: a house alone from 2 to 8
    wishes = [frozenset({k, k + 1}) for k in range(1, 9)]
    assert {a & b for a in wishes for b in wishes if len(a & b) == 1} == {frozenset({k}) for k in range(2, 9)}
    # puzzle 8: the square of the distance breaks the triangle rule at 0, 1, 2, and its ball with string 4 is the usual one with string 2
    assert (2 - 0) ** 2 > (1 - 0) ** 2 + (2 - 1) ** 2
    assert all(((x / 100) ** 2 < 4) == (abs(x / 100) < 2) for x in range(-500, 501))
