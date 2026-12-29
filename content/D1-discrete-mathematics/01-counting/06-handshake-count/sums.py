"""The numbers of D1 1.6: nine people, fourteen handshakes, seven bridges, a football, and the lamps of the play."""
from itertools import combinations, product

# B Brennisk, K the clerk of the town hall, R and C the row and the column clerk, P the professor, A Alice, O Oliver, W the night watch, D Dallisk, M the mayor
ROOM = 'BKRCPAOWD'
SHAKES = ['BK', 'BM', 'BD', 'KR', 'KW', 'RC', 'RP', 'CP', 'CA', 'PA', 'AO', 'OW', 'OD', 'WD']


def ends(people, shakes):
    return {p: sum(p in s for s in shakes) for p in people}


HANDS = ends(ROOM + 'M', SHAKES)
assert len(set(map(frozenset, SHAKES))) == len(SHAKES) == 14
assert all(HANDS[p] == 3 for p in ROOM) and HANDS['M'] == 1
assert sum(HANDS.values()) == 9*3 + 1 == 28 == 2*14
assert 9*3 == 27 and divmod(27, 2) == (13, 1)
assert sum('M' not in s for s in SHAKES) == 13                      # thirteen ropes with a person at each end
# Without the mayor it is the clerk who has four, and the ends are still 28.
assert HANDS['K'] + HANDS['M'] == 4 and 8*3 + 4 == 28

# The bridges of the old town, by their ends.
BRIDGES = ['MU', 'MU', 'ML', 'ML', 'MG', 'UG', 'LG']
assert sorted(sum(p in b for b in BRIDGES) for p in 'MULG') == [3, 3, 3, 5] and 5+3+3+3 == 14 == 2*7

# The number of odd people is even in each meeting of five people: all 1,024 of them.
PAIRS = list(combinations(range(5), 2))
for pick in product((0, 1), repeat=len(PAIRS)):
    d = ends(range(5), [p for p, on in zip(PAIRS, pick, strict=True) if on])
    assert sum(n % 2 for n in d.values()) % 2 == 0

# Ten people can do it: a ring, and each one with the person opposite.
RING = [(i, (i+1) % 10) for i in range(10)] + [(i, i+5) for i in range(5)]
assert set(ends(range(10), RING).values()) == {3} and len(RING) == 15

# Four people cannot shake 3, 3, 1 and 1 hands, although the sum is 8.
FOUR = list(combinations(range(4), 2))
FOUND = {tuple(sorted(ends(range(4), [p for p, on in zip(FOUR, pick, strict=True) if on]).values())) for pick in product((0, 1), repeat=6)}
assert (1, 1, 3, 3) not in FOUND and 3+3+1+1 == 8 and (1, 1, 1, 3) in FOUND

# Puzzle 1: six people. Puzzle 2: the football. Puzzle 3: seven friends with three letters each.
assert 6*5//2 == 15
SIDES = 12*5 + 20*6
assert SIDES == 180 and SIDES//2 == 90 and SIDES//3 == 60 and 60-90+32 == 2
assert 7*3 % 2 == 1

# The card: 8,513 handshakes have 17,026 hands.
assert 2*8513 == 17026

# The play. Which sets of burning lamps can be put out, if only some pairs can shake hands?
ALL = list(combinations(range(7), 2))
CHAIN = [(i, i+1) for i in range(6)]
ROOMS = list(combinations(range(3), 2)) + list(combinations(range(3, 7), 2))
JOBS = [((1, 4), ALL), ((0, 5), CHAIN), ((1, 3, 6), ALL), ((0, 3, 4, 6), ROOMS)]


def dark(burning, pairs):
    """The smallest number of handshakes that puts out all lamps, or None."""
    best = None
    seen, now = {frozenset(burning)}, {frozenset(burning)}
    for n in range(8):
        if frozenset() in now:
            best = n
            break
        now = {s ^ set(p) for s in now for p in pairs} - seen
        seen |= now
    return best


print('fewest handshakes for the four rooms:', [dark(*j) for j in JOBS])
assert [dark(*j) for j in JOBS] == [1, 5, None, None]
