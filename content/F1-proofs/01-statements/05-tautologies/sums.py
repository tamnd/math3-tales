"""The nights of F1 1.5: all 48 of them, the signs, the chains that break and the chains that hold."""
from itertools import product


def imp(p, q): return not (p and not q)


# a night: the platform, points stuck, lamp burns, stove of platform 1 lit, wind from the north
NIGHTS = list(product((1, 2, 3), *[(True, False)]*4))
assert len(NIGHTS) == 48


def signs(t, stuck, lamp, stove, north):
    left, first, middle, right = imp(t == 1, stove), imp(stuck, lamp), t == 2 or stuck, imp(north, t != 3)
    # the sawn sign and the one of Edmund say the same as their twins
    assert first == imp(not lamp, not stuck) and middle == imp(not stuck, t == 2)
    return left and first and middle and right


TRUE = [n for n in NIGHTS if signs(*n)]


def breaks(fact, end): return [n for n in TRUE if fact(*n) and not end(*n)]


CHAINS = {
    'stove lit, so 1': breaks(lambda t, s, la, st, no: st, lambda t, *_: t == 1),
    'no north wind, so 3': breaks(lambda t, s, la, st, no: not no, lambda t, *_: t == 3),
    'stove cold, so not 1': breaks(lambda t, s, la, st, no: not st, lambda t, *_: t != 1),
    'lamp burns, so stuck': breaks(lambda t, s, la, st, no: la, lambda t, s, *_: s),
    'north wind, so not 3': breaks(lambda t, s, la, st, no: no, lambda t, *_: t != 3),
    'lamp dark, so 2': breaks(lambda t, s, la, st, no: not la, lambda t, *_: t == 2)}
assert [bool(v) for v in CHAINS.values()] == [True, True, False, True, False, False]

# the night of Alice against the chain of Oliver, and the night of Oliver against the chain of Alice
stockings, west = (2, False, False, True, False), (1, True, True, True, False)
assert stockings in CHAINS['stove lit, so 1'] and west in CHAINS['no north wind, so 3']
# with the lit stove and the wind from the west alone, all three platforms are still open. This is the low point
assert {n[0] for n in TRUE if n[3] and not n[4]} == {1, 2, 3}
# and with the dark lamp only one is left
assert {n[0] for n in TRUE if not n[2]} == {2}
# Oliver looks for a night: another platform needs stuck points, and stuck points need a burning lamp
assert all(n[1] and n[2] for n in TRUE if n[0] != 2)

# the paper in the hat: forgiven, letter
ROWS = list(product((True, False), repeat=2))
assert all(not f for f, w in ROWS if imp(f, w) and not w)
assert len([r for r in ROWS if imp(*r) and not r[1]]) == 1

# the four forms, and the chain rule on eight rows
assert all(q for p, q in ROWS if imp(p, q) and p) and all(not p for p, q in ROWS if imp(p, q) and not q)
assert [(p, q) for p, q in ROWS if imp(p, q) and q and not p] == [(p, q) for p, q in ROWS if imp(p, q) and not p and q] == [(False, True)]
assert all(imp(p, r) for p, q, r in product((True, False), repeat=3) if imp(p, q) and imp(q, r))
# or, not, and; a sentence that is true in every row, and one that is never true
assert all(q for p, q in ROWS if (p or q) and not p) and all(p or not p for p in (True, False)) and not any(p and not p for p in (True, False))
# puzzle 3: one of the two ways round always holds
assert all(imp(p, q) or imp(q, p) for p, q in ROWS)

# the four cards: turn those whose hidden side can break the rule "vowel, then even"
def turn(card):
    hidden = [(card, x) for x in '1234567890'] if card.isalpha() else [(x, card) for x in 'ABCDEFGHIKLMNOPRSTU']
    return any(not imp(v in 'AEIOU', int(n) % 2 == 0) for v, n in hidden)


assert [c for c in 'EK47' if turn(c)] == ['E', '7']
print(len(TRUE), 'nights with four true signs;', {k: len(v) for k, v in CHAINS.items()})
