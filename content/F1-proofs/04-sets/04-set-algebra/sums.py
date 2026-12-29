"""The sums of F1 4.4: the four kinds of cup, the laws, the box of the carter, the puzzles and the play."""
from itertools import product

KINDS = list(product((0, 1), repeat=2))   # (broken, blue)
quonna = [k for k in KINDS if not (k[0] or k[1])]
loxenn = [k for k in KINDS if not k[0] and not k[1]]
oliver = [k for k in KINDS if not k[0] or not k[1]]
stage = [k for k in KINDS if not (k[0] and k[1])]
assert quonna == loxenn == [(0, 0)] and oliver == stage == [(0, 0), (0, 1), (1, 0)] and len(KINDS) == 4

# The letter of the café: fourteen cups, none of them the fourth kind when they were packed.
box = [(1, 0)]*5+[(0, 1)]*6+[(0, 0)]*3
assert len(box) == 14 and all(k in oliver for k in box) and (1, 1) not in oliver

# The box of the carter: nine broken cups, one of them blue too. The blue ones go in, and the blue ones come out.
broken = {('white', i) for i in range(8)} | {('blue', 0)}
blue = {('blue', i) for i in range(6)}
assert len(broken) == 9 and (broken | blue)-blue == broken-blue and len((broken | blue)-blue) == 8

# The laws, for all sets inside a set of three things, and the false law.
SUBSETS = [frozenset(i for i in range(3) if m >> i & 1) for m in range(8)]
X = frozenset(range(3))
for A, B in product(SUBSETS, repeat=2):
    assert X-(A | B) == (X-A) & (X-B) and X-(A & B) == (X-A) | (X-B)
    assert (A | B)-B == A-B and (((A | B)-B == A) == (not A & B)) and (A-B) | B == A | B
for A, B, C in product(SUBSETS, repeat=3):
    assert A & (B | C) == (A & B) | (A & C) and A | (B & C) == (A | B) & (A | C)

# The puzzles.
for p, q in KINDS:
    assert (not (p and q)) == (not p or not q) and (not (p or q)) == (not p and not q) and (not (not p or q)) == bool(p and not q)
A, B = {1, 2, 3}, {3, 4}
assert (A | B)-B == {1, 2} and (A-B) | B == {1, 2, 3, 4}

# The postcard: rain and no wind.
rain, wind = True, False
assert (not rain or not wind) and not (not rain and not wind)

# A gate that says yes only if all wires say no makes not, or and and.
def nor(*w): return not any(w)
for p, q in KINDS:
    assert nor(p) == (not p) and nor(nor(p, q)) == bool(p or q) and nor(nor(p), nor(q)) == bool(p and q)
assert [round(i*2.54) for i in (24, 12.5, 6)] == [61, 32, 15] and round(70.1*0.45359237, 1) == 31.8 and 1850-1347 > 500

# The six sentences of the play, as the cups that they let through: W white, B blue, w white and broken, b blue and broken.
CUP = {'W': (0, 0), 'B': (0, 1), 'w': (1, 0), 'b': (1, 1)}
SENTENCES = [('W', lambda v, u: not (v or u)), ('WBw', lambda v, u: not (v and u)), ('w', lambda v, u: v and not u),
             ('WBw', lambda v, u: not v or not u), ('w', lambda v, u: not (not v or u)), ('W', lambda v, u: not v and not u)]
assert all({c for c, k in CUP.items() if rule(*k)} == set(s) for s, rule in SENTENCES)
assert sum(SENTENCES[i][0] == SENTENCES[j][0] for i in range(6) for j in range(i)) == 3
