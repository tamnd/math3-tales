"""Check the numbers of tale 3.5: the oil mill, the labels that come back, and the machine behind the mill."""
from fractions import Fraction as F
from itertools import product

MILL = [(1, 1), (0, 2), (1, 0)]          # rows: what a pot gets from the left and from the right dial
BOTTLES = [(1, 0, 1), (0, 1, 1)]         # rows: what a bottle gets from the three pots
run = lambda m, v: [sum(a*b for a, b in zip(r, v, strict=True)) for r in m]
back = lambda g, m: [sum(g[i]*m[i][j] for i in range(len(m))) for j in range(len(m[0]))]
say = lambda g, v: sum(a*b for a, b in zip(g, v, strict=True))
D = list(product(range(10), repeat=2))
same = lambda g, m, f: back(g, m) == list(f) and all(say(g, run(m, d)) == say(f, d) for d in D)

# the five settings that Oliver crawls for
assert run(MILL, (3, 1)) == [4, 2, 3]
assert [say((1, 0, -1), run(MILL, d)) for d in ((3, 1), (2, 2), (5, 0), (1, 4), (4, 3))] == [1, 2, 0, 4, 3]
assert same((1, 0, -1), MILL, (0, 1))
# the gauge that asks for all three pots
assert same((1, 1, 1), MILL, (2, 3)) and say((1, 1, 1), run(MILL, (3, 1))) == 9 == 2*3+3*1
# the gauge that always shows nought: twice the first pot is the second one and twice the third one
assert same((2, -1, -2), MILL, (0, 0))
# the gauges behind the mill that show nought are one line
assert all(back(g, MILL) == [0, 0] for g in [(2*t, -t, -2*t) for t in range(-3, 4)])
assert [g for g in product(range(-4, 5), repeat=3) if back(g, MILL) == [0, 0]] == [(2*t, -t, -2*t) for t in range(-2, 3)]
# two machines: the label goes through the last one first
both = [back(r, MILL) for r in BOTTLES]
assert back((1, 1), BOTTLES) == [1, 1, 2] and back([1, 1, 2], MILL) == [3, 3] == back((1, 1), both)
assert back((2, -1), BOTTLES) == [2, -1, 1] and back([2, -1, 1], MILL) == [3, 0] and same((2, -1), both, (3, 0))
# puzzle 1: the green gauge
assert same((0, 1, -1), MILL, (-1, 2))
# puzzle 2: number 19
assert same((1, -1), [(2, 1), (1, 3)], (1, -2))
# puzzle 3: two gauges behind that both show the left dial
assert same((0, 0, 1), MILL, (1, 0)) and back((1, F(-1, 2), 0), MILL) == [1, 0]
assert [2*(a-b) for a, b in zip((1, F(-1, 2), 0), (0, 0, 1), strict=True)] == [2, -1, -2]
print('sums of 3.5: ok')
