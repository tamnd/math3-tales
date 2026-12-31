"""The numbers of tale 12.3: the tin tiger on its ring, the classes of Oliver's board, and the lengths of the ways back."""
from math import gcd

RING = {'tea': ('kite', 'ferry'), 'kite': ('tea', 'orchard'), 'orchard': ('kite', 'ferry'), 'ferry': ('orchard', 'tea')}
TOWN = {'garden': ('garden', *RING), **{p: ('garden', *q) for p, q in RING.items()}}
AWAKE = {'garden': tuple(RING), **{p: ('garden', *q) for p, q in RING.items()}}     # a tiger that may never stay in the garden
BOARD = {'gate': ('stairs', 'pond'), 'stairs': ('gate', 'stairs', 'cake'), 'pond': ('boat',), 'boat': ('pond', 'boat'), 'cake': ('cake',)}
TOURS = {0: (1, 4), 1: (2,), 2: (3,), 3: (0,), 4: (5,), 5: (6,), 6: (7,), 7: (8,), 8: (0,)}  # a round of 4 streets and one of 6
DAYS = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
SEEN = ('tea', 'kite', 'orchard', 'ferry', 'tea')     # what the brother saw last week, from Monday to Friday


def reach(rule, start, steps):
    """The places where the walk can be after so many steps."""
    here = {start}
    for _ in range(steps):
        here = {q for p in here for q in rule[p]}
    return here


def back(rule, start, longest=30):
    """The lengths of all ways back to the start, up to a longest one."""
    return [n for n in range(1, longest + 1) if start in reach(rule, start, n)]


def period(rule, start):
    return gcd(*back(rule, start))


def sees(rule, start):
    """All places to which some way leads."""
    return set().union(*(reach(rule, start, n) for n in range(len(rule) + 1)))


def classes(rule):
    return {frozenset(q for q in sees(rule, p) if p in sees(rule, q)) for p in rule}


DOORS = [(DAYS[n % 7], reach(RING, 'tea', n)) for n in range(11)]   # from Monday of last week to today, a Thursday


if __name__ == '__main__':
    assert all(b in RING[a] for a, b in zip(SEEN, SEEN[1:], strict=False))
    assert [d for d, doors in DOORS if 'orchard' in doors][:3] == ['Wed', 'Fri', 'Sun'] and DOORS[10] == ('Thu', {'tea', 'orchard'})
    assert DOORS[2][1] == {'tea', 'orchard'} and DOORS[9] == ('Wed', {'kite', 'ferry'}) and DOORS[3][1] == {'kite', 'ferry'}
    assert back(RING, 'tea')[:4] == [2, 4, 6, 8] and period(RING, 'tea') == 2
    assert back(AWAKE, 'tea')[:5] == [2, 3, 4, 5, 6] and period(AWAKE, 'tea') == 1 == period(AWAKE, 'garden')
    assert back(TOWN, 'garden')[0] == 1 and all(period(TOWN, p) == 1 for p in TOWN)
    assert back(TOURS, 0)[:4] == [4, 6, 8, 10] and period(TOURS, 0) == 2 and {period(TOURS, p) for p in TOURS} == {2}
    assert all(reach(TOWN, p, n) == set(TOWN) for p in TOWN for n in (2, 3, 4, 5)) and reach(TOWN, 'tea', 1) != set(TOWN)
    assert classes(BOARD) == {frozenset({'gate', 'stairs'}), frozenset({'pond', 'boat'}), frozenset({'cake'})}
    assert classes(TOWN) == {frozenset(TOWN)} and classes(RING) == {frozenset(RING)}
    assert 'cake' not in sees(BOARD, 'pond') and sees(BOARD, 'gate') == set(BOARD) and period(BOARD, 'pond') == 1 == period(BOARD, 'gate')
    print('ok')
