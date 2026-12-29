"""The numbers of D1 5.1: wet, torn and walked on."""
from itertools import combinations, product

# How many letters lie in each part of the three rings: (wet, torn, footprints).
PART = {(1, 0, 0): 30, (0, 1, 0): 20, (0, 0, 1): 10, (1, 1, 0): 40, (1, 0, 1): 12, (0, 1, 1): 8, (1, 1, 1): 20, (0, 0, 0): 20}
LETTERS = [p for p, n in PART.items() for _ in range(n)]


def on(*lists): return sum(all(x[i] for i in lists) for x in LETTERS)


assert len(LETTERS) == 160 and (on(0), on(1), on(2)) == (102, 88, 50)
# Two rings: 42 only wet, 60 both, 28 only torn, 30 outside.
assert on(0, 1) == 60 and 102-60 == 42 and 88-60 == 28 and 42+60+28 == 130 == 102+88-60 and 160-130 == 30 and 190-160 == 30 and 190-60 == 130
# Three rings.
assert (on(0, 2), on(1, 2), on(0, 1, 2)) == (32, 28, 20) and 102+88+50 == 240 and 60+32+28 == 120
assert 240-120 == 120 < 130 and 120+20 == 140 == sum(any(x) for x in LETTERS) and 160-140 == 20 and 190-140 == 50 and 130+10 == 140
# The slips on one letter with one, two and three faults: before, after the pairs, after the three.
for x in product((0, 1), repeat=3):
    m = sum(x); one = m; two = m-sum(a and b for a, b in combinations(x, 2)); three = two+(m == 3)
    assert (one, two, three) == {0: (0, 0, 0), 1: (1, 1, 1), 2: (2, 1, 1), 3: (3, 0, 1)}[m]


def goal(f):  # the play: slips for each list, for each pair and for all three
    return {(a, b, c) for a in range(-4, 5) for b in range(-4, 5) for c in range(-4, 5) if all(m*a+[0, 0, 1, 3][m]*b+(m == 3)*c == f(m) for m in range(4))}


assert goal(lambda m: m > 0) == {(1, -1, 1)} and goal(lambda m: m > 1) == {(0, 1, -2)} and goal(lambda m: m == 1) == {(1, -2, 3)}

# The secret and the puzzles.
def by(*ds): return sum(any(n % d == 0 for d in ds) for n in range(1, 101))


assert by(2, 3) == 67 == 50+33-16 and by(4, 6) == 33 == 25+16-8 and 100//24 == 4 and 100//12 == 8
assert 102+88-160 == 30 and min(102, 88) == 88 and by(2, 3, 5) == 74 == 50+33+20-16-10-6+3 and 100-74 == 26
# The cards: Carroll's pensioners.
assert 70+75+80+85 == 310 == 3*100+10
