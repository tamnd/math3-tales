"""What G1 9.2 says about the voice: the halving of the string, its three rules on small palaces, and the lamp that walks away."""
from fractions import Fraction as F
from itertools import chain, combinations, product

PLACE = F(2, 5)              # the mark behind door 1 on which the answers close in
KEYS = (1, 3, 7)             # the doors of the district for which the keeper has his keys
ONE = (F(35, 100), F(45, 100))   # what this district wants at door 1


def halving(place, steps):
    """The questions at door 1 ("in the left half of what is left?"), the answers, and what is left after each."""
    a, b, out = F(0), F(1), []
    for _ in range(steps):
        m = (a + b) / 2
        yes = place < m
        ask = (a, m)
        a, b = (a, m) if yes else (m, b)
        out.append((ask, yes, (a, b)))
    return out


def subsets(points):
    points = list(points)
    return [frozenset(c) for c in chain.from_iterable(combinations(points, n) for n in range(len(points) + 1))]


def voices(points):
    """All sets of questions that get a yes under the three rules of the story, by trying every one of them."""
    space, sets = frozenset(points), subsets(points)
    found = []
    for yes in subsets(sets):
        if (all((s in yes) != (space - s in yes) for s in sets) and all(s & t in yes for s in yes for t in yes)
                and all(t in yes for s in yes for t in sets if s <= t)):
            found.append(yes)
    return found


def limits(yes, points, opens):
    """The places on which the answers close in: each open set round the place gets a yes."""
    return {p for p in points if all(u in yes for u in opens if p in u)}


if __name__ == '__main__':
    table = halving(PLACE, 5)
    assert [row[1] for row in table] == [True, False, False, True, True]
    assert [row[2] for row in table] == [(F(0), F(1, 2)), (F(1, 4), F(1, 2)), (F(3, 8), F(1, 2)), (F(3, 8), F(7, 16)), (F(3, 8), F(13, 32))]
    assert [row[0] for row in table] == [(F(0), F(1, 2)), (F(0), F(1, 4)), (F(1, 4), F(3, 8)), (F(3, 8), F(7, 16)), (F(3, 8), F(13, 32))]
    a, b = table[-1][2]
    assert ONE[0] < a <= PLACE <= b < ONE[1]                       # after five questions the piece lies between 0.35 and 0.45
    # on three points the three rules allow three voices and no more: each of them is the voice of one point
    three = 'abc'
    assert len(voices(three)) == 3 and all(any(frozenset(p) in v for p in three) for v in voices(three))
    # a room with fog: two chairs, open sets nothing and everything. Each voice closes in on both chairs. With a chair and a bed apart it is one
    chairs = ('left', 'right')
    fog, apart = [frozenset(), frozenset(chairs)], subsets(chairs)
    assert all(limits(v, chairs, fog) == set(chairs) for v in voices(chairs))
    assert all(len(limits(v, chairs, apart)) == 1 for v in voices(chairs))
    # the palace of these two rooms: a voice closes in on (p, q) exactly when it closes in on p at door 1 and on q at door 2
    palace = list(product(chairs, chairs))
    boxes = {frozenset(product(u, w)) for u in fog for w in apart}
    opens = {frozenset().union(*c) for c in subsets(boxes)}
    assert len(voices(palace)) == 4
    for v in voices(palace):
        room = [{s for s in subsets(chairs) if frozenset(x for x in palace if x[i] in s) in v} for i in (0, 1)]
        assert limits(v, palace, opens) == set(product(limits(room[0], chairs, fog), limits(room[1], chairs, apart)))
        assert len(limits(v, palace, opens)) == 2                  # the foggy room gives a choice of two
    # the lamp that walks away: resident k has one lamp, at door k. From k = d + 1 on door d is dark, and in no row are all doors dark
    rows = [[int(j == k) for j in range(1, 41)] for k in range(1, 41)]
    assert all(rows[k - 1][d - 1] == 0 for d in range(1, 41) for k in range(d + 1, 41)) and not any(sum(r) == 0 for r in rows)
    # "compact exactly when each ultrafilter converges" is thm:fil-compact-ultrafilters, and the limit in a product is lem:tych-projection of the handbook
