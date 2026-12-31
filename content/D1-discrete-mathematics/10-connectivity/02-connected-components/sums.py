"""The numbers of D1 10.2: the ferry stops, the groups while the bridges are built, and the nine islands in the fog."""
from itertools import combinations

STOPS = 'ABCDEFGHIJ'
BRIDGES = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'HI']
NINE = [p for p in combinations('ABCDE', 2)][:9]
SHOUTS = [4, 5, 4, 4, 6, 4, 4, 5, 4]


def groups(points, lines):
    """The connected components, each as a sorted list."""
    left, out = list(points), []
    while left:
        group, todo = {left[0]}, [left[0]]
        while todo:
            x = todo.pop()
            for a, b in lines:
                for u, v in ((a, b), (b, a)):
                    if u == x and v not in group:
                        group.add(v)
                        todo.append(v)
        out.append(sorted(group))
        left = [p for p in left if p not in group]
    return out


COUNT = [len(groups(STOPS, BRIDGES[:k])) for k in range(len(BRIDGES) + 1)]
FIVES = [p for g in (range(5), range(5, 10)) for p in combinations(g, 2)]


def degrees(n, lines):
    return [sum(v in e for e in lines) for v in range(n)]


def some_graph(shouts):
    """A graph with these numbers of bridges, made by the greedy method, or None."""
    left, lines = {i: d for i, d in enumerate(shouts)}, []
    while any(left.values()):
        u = max(left, key=left.get)
        d = left.pop(u)
        near = sorted(left, key=left.get, reverse=True)[:d]
        for v in near:
            if left[v] == 0:
                return None
            left[v] -= 1
            lines.append((u, v))
    return lines


if __name__ == '__main__':
    assert groups(STOPS, BRIDGES) == [list('ABCD'), list('EFG'), list('HI'), ['J']]
    assert COUNT == [10, 9, 8, 7, 7, 6, 5, 4]
    assert len(STOPS) - len(BRIDGES) == 3 <= 4
    assert len(NINE) == 9 and len(groups(STOPS, NINE)) == 6 and len(list(combinations('ABCDE', 2))) == 10
    # three more bridges join the four groups, and no two bridges do
    assert len(groups(STOPS, BRIDGES + ['DE', 'GH', 'IJ'])) == 1
    pairs = list(combinations(STOPS, 2))
    assert all(len(groups(STOPS, BRIDGES + [p, q])) > 1 for p, q in combinations(pairs, 2))
    # the nine shouts are possible, the sum is even, and each such map is in one piece
    assert sum(SHOUTS) == 40 and min(SHOUTS) == 4 and len(SHOUTS) == 9
    g = some_graph(SHOUTS)
    assert g and sorted(degrees(9, g)) == sorted(SHOUTS) and len(groups(range(9), g)) == 1 and len(g) == 20
    assert degrees(10, FIVES) == [4] * 10 and len(groups(range(10), FIVES)) == 2
    # all graphs with at most 6 dots: c >= n - m, and enough neighbours for everybody means one piece
    for n in range(1, 7):
        lines = list(combinations(range(n), 2))
        for mask in range(2 ** len(lines)):
            e = [x for i, x in enumerate(lines) if mask >> i & 1]
            d = degrees(n, e)
            if len(e) < n or 2 * min(d) >= n - 1:
                c = len(groups(range(n), e))
                assert c >= n - len(e)
                if 2 * min(d) >= n - 1:
                    assert c == 1
    # a ring of six is in one piece, although each island has only 2 bridges and the rule asks for 3
    ring = [(i, (i + 1) % 6) for i in range(6)]
    assert degrees(6, ring) == [2] * 6 and 2 * 2 < 6 - 1 <= 2 * 3 and len(groups(range(6), ring)) == 1
    # question 2: six islands with two bridges each can be two rings
    two = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]
    assert degrees(6, two) == [2] * 6 and len(groups(range(6), two)) == 2
