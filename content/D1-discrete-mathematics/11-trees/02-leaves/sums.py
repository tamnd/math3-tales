"""The numbers of D1 11.2: the ends of a net, the order of going, two colours, and the coins."""
from itertools import combinations

ISLES = 'ABCDEFG'
NET = ['AB', 'BE', 'DE', 'EF', 'CF', 'FG']
ORDER = 'DABECG'  # the order of going, and Fyr stays
# the net with 12 dots: joined as a list, and the degrees come from it
TWELVE = [(0, 1), (0, 2), (0, 3), (3, 4), (3, 5), (5, 6), (6, 7), (6, 8), (6, 9), (9, 10), (9, 11)]
PROPANE = ('CCCHHHHHHHH', [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (2, 8), (2, 9), (2, 10)])


def degree(cables, v):
    return sum(v in c for c in cables)


def one_piece(isles, cables):
    seen, todo = set(), list(isles[:1])
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo += [w for c in cables if v in c for w in c if w != v]
    return len(seen) == len(isles)


def reach(cables, start='F'):
    return ''.join(v for v in ISLES if way(cables, start, v))


def way(cables, a, b, seen=()):
    """The way from a to b in a net without a ring, as a list, or None."""
    if a == b:
        return [a]
    for c in cables:
        if a in c:
            n = c[1] if c[0] == a else c[0]
            if n not in seen:
                rest = way(cables, n, b, (*seen, a))
                if rest:
                    return [a, *rest]
    return None


def steps():
    """The nets that are left while the islands go, and the number of cables at the island that goes."""
    cables, out = list(NET), []
    for v in ORDER:
        out.append((v, degree(cables, v), next(c for c in cables if v in c)))
        cables = [c for c in cables if v not in c]
    return out


def colours():
    """Fyr is red. The others come back, and each one takes the other colour of its only neighbour."""
    lamp = {'F': 'red'}
    for v, _, cable in reversed(steps()):
        lamp[v] = 'white' if lamp[cable.replace(v, '')] == 'red' else 'red'
    return lamp


DEGREES = {v: degree(NET, v) for v in ISLES}
LAMPS = colours()


def trees(n):
    """All trees on the dots 0 to n - 1."""
    dots = list(range(n))
    for cables in combinations(list(combinations(dots, 2)), n - 1):
        if one_piece(dots, cables):
            yield dots, cables


if __name__ == '__main__':
    assert DEGREES == dict(A=1, B=2, C=1, D=1, E=3, F=3, G=1) and sum(DEGREES.values()) == 12 == 2 * 6
    assert reach([c for c in NET if c != 'EF']) == 'CFG'
    assert steps() == [('D', 1, 'DE'), ('A', 1, 'AB'), ('B', 1, 'BE'), ('E', 1, 'EF'), ('C', 1, 'CF'), ('G', 1, 'FG')]
    longest = max((way(NET, a, b) for a, b in combinations(ISLES, 2)), key=len)
    assert len(longest) == 5 and [w for a, b in combinations(ISLES, 2) if len(w := way(NET, a, b)) == 5] == [list('ABEFC'), list('ABEFG')]
    assert LAMPS == dict(F='red', G='white', C='white', E='white', B='red', A='white', D='red')
    assert all(LAMPS[a] != LAMPS[b] for a, b in NET)
    d = [degree(TWELVE, v) for v in range(12)]
    assert one_piece(list(range(12)), TWELVE) and sorted(d) == [1] * 7 + [2] + [3, 3, 3, 4]
    assert 2 + 1 + 1 + 1 + 2 == 7 and sum(d) == 22
    atoms, bonds = PROPANE
    assert all(degree(bonds, i) == (4 if a == 'C' else 1) for i, a in enumerate(atoms)) and atoms.count('H') == 8 == 2 * 3 + 2
    assert 2 * 8 + 2 == 18 and 2 * 60 + 2 == 122
    # all trees with 2 to 6 dots
    for n in range(2, 7):
        most = 0
        for dots, cables in trees(n):
            deg = [degree(cables, v) for v in dots]
            leaves = [v for v in dots if deg[v] == 1]
            assert len(leaves) >= 2 and len(leaves) == 2 + sum(k - 2 for k in deg if k >= 3)
            assert (len(leaves) == 2) == (max(deg) <= 2)
            for v in leaves:
                assert one_piece([w for w in dots if w != v], [c for c in cables if v not in c])
            for v in dots:
                assert v in leaves or not one_piece([w for w in dots if w != v], [c for c in cables if v not in c])
            paint = [p for p in range(2 ** n) if all((p >> a & 1) != (p >> b & 1) for a, b in cables)]
            assert len(paint) == 2
            most = max(most, len(leaves))
        assert most == (n - 1 if n > 2 else 2)
    # question 1: three of 3 and two of 4
    assert 2 + 3 * 1 + 2 * 2 == 9 and 9 + 5 == 14 and 9 + 3 * 3 + 2 * 4 == 2 * 13
    print('ok')
