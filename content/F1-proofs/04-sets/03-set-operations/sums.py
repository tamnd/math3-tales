"""The sums of F1 4.3: the two rings, the sheets, the formulas, the puzzles and the calls of the play."""
from itertools import product

# The sixteen things of the sideboard, and the two that nobody ordered: (silver, for tea).
THINGS = {'mirror': (1, 0), 'candlestick': (1, 0), 'bell': (1, 0), 'frame': (1, 0), 'spoon': (1, 0),
          'silver teapot': (1, 1), 'milk jug': (1, 1), 'sugar tongs': (1, 1), 'strainer': (1, 1),
          'blue pot': (0, 1), 'white cup': (0, 1), 'red cup': (0, 1), 'caddy': (0, 1), 'kettle': (0, 1), 'sugar bowl': (0, 1), 'green cup': (0, 1),
          'duck': (0, 0), 'roller skates': (0, 0)}
S, T, X = {t for t, v in THINGS.items() if v[0]}, {t for t, v in THINGS.items() if v[1]}, set(THINGS)
assert (len(S), len(T), len(S & T), len(S | T)) == (9, 11, 4, 16) and 9+11-4 == 16 and 9+11 == 20 and 20-16 == 4
assert (len(S-T), len(T-S), len(X-(S | T))) == (5, 7, 2) and len(set(THINGS.values())) == 4
assert not (S-T) & (T-S) and not (S-T) & (S & T) and not (T-S) & (S & T)   # the three boxes and the sign
assert X-S == (T-S) | {'duck', 'roller skates'}

# The secret and the first puzzle.
A, B = {1, 2, 3, 4}, {3, 4, 5}
assert (A & B, A | B, A-B, B-A) == ({3, 4}, {1, 2, 3, 4, 5}, {1, 2}, {5})
A, B = {1, 2, 3, 4, 5}, {4, 5, 6}
assert (A & B, A | B, A-B, B-A) == ({4, 5}, {1, 2, 3, 4, 5, 6}, {1, 2, 3}, {6})

# The class, and the number of places for three rings. Four circles make at most 2 + 2(1 + 2 + 3) places.
assert 28-4 == 24 and 17+13 == 30 and 30-24 == 6
assert len(list(product((0, 1), repeat=3))) == 8 and 2+2*(1+2) == 8 and 2+2*(1+2+3) == 14 < 2**4

# The six calls of the play, as places: L only silver, M both, R only tea, O neither.
PLACE = {'L': (1, 0), 'M': (1, 1), 'R': (0, 1), 'O': (0, 0)}
CALLS = [('M', lambda s, t: s and t), ('LMR', lambda s, t: s or t), ('L', lambda s, t: s and not t), ('RO', lambda s, t: not s),
         ('O', lambda s, t: not (s or t)), ('LR', lambda s, t: (s or t) and not (s and t))]
assert all({p for p, v in PLACE.items() if rule(*v)} == set(places) for places, rule in CALLS)
