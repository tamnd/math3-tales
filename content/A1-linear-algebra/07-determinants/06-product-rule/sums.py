"""The numbers of A1 7.6: the board in two gates, the ten years of the hill, and the way back."""
import runpy
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from pathlib import Path


def det(m):
    """The determinant by the doors along the row with the most noughts."""
    if not m:
        return 1
    i = min(range(len(m)), key=lambda r: sum(x != 0 for x in m[r]))
    return sum((-1)**(i+j)*x*det([[y for t, y in enumerate(r) if t != j] for s, r in enumerate(m) if s != i]) for j, x in enumerate(m[i]) if x)


def mul(a, b):
    """The table of the way first through b, then through a."""
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def stairs(m):
    """How many cupboards the hall of this table has, if on each floor one takes the row with the most noughts."""
    if not m:
        return 1
    i = min(range(len(m)), key=lambda r: sum(x != 0 for x in m[r]))
    return sum(stairs([[y for t, y in enumerate(r) if t != j] for s, r in enumerate(m) if s != i]) for j, x in enumerate(m[i]) if x)


# ---- the goose board: first the gate 6, then the gate 2
A, B = [[2, 0], [0, 3]], [[1, 1], [0, 2]]
assert det(A) == 6 and det(B) == 2
assert mul(B, A) == [[2, 3], [0, 6]] and det(mul(B, A)) == 12
assert mul(A, B) == [[2, 2], [0, 6]] and det(mul(A, B)) == 12
assert mul(A, B) != mul(B, A) and 6+2 == 8 != 12

# ---- the rule for all pairs of small tables
small = [[[a, b], [c, d]] for a, b, c, d in product(range(-2, 3), repeat=4)]
assert all(det(mul(p, q)) == det(p)*det(q) for p in small for q in small[::7])

# ---- ten springs: (stake that swells, how much, slides), and "13-" means: row 1 loses one times stake 3
YEARS = [
    (7, 1, '10+ 13+ 15- 18- 19- 25- 28+ 40+ 45- 48- 49- 60- 63- 65+ 68+ 69+ 78+'),
    (5, 1, '10+ 13- 18+ 20+ 23- 29- 40+ 43- 46- 49- 50- 56+ 58+ 70+ 78+ 79+'),
    (3, 2, '01- 06+ 37- 41- 42- 47+ 86+ 91+'),
    (6, 1, '12- 16+ 18+ 30+ 36- 52+ 56- 58- 59+ 70+ 79-'),
    (4, -1, '10- 13+ 14- 19+ 50- 52+ 53- 59- 60- 62+ 69+ 72+ 83+'),
    (4, 1, '02+ 04+ 08+ 36- 52- 56- 58- 71+ 78- 96- 98-'),
    (6, 1, '02+ 03+ 05+ 06- 08+ 12+ 13- 18+ 45+ 78+ 93- 98+'),
    (9, F(1, 2), '01+ 04+ 07- 09+ 32+ 34- 37- 39+ 52+ 54- 57+ 61- 62+ 69- 82+ 89+'),
    (8, 3, '03+ 04+ 07+ 21+ 61+ 63+ 64- 65+ 67- 81+ 84- 85- 93+ 94- 95- 97+'),
    (5, 1, '01- 31- 32+ 34- 51- 57- 61+ 82- 84- 87-'),
]


def gate(k, d, slides):
    g = [[int(i == j) for j in range(10)] for i in range(10)]
    g[k][k] = d
    for s in slides.split():
        g[int(s[0])][int(s[1])] = 1 if s[2] == '+' else -1
    return g


gates = [gate(*y) for y in YEARS]
numbers = [det(g) for g in gates]
assert numbers == [1, 1, 2, 1, -1, 1, 1, F(1, 2), 3, 1] and prod(numbers) == -3
assert all(stairs(g) == 1 for g in gates)  # one stair on each floor, in each of the ten years
assert numbers.count(1) == 6
hill = gates[0]
for g in gates[1:]:
    hill = mul(g, hill)
friday = runpy.run_path(str(Path(__file__).parent.parent/'05-cofactors'/'sums.py'))['hill']
assert hill == friday  # the ten springs together are the table that the clerk unrolled on Friday
assert sum(F(x).denominator == 2 for r in hill for x in r) == 1
# one spring that is nought would make the whole nought
assert prod([*numbers[:5], 0, *numbers[6:]]) == 0

# ---- the way back
back = [[F(1, 2), 0], [0, F(1, 3)]]
assert mul(back, A) == mul(A, back) == [[1, 0], [0, 1]] and det(back) == F(1, 6)
flat = [[1, 1], [1, 1]]
assert det(flat) == 0 and mul(flat, [[1], [0]]) == mul(flat, [[0], [1]])  # two corners of the board land on one place
assert not any(mul(p, flat) == [[1, 0], [0, 1]] for p in small)
inverse = [p for p in small if any(mul(p, q) == [[1, 0], [0, 1]] for q in small)]
assert all(det(p) != 0 for p in inverse)

# ---- the folded sheet: in two, then in three
assert 2*3 == 6 and F(1, 2)*F(1, 3) == F(1, 6)

# ---- puzzles
assert 2**10 == 1024
assert 5*F(1, 5)*5 == 5
twice = [p for p in small if mul(p, p) == [[1, 0], [0, 1]]]
assert {det(p) for p in twice} == {1, -1} and [[0, 1], [1, 0]] in twice

# ---- the play: which rows of at most four gates reach the goals
GATES = {'a': [[2, 0], [0, 3]], 'b': [[1, 1], [0, 2]], 'slide': [[1, 1], [0, 1]], 'turn': [[0, 1], [1, 0]],
         'half': [[F(1, 2), 0], [0, 1]], 'third': [[1, 0], [0, F(1, 3)]]}
ONE = [[1, 0], [0, 1]]


def run(names):
    m = ONE
    for n in names:
        m = mul(GATES[n], m)
    return m


ways = [w for k in range(1, 5) for w in product(GATES, repeat=k)]
for goal in (12, -6, F(1, 6), 24):
    print(goal, min((w for w in ways if det(run(w)) == goal), key=len))
assert run(['a', 'half', 'third']) == ONE
assert all(det(run(w)) == prod(det(GATES[n]) for n in w) for w in ways)
assert len({tuple(map(tuple, run(p))) for p in permutations(['a', 'b'])}) == 2
print('ok')
