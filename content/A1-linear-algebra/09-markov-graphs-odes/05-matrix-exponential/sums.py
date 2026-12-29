"""Every number of A1 9.5 that a reader can check."""
from fractions import Fraction as F
from math import atan, atan2, cos, degrees, factorial, hypot, isclose, log, log2, pi, sin, sqrt

J = ((0, -1), (1, 0))


def times(m, v): return tuple(sum(a*b for a, b in zip(r, v, strict=True)) for r in m)


def step(v, h, fixes, m=J):
    """One push along the plate, and then each correction: the push goes through the plate again and is divided by 2, 3, 4, 5."""
    push = tuple(h*x for x in times(m, v)); out = tuple(a+b for a, b in zip(v, push, strict=True))
    for k in range(2, fixes+2):
        push = tuple(h*x/k for x in times(m, push)); out = tuple(a+b for a, b in zip(out, push, strict=True))
    return out


def hour(teeth, fixes):
    """The hand after one round: how long it is, and how many minutes it is fast (+) or slow (-)."""
    h, v, turned = 2*pi/teeth, (1.0, 0.0), 0.0
    for _ in range(teeth):
        w = step(v, h, fixes); turned += atan2(v[0]*w[1]-v[1]*w[0], v[0]*w[0]+v[1]*w[1]); v = w
    return hypot(*v), (turned/(2*pi)-1)*60


# the plate: quarter turn to the left, twice is a half turn, four times is nothing
assert times(J, (3, 0)) == (0, 3) and times(J, (0, 3)) == (-3, 0) and times(J, times(J, (2, 5))) == (-2, -5)
# the wheel with twelve teeth and straight pushes
h = 2*pi/12
assert .52 < h < .53 and round(sqrt(1+h*h), 3) == 1.129 and round(degrees(atan(h)), 1) == 27.6
size = [sqrt(1+h*h)**k for k in range(13)]
assert size[3] < 1.5 < size[4] and size[5] < 2 < size[6] and round(size[12], 2) == 4.28
assert [round(100*x) for x in size[:5]] == [100, 113, 127, 144, 162]
# the table: corrections, length in centimetres, minutes
table = [hour(12, k) for k in range(5)]
assert [round(100*a, 1) for a, _ in table] == [427.9, 111.8, 96.6, 99.8, 100.0] and round(100*table[4][0], 2) == 100.03
assert round(table[0][1], 1) == -4.7 and round(table[1][1], 1) == 2.5
assert round(table[2][1]*60) == 9 and round(table[3][1]*60) == -2 and abs(table[4][1]*60) < .1
# if somebody presses the hand back to one metre after each push, the hand is still nearly five minutes slow
assert round(12*atan(h)/(2*pi)*60) == 55
# the fine wheel with a tooth for each second
assert round(hour(3600, 0)[0], 4) == 1.0055 and round(hour(3600, 0)[0]**24, 2) == 1.14
# one push of size 1: the stairs that get smaller
v, stairs = (F(1), F(0)), [(F(1), F(0))]
for k in range(6):
    v = step((F(1), F(0)), F(1), k); stairs.append(v)
assert stairs[1:5] == [(1, 1), (F(1, 2), 1), (F(1, 2), F(5, 6)), (F(13, 24), F(5, 6))] and stairs[5] == (F(13, 24), F(101, 120))
assert abs(float(stairs[5][0])-cos(1)) < .0015 and abs(float(stairs[5][1])-sin(1)) < .0003 and isclose(hypot(*map(float, stairs[5])), 1, abs_tol=1e-3)
# the wheels one half, one third, one quarter make the factorials
assert F(1, 2)*F(1, 3)*F(1, 4)*F(1, 5) == F(1, factorial(5))
# the series on the plate gives cosine and sine
for t in (.3, 1, 2*pi/12, 2.5):
    x, y = step((1.0, 0.0), t, 30)
    assert isclose(x, cos(t)) and isclose(y, sin(t))
# puzzles
assert step((F(3), F(4)), F(1), 9, ((0, 0), (0, 0))) == (3, 4)
k = log(2)/20
pots = ((-k, k), (k, -k))
for start, end in (((80, 20), (65, 35)), ((90, 10), (70, 30)), ((1, 0), (.75, .25)), ((0, 1), (.25, .75))):
    assert all(isclose(a, b) for a, b in zip(step(start, 10, 20, pots), end, strict=True))
N = ((0, 1), (0, 0))
assert step((F(2), F(3)), F(5), 0, N) == step((F(2), F(3)), F(5), 6, N) == (17, 3)
assert 5 < 1/log2(sqrt(1+h*h)) < 6
# the play: at most 60 turns of the wheels in an hour, half a centimetre and fifteen seconds
good = {(n, c) for n in (6, 12, 20, 30, 60) for c in range(6) if n*(1+c) <= 60 and abs(hour(n, c)[0]-1) <= .005 and abs(hour(n, c)[1]) <= .25}
assert good == {(6, 5), (12, 3), (12, 4)}, good
print('fine')
