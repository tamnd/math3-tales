"""The nights of F1 1.4: which sentences are false on the same nights, for the four relatives of an "if" and for its "or"."""
from itertools import product

ROWS = list(product((True, False), repeat=2))       # (points stuck, lamp burns)


def imp(p, q): return not (p and not q)


def bad(f): return [r for r in ROWS if not f(*r)]


old = bad(lambda p, q: imp(p, q))                    # if stuck, then lamp
oliver = bad(lambda p, q: imp(q, p))                 # if lamp, then stuck
alice = bad(lambda p, q: imp(not p, not q))          # if not stuck, then no lamp
twin = bad(lambda p, q: imp(not q, not p))           # if no lamp, then not stuck
assert old == twin == [(True, False)] and oliver == alice == [(False, True)]
# Thursday at noon: free points and a burning lamp. The old sign and the twin hold, the two new ones do not
thursday = (False, True)
assert thursday in oliver and thursday in alice and thursday not in old and thursday not in twin

# the board in the middle: platform 2 or stuck, and its twin with an if
assert all((two or stuck) == imp(not stuck, two) == imp(not two, stuck) for two, stuck in ROWS)
assert all(imp(p, q) == ((not p) or q) for p, q in ROWS)

# De Morgan, and the sixteen sentences of 1.2, which are only eight, each of them two times
assert all((not (p or q)) == ((not p) and (not q)) and (not (p and q)) == ((not p) or (not q)) for p, q in ROWS)
songs = {}
for a, b, long, word in product((0, 1), (0, 1), (0, 1), ('and', 'or')):
    song = tuple(((p ^ a and q ^ b) if word == 'and' else (p ^ a or q ^ b)) ^ long for p, q in ROWS)
    songs.setdefault(tuple(map(bool, song)), []).append((a, b, long, word))
assert len(songs) == 8 and all(len(v) == 2 for v in songs.values())

# puzzle 1: divisible by 4 and even
N = range(1, 1000)
four, even = (lambda n: n % 4 == 0), (lambda n: n % 2 == 0)
assert all(imp(four(n), even(n)) for n in N) and all(imp(not even(n), not four(n)) for n in N)
assert next(n for n in N if not imp(even(n), four(n))) == next(n for n in N if not imp(not four(n), not even(n))) == 2
# puzzle 2: the pantry with butter and jam
rooms = ROWS
assert [r for r in rooms if not (r[0] or r[1])] == [(False, False)] and len([r for r in rooms if not (r[0] and r[1])]) == 3
