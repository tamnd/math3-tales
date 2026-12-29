"""Every number of D1 1.1 that a reader can check. The seven bridges are a list of pairs of town parts."""
from itertools import permutations

BRIDGES = {'mu1': 'MU', 'mu2': 'MU', 'ml1': 'ML', 'ml2': 'ML', 'mg': 'MG', 'ug': 'UG', 'lg': 'LG'}
assert len(BRIDGES) == 7
assert [sum(p in b for b in BRIDGES.values()) for p in 'MULG'] == [5, 3, 3, 3]


def walk(start, crossed):
    """Follow the bridges in this order; return the last part and the bridges that nobody has crossed."""
    at = start
    for b in crossed:
        assert at in BRIDGES[b], b
        at = BRIDGES[b].replace(at, '')
    assert len(set(crossed)) == len(crossed)
    return at, set(BRIDGES) - set(crossed)


FIRST = ('M', ['mu1', 'mu2', 'ml1', 'ml2', 'mg', 'ug'])
SECOND = ('M', ['mg', 'lg', 'ml1', 'mu1', 'mu2', 'ml2'])
assert walk(*FIRST) == ('U', {'lg'})                         # one walnut left, and the walker cannot go on
assert walk(*SECOND) == ('L', {'ug'})
for walked in (FIRST, SECOND):
    end, left = walk(*walked)
    assert not any(end in BRIDGES[b] for b in left)


def longest(at, used):
    return max([1 + longest(e.replace(at, ''), used | {b}) for b, e in BRIDGES.items() if b not in used and at in e], default=0)


assert max(longest(p, frozenset()) for p in 'MULG') == 6     # nobody can do all the seven

gone = range(15, 41)                                         # the planks 15 to 40
assert len(gone) == 40 - 15 + 1 == 26 and 40 - 15 == 25
assert {k: k - 14 for k in gone} == dict(zip(gone, range(1, 27), strict=True))
assert list(gone)[25 - 1] == 39                              # with 25 planks the last one laid is number 39

lamps = range(7)
assert all(len(set(range(8)) - set(hooks)) == 1 for hooks in permutations(range(8), 7) if lamps)

assert len(range(38, 63)) == 62 - 38 + 1 == 25               # puzzle 1
assert len(range(0, 61, 5)) == 13 and 60 // 5 == 12          # puzzle 2: a bridge and a round pond
sevens = [k for k in range(100, 201) if k % 7 == 0]          # puzzle 3
assert (sevens[0], sevens[-1], len(sevens)) == (105, 196, 14) and 7 * 15 == 105 and 7 * 28 == 196 and 28 - 15 + 1 == 14

assert 6 - 1 == 5 and 12 - 1 == 11 and 2 * 5 + 1 == 11       # the columns of Vitruvius
