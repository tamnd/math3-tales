"""Every number of D1 1.2 that a reader can check. A rope is a number from 1 to 19, and number 19 is the belt."""
from itertools import combinations

made = set(range(1, 20))
left, right = set(range(1, 13)), set(range(10, 19))          # 10, 11 and 12 lie on both shelves
assert (len(made), len(left), len(right)) == (19, 12, 9)
assert len(left) + len(right) == 21 and len(left & right) == 3
assert len(left | right) == 21 - 3 == 18 and len(left - right) == 9 and len(right - left) == 6 and 9 + 3 + 6 == 18
assert made - (left | right) == {19} and 21 - 3 + 1 == 19 and len(made) - len(left | right) == 1

grid = {(x, y) for x in range(4) for y in range(4)}          # the 16 corners of a window with nine panes


def squares(points):
    """All squares with corners among these points, sorted by the vector (a, b) of one side."""
    found = {}
    for p, q in combinations(sorted(points), 2):
        a, b = q[0] - p[0], q[1] - p[1]
        s = frozenset({p, q, (q[0] - b, q[1] + a), (p[0] - b, p[1] + a)})
        if s <= points: found[s] = a * a + b * b
    return found


kinds = list(squares(grid).values())
assert {k: kinds.count(k) for k in set(kinds)} == {1: 9, 4: 4, 9: 1, 2: 4, 5: 2}
assert 9 + 4 + 1 == 14 and 4 + 2 == 6 and len(kinds) == 20

seven = [n for n in range(1, 101) if '7' in str(n)]          # puzzle 1
assert sum(n % 10 == 7 for n in seven) == 10 and sum(n // 10 == 7 for n in seven) == 10 and len(seven) == 19 and 100 - 19 == 81
assert 20 - 4 == 16 and 12 + 9 - 16 == 5 and 12 - 5 + 5 + 9 - 5 == 16      # puzzle 2
assert 16 + 9 + 4 + 1 == 30                                  # puzzle 3: a window of four by four
assert sum(1 for x in range(4) for y in range(4) for s in range(1, 5) if x + s <= 4 and y + s <= 4) == 30

assert round(18.8 - 18.0, 1) == 0.8                          # card: millions of people missed and counted too often
