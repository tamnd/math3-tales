"""The numbers of D1 1.5: ten members, fifteen committees, sixty cards, two clerks and one cat."""
from itertools import combinations, product

# Ten members are the ten pairs of 0..4. A committee is all pairs at one point, or a triangle with the pair that is left over.
MEMBERS = list(combinations(range(5), 2))
STARS = [[m for m in MEMBERS if p in m] for p in range(5)]
TRIANGLES = [[m for m in MEMBERS if set(m) <= set(t) or not set(m) & set(t)] for t in combinations(range(5), 3)]
COMMITTEES = STARS[:2] + TRIANGLES[:5] + STARS[2:4] + TRIANGLES[5:] + STARS[4:]
GRID = [[m in c for c in COMMITTEES] for m in MEMBERS]

assert len(MEMBERS) == 10 and len(COMMITTEES) == 15
assert all(sum(row) == 6 for row in GRID)                          # each member sits on six
assert all(sum(col) == 4 for col in zip(*GRID, strict=True))       # four sit on each
assert sum(map(sum, GRID)) == 10*6 == 15*4 == 60

# Any two members meet in exactly two committees (puzzle 3): 15 * 6 = 90 pairs, and there are 45 pairs of members.
assert all(sum(a in c and b in c for c in COMMITTEES) == 2 for a, b in combinations(MEMBERS, 2))
assert 15*6 == 90 == 45*2

# The tables: 60 were brought, 15 are needed, 45 go home again.
assert 60 - 15 == 45

# Five committees each: 50 cards, twelve full tables and one with two cards.
assert divmod(10*5, 4) == (12, 2)
# With four at a table, the ten members can only sit on an even number of committees.
assert [k for k in range(1, 7) if 10*k % 4 == 0] == [2, 4, 6] and 10*4//4 == 10
# If one committee is closed, four members have only five left.
assert sorted(sum(row[1:]) for row in GRID) == [5]*4 + [6]*6

# The column clerk does not see the last column.
assert sum(sum(row[:-1]) for row in GRID) == 56 and 60 - 56 == 4

# At home: twelve numbers and their divisors.
ROWS = [sum(k % j == 0 for j in range(1, 13)) for k in range(1, 13)]
COLS = [12//j for j in range(1, 13)]
assert ROWS == [1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6]
assert COLS == [12, 6, 4, 3, 2, 2, 1, 1, 1, 1, 1, 1]
assert sum(ROWS) == sum(COLS) == 35

# Puzzle 1: 30 pupils, 3 courses each, 18 in each course. Puzzle 2: 15 stops with 4 lines, and 12 stops on each line.
assert 30*3/18 == 5 and 15*4/12 == 5 and 14*4 % 12 != 0

# The play. For each plan: can it be done, and in how many ways?
PLANS = [((3, 2, 2, 1), (2, 2, 2, 2)), ((3, 2, 2, 2), (3, 2, 2, 1)), ((4, 3, 2, 1), (4, 3, 2, 1)), ((4, 4, 1, 1), (4, 4, 1, 1))]


def ways(rows, cols):
    lines = [[r for r in product((0, 1), repeat=4) if sum(r) == n] for n in rows]
    return sum(tuple(map(sum, zip(*g, strict=True))) == cols for g in product(*lines))


COUNT = [ways(r, c) for r, c in PLANS]
print('ways for the four plans:', COUNT)
assert COUNT[0] > 0 and COUNT[1] == 0 and COUNT[2] == 1 and COUNT[3] == 0
assert sum(PLANS[1][0]) == 9 and sum(PLANS[1][1]) == 8 and sum(PLANS[3][0]) == sum(PLANS[3][1]) == 10
