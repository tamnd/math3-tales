"""The numbers of N1 7.6: two drums, the speed of the speed, and where a corner sits."""
from fractions import Fraction as F


def d(p):                                                      # the derivative of a polynomial, lowest power first
    return [k*c for k, c in enumerate(p)][1:]


def at(p, t):
    return sum(c*F(t)**k for k, c in enumerate(p))


round_way, lemon_way = [0, 0, F(1, 10)], [0, 0, 0, F(2, 100), F(-1, 1000)]          # metres
v, w = d(round_way), d(lemon_way)
assert at(round_way, 10) == at(lemon_way, 10) == 10 and at(v, 10) == at(w, 10) == 2
assert [at(v, t)*100 for t in range(11)] == [20*t for t in range(11)]
speeds = [round(float(at(w, t)*100)) for t in range(11)]
assert speeds == [0, 6, 21, 43, 70, 100, 130, 157, 179, 194, 200]
gain = [float(at(d(w), t)*100) for t in range(11)]
assert [round(x, 1) for x in gain] == [0, 10.8, 19.2, 25.2, 28.8, 30, 28.8, 25.2, 19.2, 10.8, 0]
assert at(d(v), 0) == F(1, 5) and at(d(v), 10) == F(1, 5)      # the round drum jumps from 0 to 20 and back
assert at(d(w), 0) == 0 == at(d(w), 10)                        # the lemon does not
assert at(d(d(w)), 0) == F(12, 100) and at(d(d(w)), 10) == -F(12, 100)       # but one floor lower there is a jump
assert at([0, F(6, 10), F(-6, 100)], 5)*40 == 60               # the side board is frozen in: the pit takes 60
assert max(at([0, F(6, 10), F(-6, 100)], F(t, 10)) for t in range(101)) == F(3, 2)

# puzzles
p = [5, 0, -2, 1]                                              # t^3 - 2t^2 + 5
assert d(p) == [0, -4, 3] and d(d(p)) == [-4, 6] and d(d(d(p))) == [6] and d(d(d(d(p)))) == []
assert at(d(d(p)), 1) == 2
assert at([0, 20, 0, F(-1, 1)], 2) == 32 and at(d([0, 20, 0, -1]), 2) == 8 and at(d(d([0, 20, 0, -1])), 2) == -12
f, g = [0, 0, 1], [1, 1]                                       # (fg)'' = f''g + 2f'g' + fg''
fg = [0, 0, 1, 1]
assert all(at(d(d(fg)), t) == at(d(d(f)), t)*at(g, t)+2*at(d(f), t)*at(d(g), t) for t in range(5))
assert 2048//2 == 1024
print('sums ok')
