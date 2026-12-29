"""The days of F1 1.3: which kind of day breaks the word of an "if", of its reverse and of an "if and only if"."""
from itertools import product

ON = (True, False)
DAYS = list(product(ON, ON))            # (rain, water on the road)


def implies(p, q): return not (p and not q)


# the sign: if it rains, the road is flooded
assert [d for d in DAYS if not implies(*d)] == [(True, False)]
# the day of Oliver is sunny and wet, and it breaks only the reversed sign and the dear one
sunny_wet = (False, True)
assert implies(*sunny_wet) and not implies(sunny_wet[1], sunny_wet[0]) and sunny_wet[0] != sunny_wet[1]
assert [d for d in DAYS if d[0] != d[1]] == [(True, False), (False, True)]
assert all((p == q) == (implies(p, q) and implies(q, p)) for p, q in DAYS)

# what Oliver wrote, "the sign lies", is false. With a false first half in front of it the whole is true
lies, never_wrong = False, False
assert implies(never_wrong, lies) and not implies(True, lies)

# puzzles: the night bell. Rule 1: if somebody rings, I open. Rule 2: I open only if somebody rings
nights = list(product(ON, ON))          # (rings, opens)
assert [n for n in nights if not implies(n[0], n[1])] == [(True, False)]
assert [n for n in nights if not implies(n[1], n[0])] == [(False, True)]
# puzzle 2: three odd sentences
assert (implies(2+2 == 5, False), implies(2+2 == 4, 2+2 == 5), implies(False, 2+2 == 4)) == (True, False, True)
# if n > 2, then n*n > 4: it holds for each whole number, and three rows of the table are used
assert all(implies(n > 2, n*n > 4) for n in range(-1000, 1001))
assert {(n > 2, n*n > 4) for n in range(-10, 11)} == {(True, True), (False, True), (False, False)}
assert (3*3, 1*1, (-3)*(-3)) == (9, 1, 9)
# the reverse fails: for -3 the square is large and the number is not
assert not implies((-3)**2 > 4, -3 > 2)
