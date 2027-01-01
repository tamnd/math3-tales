"""The numbers of the workshop of D11 Chapter 2: cups, beans, lamps and the eight puzzles."""
from itertools import combinations

CUPS, HANDS = range(4, 9), range(2, 5)   # the sizes that the play offers
WHITE, DARK = 7, 6                       # the beans in the bag
N, START = 12, tuple(int(k != 5) for k in range(1, 13))
WISHES = [(6, 7), (1, 3, 5, 7, 9, 11), (1, 2, 11, 12), (1, 4, 7, 10)]   # the lamps that are lit in each wish
COINS = [(1, 1), (2, 2), (3, 3)]
GOALS = [[(1, 2), (2, 3), (3, 1)], [(1, 1), (1, 2), (3, 3)]]


def fewest(n, k):
    """The fewest moves from n cups upside down to n upright cups, k at a time. None means never."""
    seen, edge, steps = {0}, {0}, 0
    while edge:
        if n in edge:
            return steps
        edge = {u + k - 2 * j for u in edge for j in range(k + 1) if j <= u and k - j <= n - u} - seen
        seen, steps = seen | edge, steps + 1
    return None


def draws(w, d):
    """All that one draw can make of w white and d dark beans."""
    return [s for ok, s in ((w > 1, (w - 2, d + 1)), (d > 1, (w, d - 1)), (w and d, (w, d - 1))) if ok]


def ends(w, d):
    """The colours that the last bean can have, whatever the hand draws."""
    layer = {(w, d)}
    for _ in range(w + d - 1):
        layer = {s for now in layer for s in draws(*now)}
    return {'white' if now == (1, 0) else 'dark' for now in layer}


def spare(w, d, out=0):
    """The most dark beans from outside that any course of the game needs."""
    return max([out] + [spare(*s, out + (s[0] < w)) for s in draws(w, d)])


def row(lit):
    return tuple(int(k in lit) for k in range(1, N + 1))


def colours(lamps):
    return tuple(sum(lamps[c::3]) for c in range(3))


def allowed(lamps):
    r, y, b = (c % 2 for c in colours(lamps))
    return y != r and y != b


def sweep(goal, lamps=START):
    """From left to right: the levers that set the lamps 1 to 10, and the lamps that are wrong in the end."""
    levers = []
    for k in range(1, 11):
        if lamps[k - 1] != goal[k - 1]:
            lamps = tuple(v ^ (k <= i <= k + 2) for i, v in enumerate(lamps, 1))
            levers.append(k)
    return levers, [k for k in (11, 12) if lamps[k - 1] != goal[k - 1]]


def reach(start, moves):
    seen, edge = {start}, [start]
    while edge:
        edge = [new for now in edge for new in moves(now) if new not in seen and not seen.add(new)]
    return seen


def rectangle(now):
    """All moves of two coins at opposite corners of a rectangle to the two other corners."""
    for a, b in combinations(range(len(now)), 2):
        (i, k), (j, m) = now[a], now[b]
        if i != j and k != m:
            yield tuple(sorted([c for x, c in enumerate(now) if x not in (a, b)] + [(i, m), (j, k)]))


def lines(now):
    """Turn a row or a column of nine cups."""
    for group in [range(3 * i, 3 * i + 3) for i in range(3)] + [range(i, 9, 3) for i in range(3)]:
        yield tuple(v ^ (i in group) for i, v in enumerate(now))


def wrong(line):
    return sum(a > b for a, b in combinations(line, 2))


if __name__ == '__main__':
    table = {(n, k): fewest(n, k) for n in CUPS for k in HANDS}
    assert table == {(4, 2): 2, (4, 3): 4, (4, 4): 1, (5, 2): None, (5, 3): 3, (5, 4): None, (6, 2): 3, (6, 3): 2, (6, 4): 3,
                     (7, 2): None, (7, 3): 3, (7, 4): None, (8, 2): 4, (8, 3): 4, (8, 4): 2}
    for n in range(2, 15):
        for k in range(1, n):
            assert (fewest(n, k) is None) == (k % 2 == 0 and n % 2 == 1)
    # two moves that share all cups but one turn exactly two cups
    first, second = {1, 2, 3, 4}, {1, 2, 3, 5}
    assert first ^ second == {4, 5}

    for w in range(9):
        for d in range(9):
            if w + d:
                assert ends(w, d) == {'white' if w % 2 else 'dark'}
    assert ends(WHITE, DARK) == {'white'} and ends(WHITE + 1, DARK) == {'dark'} and WHITE + DARK - 1 == 12
    assert spare(WHITE, DARK) == 3 and spare(WHITE + 1, DARK) == 4

    for wish in WISHES:
        assert allowed(row(wish)) == (not sweep(row(wish))[1])
    assert [colours(row(w)) for w in WISHES] == [(1, 0, 1), (2, 2, 2), (1, 2, 1), (4, 0, 0)]
    assert [sweep(row(w)) for w in WISHES] == [
        ([1, 4, 5, 7, 10], []), ([2, 3, 4, 5, 6, 10], [11]), ([3, 5, 8], []), ([2, 4, 5, 6, 9, 10], [11])]

    # puzzles
    assert [n * (n + 1) // 2 for n in (12, 13, 14)] == [78, 91, 105]
    assert 4 * 6 - 1 == 23
    assert sum(range(1, 7)) == 21 and 21 % 6 and sum(range(1, 8)) == 28 == 7 * 4
    digits = sum(int(c) for n in range(1, 101) for c in str(n))
    assert digits == 901 == 20 * 45 + 1 and 9 + 0 + 1 == 10 and 5050 == 9 * 561 + 1
    found = reach(tuple(COINS), rectangle)
    assert [tuple(sorted(g)) in found for g in GOALS] == [True, False] and len(found) == 6
    box = [1, 2, 8, 4, 5, 6, 7, 3, 9, 10, 11, 12, 13, 15, 14]
    assert wrong(box) == 1 + 9 and wrong([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 14]) == 1
    nine = reach(tuple(int(i == 4) for i in range(9)), lines)
    assert len(nine) == 32 and (0,) * 9 not in nine and (1,) * 9 not in nine and min(map(sum, nine)) == 1
    print('ok')
