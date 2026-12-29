"""The bell of F1 1.2: which states of the two lamps ring, and what cannot be said with one word."""
from itertools import product

ON = (False, True)
STATES = list(product(ON, ON))          # (tea, cake)


def rings(f): return tuple(bool(f(t, c)) for t, c in STATES)


def both(a, b): return a and b
def either(a, b): return a or b


assert sum(rings(both)) == 1 and sum(rings(either)) == 3
assert [s for s in STATES if not either(*s)] == [(False, False)]

# Dovenn's list: a small not before each lamp or none, one of two words, the long not or none
tunes = [rings(lambda t, c, a=a, b=b, w=w, n=n: w(t != a, c != b) != n) for a, b, w, n in product(ON, ON, (both, either), ON)]
assert len(tunes) == 16 and len(set(tunes)) == 8 and {sum(t) for t in tunes} == {1, 3}
assert all(tunes.count(t) == 2 for t in tunes)          # each one has a twin

# one of them, but not both
xor = rings(lambda t, c: (t or c) and not (t and c))
assert xor == (False, True, True, False) and xor not in tunes
assert xor == rings(lambda t, c: (t and not c) or (c and not t))
assert len('Tea or cake, and not both tea and cake'.split()) == 3*len('Tea or cake'.split()) == 9
assert len('Trà hoặc bánh, và không cả trà lẫn bánh'.split()) == 3*len('Trà hoặc bánh'.split()) == 9

# the sign at the crossroads: silent in one state of four
assert [(two, stuck) for two, stuck in STATES if not (two or stuck)] == [(False, False)]

# puzzles: the garden, the dog, and three lamps
assert sum(rings(lambda d, c: not (d and c))) == 3 and sum(rings(lambda d, c: not d and not c)) == 1
assert all(d or not d for d in ON)
three = list(product(ON, repeat=3))
assert sum(any(s) for s in three) == 7 and sum(all(s) for s in three) == 1 and sum(sum(s) == 1 for s in three) == 3


# one card "neither, nor" is enough, if it may be used more than once
def nor(a, b): return not (a or b)


assert rings(lambda t, c: nor(t, t)) == rings(lambda t, c: not t)
assert rings(lambda t, c: nor(nor(t, c), nor(t, c))) == rings(either)
assert rings(lambda t, c: nor(nor(t, t), nor(c, c))) == rings(both)
# the postcard from the ball: 20 masks, 15 hats, 30 guests with one or the other
assert 20+15-30 == 5
