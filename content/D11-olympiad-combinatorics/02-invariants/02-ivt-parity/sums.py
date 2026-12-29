"""The numbers of D11 2.2: the three cups of the old man, the steps of the seven, the rooms, and the tables of the play."""
from itertools import combinations, product


def turn(cups, pick):
    """cups is a tuple of 0 (upright) and 1 (upside down); pick holds the numbers of the cups, from 1."""
    return tuple(c ^ (i in pick) for i, c in enumerate(cups, 1))


def turns(cups, picks):
    seen = [cups]
    for p in picks: seen.append(turn(seen[-1], p))
    return seen


def room(start, k):
    """All states that one reaches with k cups at a time, with the number of turns."""
    seen, now = {start: 0}, [start]
    while now:
        now = [b for a in now for p in combinations(range(1, len(a)+1), k) if (b := turn(a, p)) not in seen and not seen.update({b: seen[a]+1})]
    return seen


SHOW = [(1, 2), (1, 3), (1, 2)]
OLD, NEW = turns((1, 0, 1), SHOW), turns((0, 1, 0), SHOW)
assert OLD[-1] == (0, 0, 0) and NEW[-1] == (1, 1, 1)
assert [sum(s) for s in OLD] == [2, 2, 2, 0] and [sum(s) for s in NEW] == [1, 1, 1, 3]
# Oliver first turns the middle and the left one, then the left and the right one.
assert turns((0, 1, 0), [(1, 2), (1, 3)]) == [(0, 1, 0), (1, 0, 0), (0, 0, 1)]
# The row of Alice can happen: from three heads one turn leads to one, never to three.
ROW = [1, 1, 3, 1, 1, 1, 3, 1, 1]
NEXT = {a: {sum(turn(s, p)) for s in product((0, 1), repeat=3) if sum(s) == a for p in combinations((1, 2, 3), 2)} for a in range(4)}
assert NEXT == {0: {2}, 1: {1, 3}, 2: {0, 2}, 3: {1}} and all(b in NEXT[a] for a, b in zip(ROW, ROW[1:], strict=False))

ROOMS = [set(room(s, 2)) for s in ((0, 0, 0), (0, 1, 0))]
assert [len(r) for r in ROOMS] == [4, 4] and not ROOMS[0] & ROOMS[1]

if __name__ == '__main__':
    seven = room((1,)*7, 2)
    assert {sum(s) for s in seven} == {1, 3, 5, 7} and len(seven) == 64
    assert {sum(s) for s in room((1,)*7, 4)} == {1, 3, 5, 7}
    assert room((1,)*6, 2)[(0,)*6] == 3 and (0,)*6 not in room((1, 0, 1, 0, 1, 0), 2)
    # The rule: k cups, j of them upside down, change the number by k - 2j.
    five = [(s, p) for s in product((0, 1), repeat=5) for k in range(6) for p in combinations(range(1, 6), k)]
    assert all(sum(turn(s, p))-sum(s) == len(p)-2*sum(s[i-1] for i in p) for s, p in five)
    # The tables of the play: cups, at a time, how many must be upside down at least.
    for n, k, low, safe in ((3, 2, 1, [1, 3]), (6, 2, 4, [5]), (5, 4, 1, [1, 3, 5]), (5, 3, 1, [])):
        ok = [d for d in range(low, n+1) if (0,)*n not in room((1,)*d+(0,)*(n-d), k)]
        assert ok == safe, (n, k, ok)
    # Puzzle 3
    assert 55-2*(8+9+10) == 1 and not any(sum(s*n for s, n in zip(z, range(1, 11), strict=True)) == 0 for z in product((1, -1), repeat=10))
