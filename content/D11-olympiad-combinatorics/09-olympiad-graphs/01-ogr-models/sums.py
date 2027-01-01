"""The numbers of tale 9.1: four knights on nine squares, and the loop of strings."""
from collections import deque
from itertools import combinations
from math import comb

# The squares are numbered like a page: 1 2 3 above, 4 5 6 in the middle, 7 8 9 below.
PLACE = {n: ((n - 1) % 3, (n - 1) // 3) for n in range(1, 10)}


def jump(p, q):
    return {abs(p[0] - q[0]), abs(p[1] - q[1])} == {1, 2}


NEXT = {n: [m for m in PLACE if jump(PLACE[n], PLACE[m])] for n in PLACE}
STRINGS = [(a, b) for a, b in combinations(PLACE, 2) if b in NEXT[a]]
LOOP = [1, 6, 7, 2, 9, 4, 3, 8]
START = {'a': 1, 'b': 7, 'c': 9, 'd': 3}  # a and d are white, b and c are black
WHITE, BLACK = ('a', 'd'), ('b', 'c')


def rounds():
    """Four rounds: in each one every knight goes one place further on the loop."""
    at, out = dict(START), [dict(START)]
    for _ in range(4):
        for k in 'abcd':
            goal = LOOP[(LOOP.index(at[k]) + 1) % 8]
            assert goal not in at.values() and goal in NEXT[at[k]]
            at[k] = goal
        out.append(dict(at))
    return out


def fewest(goal, white=(1, 3), black=(7, 9), closed=None):
    """The fewest jumps from the start to a goal (whites, blacks), and the number of positions that one can reach."""
    first = (frozenset(white), frozenset(black))
    far, line = {first: 0}, deque([first])
    while line:
        now = line.popleft()
        for side in (0, 1):
            for a in now[side]:
                for b in NEXT[a]:
                    if b != closed and b not in now[0] and b not in now[1]:
                        new = [set(now[0]), set(now[1])]
                        new[side] = (new[side] - {a}) | {b}
                        new = (frozenset(new[0]), frozenset(new[1]))
                        if new not in far:
                            far[new] = far[now] + 1
                            line.append(new)
    return far.get((frozenset(goal[0]), frozenset(goal[1]))), len(far)


TABLE = {i: [(i + d) % 9 for d in (1, 2, 7, 8)] for i in range(9)}  # nine wrestlers in a circle, four fights each


def board_strings(n):
    cells = [(x, y) for x in range(n) for y in range(n)]
    return [(p, q) for p, q in combinations(cells, 2) if jump(p, q)]


if __name__ == '__main__':
    assert len(STRINGS) == 8 and NEXT[5] == [] and all(len(NEXT[n]) == 2 for n in NEXT if n != 5)
    assert NEXT[1] == [6, 8] and NEXT[7] == [2, 6]
    assert all(LOOP[(i + 1) % 8] in NEXT[LOOP[i]] for i in range(8))
    # one knight alone: two jumps to the corner below, four to the opposite one
    def far(a, b):
        d = abs(LOOP.index(a) - LOOP.index(b))
        return min(d, 8 - d)
    assert far(1, 7) == far(3, 9) == 2 and far(1, 9) == far(3, 7) == 4 and 4 * 2 == 8
    last = rounds()[-1]
    assert last == {'a': 9, 'b': 3, 'c': 1, 'd': 7}
    assert [rounds()[i]['a'] for i in range(5)] == [1, 6, 7, 2, 9]
    assert fewest(({7, 9}, {1, 3})) == (16, 280) and comb(8, 2) * comb(6, 2) == 420
    assert fewest(({1, 9}, {3, 7}))[0] is None  # the order is white, black, black, white, and never changes
    # only one turn of the loop puts the right colours on the corners
    order, corners = 'abcd', [1, 7, 9, 3]
    good = [s for s in range(4) if all((order[(i - s) % 4] in BLACK) == (corners[i] in (1, 3)) for i in range(4))]
    assert good == [2]
    assert fewest(({3, 7}, {1, 9}), (1, 9), (3, 7))[0] == 8  # the questions: the colours alternate
    assert fewest(({7, 9}, {1, 3}), closed=6)[0] is None  # the cat on square 6
    # Oliver's first five jumps: no jam, and still a way of 16; but A cannot stay on 7
    assert fewest(({7, 9}, {1, 3}), (7, 3), (2, 9))[0] == 13 and 9 in NEXT[2] and 4 in NEXT[9]
    assert fewest(({9}, {1, 3}), (3,), (2, 9), closed=7)[0] is None
    assert all((i - j) % 9 in (1, 2, 7, 8) for i in range(9) for j in TABLE[i]) and {len(v) for v in TABLE.values()} == {4}
    assert 2 * 7 * 6 * 2 == 168
    assert 9 * 3 == 27 and 9 * 4 == 36 and comb(5, 2) == 10 == 5 * 4 // 2
    big = board_strings(8)
    assert len(big) == 168 and max(sum(c in s for s in big) for c in {c for s in big for c in s}) == 8
