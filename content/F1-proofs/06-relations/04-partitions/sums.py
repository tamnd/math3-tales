"""The numbers of F1 6.4: the cuts of a cake with thirteen figures, the squares in the table, and the five cuts for three."""
from itertools import combinations, product

GUILDS = [(0, 4, 8, 12), (1, 5, 9), (2, 6, 10), (3, 7, 11)]
RING = [n for g in GUILDS for n in g]  # the order of the figures round the cake
CHOIR, BRIGADE = {1, 9, 5}, {5, 6, 2}


def cuts(things):
    """All partitions of a list."""
    if not things:
        yield []
        return
    first, rest = things[0], things[1:]
    for p in cuts(rest):
        yield [(first,)] + p
        for i, piece in enumerate(p):
            yield p[:i] + [(first,) + piece] + p[i + 1:]


def pairs(cut):
    return {(a, b) for piece in cut for a in piece for b in piece}


def classes(relation, things):
    return {frozenset(x for x in things if (a, x) in relation) for a in things}


def equivalence(r, things):
    return all((a, a) in r for a in things) and all((b, a) in r for a, b in r) and all((a, d) in r for a, b in r for c, d in r if b == c)


THREE = sorted((sorted(tuple(sorted(p)) for p in c) for c in cuts([1, 2, 3])), key=lambda c: (max(map(len, c)), c))
BELL = [1]
row = [1]
for _ in range(13):
    new = [row[-1]]
    for v in row:
        new.append(new[-1] + v)
    row = new
    BELL.append(row[0])

if __name__ == '__main__':
    town = range(13)
    r = pairs(GUILDS)
    assert len(r) == 4 * 4 + 3 * 3 + 3 * 3 + 3 * 3 == 43 and 13 * 13 == 169
    assert equivalence(r, town) and classes(r, town) == {frozenset(g) for g in GUILDS}
    assert r == {(a, b) for a in town for b in town if (a - b) % 4 == 0}
    s = pairs([CHOIR, BRIGADE])
    assert CHOIR & BRIGADE == {5} and (1, 5) in s and (5, 6) in s and (1, 6) not in s
    cells = list(product((1, 2, 3), repeat=2))
    good = [set(x) for k in range(10) for x in combinations(cells, k) if equivalence(set(x), (1, 2, 3))]
    assert 2 ** len(cells) == 512 and len(good) == len(THREE) == 5 and all(pairs(c) in good for c in THREE)
    assert [max(map(len, c)) for c in THREE] == [1, 2, 2, 2, 3]
    assert [len(list(cuts(list(range(n))))) for n in range(1, 8)] == BELL[1:8] and BELL[1:6] == [1, 2, 5, 15, 52]
    assert BELL[11] == 678570 and BELL[13] == 27644437
    assert sorted(pairs([(1, 2), (3,)])) == [(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)]
    print('ok')
