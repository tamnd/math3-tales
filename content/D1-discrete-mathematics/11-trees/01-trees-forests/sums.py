"""The numbers of D1 11.1: seven islands, six cables, and the count of parts."""
from itertools import combinations

ISLES = 'ABCDEFG'
WEEK = ['CF', 'AB', 'FG', 'DE', 'BE', 'EF']  # one cable on each evening from Monday to Saturday
SEVENTH = 'AD'
WRONG = ['AB', 'BE', 'DE', 'AD', 'CF', 'FG']  # six cables for seven islands, and two parts


def parts(isles, cables):
    """The connected parts, each one as a sorted text."""
    group = {v: {v} for v in isles}
    for a, b in cables:
        if group[a] is not group[b]:
            group[a] |= group[b]
            for v in group[b]:
                group[v] = group[a]
    return sorted({''.join(sorted(g)) for g in group.values()})


def spare(isles, cables):
    """How many cables were laid inside one part, in this order."""
    return sum(len(parts(isles, cables[:i])) == len(parts(isles, cables[:i + 1])) for i in range(len(cables)))


def ways(cables, a, b, seen=''):
    """All ways from a to b that visit no island twice."""
    if a == b:
        return [seen + b]
    out = []
    for c in cables:
        if a in c:
            n = c.replace(a, '')
            if n not in seen + a:
                out += ways(cables, n, b, seen + a)
    return out


def lit(cables):
    return next(p for p in parts(ISLES, cables) if 'F' in p)


TABLE = [(c, len(parts(ISLES, WEEK[:i + 1])), lit(WEEK[:i + 1])) for i, c in enumerate(WEEK)]


def small_graphs(n):
    pairs = [a + b for a, b in combinations(ISLES[:n], 2)]
    for m in range(len(pairs) + 1):
        for cables in combinations(pairs, m):
            yield ISLES[:n], cables


if __name__ == '__main__':
    assert TABLE == [('CF', 6, 'CF'), ('AB', 5, 'CF'), ('FG', 4, 'CFG'), ('DE', 3, 'CFG'), ('BE', 2, 'CFG'), ('EF', 1, 'ABCDEFG')]
    assert spare(ISLES, WEEK) == 0 and spare(ISLES, WEEK + [SEVENTH]) == 1
    assert ways(WEEK, 'A', 'D') == ['ABED'] and len(ways(WEEK + [SEVENTH], 'A', 'D')) == 2
    assert parts(ISLES, [c for c in WEEK if c != 'BE']) == ['AB', 'CDEFG']
    # with the seventh cable only three of the seven cables are still needed
    seven = WEEK + [SEVENTH]
    assert [c for c in seven if len(parts(ISLES, [d for d in seven if d != c])) == 2] == ['CF', 'FG', 'EF']
    assert parts(ISLES, WRONG) == ['ABDE', 'CFG'] and len(WRONG) == 6 and lit(WRONG) == 'CFG'
    assert 20 - 17 == 3 and 50 - 42 == 8
    # all graphs with up to 5 dots: the rule, and any two of the three signs give the third
    for n in range(1, 6):
        for isles, cables in small_graphs(n):
            c, m, w = len(parts(isles, cables)), len(cables), spare(isles, cables)
            assert c == n - m + w
            ring = any(len(ways([d for d in cables if d != e], *e)) for e in cables)
            assert ring == (w > 0)
            signs = [c == 1, not ring, m == n - 1]
            assert sum(signs) != 2
            tree = all(signs)
            one_way = all(len(ways(cables, a, b)) == 1 for a, b in combinations(isles, 2))
            assert tree == one_way
            if n > 1:
                needed = c == 1 and all(len(parts(isles, [d for d in cables if d != e])) == 2 for e in cables)
                assert tree == needed
    print('ok')
