"""The numbers of tale 2.5: the lists of open sets of an island with two lighthouses, two walks, and a board with three fields."""
from itertools import chain, combinations

HOUSES = 'pqrs'
RED, BLUE_ = frozenset('pq'), frozenset('qr')        # the houses from which one sees the red light and the blue light
FIELDS = 'LMR'                                       # left of the bridge, on the bridge, right of the bridge


def subsets(points):
    return [frozenset(c) for c in chain.from_iterable(combinations(points, k) for k in range(len(points) + 1))]


def generated(sets, points):
    """The smallest topology that contains the given sets."""
    out = {frozenset(), frozenset(points), *sets}
    while True:
        more = {op for u in out for v in out for op in (u & v, u | v)} | out
        if more == out:
            return out
        out = more


def topology(family, points):
    return {frozenset(), frozenset(points)} <= family and all(u & v in family and u | v in family for u in family for v in family)


def spells(walk, houses):
    """A walk is a list of (house, start, start is in, end, end is in). The time that is spent in the given houses, joined where nothing is missing."""
    out = []
    for house, a, ain, b, bin_ in walk:
        if house not in houses:
            continue
        if out and out[-1][2] == a and (out[-1][3] or ain):
            out[-1] = (*out[-1][:2], b, bin_)
        else:
            out.append((a, ain, b, bin_))
    return out


def open_time(parts, first=0, last=3):
    """Open in the time from first to last: an end belongs to the set only if it is the end of all time."""
    return all((not ain or a == first) and (not bin_ or b == last) for a, ain, b, bin_ in parts)


CALM = [('p', 0, True, 1, True), ('q', 1, False, 2, False), ('r', 2, True, 3, True)]
HASTY = [('p', 0, True, 1, False), ('q', 1, True, 2, True), ('r', 2, False, 3, True)]
LIST = generated({RED, BLUE_}, HOUSES)


def road_open(fields):
    """Is the inverse image on the road open? The bridge M is the single place 0, and both of its sides belong to L and to R."""
    return 'M' not in fields or {'L', 'R'} <= set(fields)


BOARD = {v for v in subsets(FIELDS) if road_open(v)}

if __name__ == '__main__':
    assert LIST == {frozenset(w) for w in ('', 'q', 'pq', 'qr', 'pqr', 'pqrs')} and len(subsets(HOUSES)) == 16
    # every topology that makes both lights continuous contains this list
    rest = [u for u in subsets(HOUSES) if u not in LIST]
    fit = [LIST | set(more) for more in chain.from_iterable(combinations(rest, k) for k in range(len(rest) + 1))]
    fit = [t for t in fit if topology(t, HOUSES)]
    everything = [{frozenset(), frozenset(HOUSES), RED, BLUE_} | set(m) for m in chain.from_iterable(combinations([u for u in subsets(HOUSES) if u not in ({frozenset(), frozenset(HOUSES), RED, BLUE_})], k) for k in range(13))]
    everything = [t for t in everything if topology(t, HOUSES)]
    assert len(fit) == len(everything) and all(LIST <= t for t in everything)
    print(len(fit), 'lists would do')
    # the calm walk is continuous for the short list, and the hasty walk is not. The two postcards say the same.
    for walk, good in ((CALM, True), (HASTY, False)):
        cards = [open_time(spells(walk, light)) for light in (RED, BLUE_)]
        assert all(cards) == good == all(open_time(spells(walk, u)) for u in LIST)
    assert spells(CALM, RED) == [(0, True, 2, False)] and spells(CALM, BLUE_) == [(1, False, 3, True)]
    assert spells(HASTY, RED) == [(0, True, 2, True)] and spells(HASTY, BLUE_) == [(1, True, 3, True)]
    assert not all(open_time(spells(CALM, u)) for u in subsets(HOUSES))      # with all sixteen sets the calm walk is torn too
    # the board
    assert BOARD == {frozenset(w) for w in ('', 'L', 'R', 'LR', 'LMR')} and topology(BOARD, FIELDS)
    assert not any(topology(BOARD | {v}, FIELDS) and road_open(v) for v in subsets(FIELDS) if v not in BOARD)
    # question 1: only the red light. Question 2: a road that is cut at 0, with 0 on the right part
    assert generated({RED}, HOUSES) == {frozenset(w) for w in ('', 'pq', 'pqrs')}
    # that g is continuous exactly when each postcard is, for all spaces, are the theorems thm:tmap-initial-universal and
    # thm:tmap-final-universal of the handbook, section 2.5
    print('ok')
