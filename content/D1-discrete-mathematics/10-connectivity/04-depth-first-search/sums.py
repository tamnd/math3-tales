"""The numbers of D1 10.4: the walk with the thread through the Reeds, the second numbers and the graph bridges."""
from itertools import combinations

THREAD = [(1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (6, 7), (7, 8), (8, 9), (9, 10)]
SIDE = [(4, 1), (8, 6), (9, 7), (10, 8)]
BRIDGES = THREAD + SIDE
# the order in which Alice tries the bridges of an island: first those that lead back
TRY = {u: sorted((b if a == u else a for a, b in BRIDGES if u in (a, b)), key=lambda v, u=u: (v > u, v)) for u in range(1, 11)}


def walk(near, start):
    """Depth-first search: arrival numbers, who came before, side bridges, second numbers, order of leaving, crossings."""
    num, before, side, low, left, crossed, used = {start: 1}, {}, [], {}, [], 0, set()

    def go(u):
        nonlocal crossed
        low[u] = num[u]
        for v in near[u]:
            if frozenset((u, v)) in used:
                continue
            used.add(frozenset((u, v)))
            crossed += 2
            if v in num:
                side.append((u, v))
                low[u] = min(low[u], num[v])
            else:
                num[v], before[v] = len(num) + 1, u
                go(v)
                low[u] = min(low[u], low[v])
        left.append(u)
    go(start)
    return num, before, side, low, left, crossed


NUM, BEFORE, BACK, LOW, LEFT, CROSSED = walk(TRY, 1)
ONLY = [(BEFORE[v], v) for v in BEFORE if LOW[v] > NUM[BEFORE[v]]]


def pieces(points, lines):
    left, out = set(points), []
    while left:
        group = {min(left)}
        while True:
            more = group | {b for a, b in lines if a in group} | {a for a, b in lines if b in group}
            if more == group:
                break
            group = more
        out.append(sorted(group))
        left -= group
    return out


if __name__ == '__main__':
    assert len(BRIDGES) == 13 and all(NUM[v] == v for v in range(1, 11)) and sorted(BACK) == sorted(SIDE)
    assert [(BEFORE[v], v) for v in range(2, 11)] == sorted(THREAD, key=lambda e: e[1]) and CROSSED == 26
    assert LOW == {1: 1, 2: 1, 3: 1, 4: 1, 5: 5, 6: 6, 7: 6, 8: 6, 9: 7, 10: 8} and LEFT == [5, 4, 10, 9, 8, 7, 6, 3, 2, 1]
    assert sorted(ONLY) == [(3, 6), (4, 5)]
    # the bridge from 8 to 10 is crossed from the side of 10; island 10 and then 9, by hand; island 7 is the equal case
    assert (10, 8) in BACK and TRY[8] == [6, 7, 9, 10]
    assert LOW[10] == min(10, 8) and LOW[9] == min(9, 7, LOW[10]) == 7 and LOW[7] == NUM[BEFORE[7]] == 6
    # close each bridge in turn: exactly these two make one more piece, and never more than one more
    for e in BRIDGES:
        p = pieces(range(1, 11), [f for f in BRIDGES if f != e])
        assert len(p) == (2 if e in ONLY else 1)
    assert pieces(range(1, 11), [f for f in BRIDGES if f != (3, 6)]) == [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]
    # each side bridge goes back to an island on the thread between island 1 and here
    for u, v in SIDE:
        w = u
        while w != v:
            w = BEFORE[w]
    # the inner islands: two graph bridges
    inner = ['Boat Net', 'Net Fish', 'Fish Salt', 'Salt Boat', 'Fish Bell', 'Bell Kite', 'Kite Fish',
             'Bell Shell', 'Kite Moss', 'Moss Goat', 'Goat Mill', 'Mill Lamp', 'Lamp Moss']
    inner = [tuple(b.split()) for b in inner]
    pts = sorted({x for b in inner for x in b})
    assert [e for e in inner if len(pieces(pts, [f for f in inner if f != e])) == 2] == [('Bell', 'Shell'), ('Kite', 'Moss')]
    # all graphs with 5 dots: the test finds the same edges as closing, and even numbers leave no graph bridge
    lines = list(combinations(range(1, 6), 2))
    for mask in range(1024):
        es = [e for i, e in enumerate(lines) if mask >> i & 1]
        c = len(pieces(range(1, 6), es))
        slow = {frozenset(e) for e in es if len(pieces(range(1, 6), [f for f in es if f != e])) > c}
        near = {u: [b if a == u else a for a, b in es if u in (a, b)] for u in range(1, 6)}
        if c == 1:
            num, before, _, low, _, _ = walk(near, 1)
            assert slow == {frozenset((before[v], v)) for v in before if low[v] > num[before[v]]}
        if all(len(near[u]) % 2 == 0 for u in near):
            assert not slow
