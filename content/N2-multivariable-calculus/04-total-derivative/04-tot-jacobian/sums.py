"""Checks each number of N2 4.4. The post stands 40 metres west and 30 metres north of the stake.

On the map one goes to the right by metres of rope and up by teeth, and a tooth is a fiftieth of the rope."""
from math import atan2, cos, hypot, isclose, pi, sin

T0 = atan2(-30, 40)                                        # the direction from the post to the stake


def place(r, n):                                           # from the stake: metres to the east, metres to the north
    t = T0 + n/50
    return r*cos(t) - 40, r*sin(t) + 30


def machine(r, n):                                         # what one metre of rope does, and what one tooth does
    t = T0 + n/50
    return (cos(t), sin(t)), (-r/50*sin(t), r/50*cos(t))


def step(m, a, n): return a*m[0][0] + n*m[1][0], a*m[0][1] + n*m[1][1]
def near(p, q, e=.006): return hypot(p[0] - q[0], p[1] - q[1]) <= e
def far(p, q): return hypot(p[0] - q[0], p[1] - q[1])
def high(a, b): return -.4*a + .3*b - (a*a + 2*b*b)/4000


assert near(place(50, 0), (0, 0), 1e-9) and round(2*pi*50) == 314                       # 314 teeth
M0 = machine(50, 0)
assert near(M0[0], (.8, -.6), 1e-9) and near(M0[1], (.6, .8), 1e-9)
# the trial: one to the right and one up
assert near(step(M0, 1, 1), (1.4, .2), 1e-9) and near(place(51, 1), (1.40, .22)) and .02 < far(step(M0, 1, 1), place(51, 1)) < .025
# the cheese: ten to the left and 32 up
OLD, CHEESE = step(M0, -10, 32), place(40, 32)
assert near(OLD, (11.2, 31.6), 1e-9) and near(CHEESE, (0, 30), .15) and 11 < far(OLD, CHEESE) < 11.5
assert near(step(M0, -10, 0), (-8, 6), 1e-9) and near(step(M0, 0, 32), (19.2, 25.6), 1e-9)
# how far the hole is from the post: not 40 metres
assert round(hypot(OLD[0] + 40, OLD[1] - 30), 1) == 51.2
# the machine at the cheese
M1 = machine(40, 32)
assert near(M1[0], (1, 0)) and near(M1[1], (0, .8))
# at 40 metres of rope, after 16 teeth
assert near(machine(40, 16)[1], (.25, .76))
# both places are higher than the stake, and what slides from the hole comes to the height of the stake after nine metres
assert round(high(*OLD), 1) == 4.5 and high(*CHEESE) > 8
x, y, way = *OLD, 0
while high(x, y) > 0:
    gx, gy = -.4 - x/2000, .3 - y/1000
    k = hypot(gx, gy); x, y, way = x - .01*gx/k, y - .01*gy/k, way + .01
assert 9 < way < 9.7 and 15 < x < 22, (x, y, way)


# a new machine after each k teeth, first the rope and then the teeth
def walk(k):
    p = step(M0, -10, 0)
    for n in range(0, 32, k):
        d = step(machine(40, n), 0, k); p = p[0] + d[0], p[1] + d[1]
    return far(p, CHEESE)


print([(k, round(walk(k), 2)) for k in (32, 16, 8, 4, 2, 1)])
# puzzles
f = lambda x, y: (x + y, x*y)
assert f(2.1, 3.2) == (2.1 + 3.2, 2.1*3.2) and isclose(2.1*3.2, 6.72) and isclose(.1*3 + .2*2 + 6, 6.7)
# without any new machine, and with a new one after so many teeth: the numbers of the table
assert [round(walk(k), 1) for k in (16, 8, 4)] == [4.0, 2.0, 1.0] and round(walk(1), 2) == .25 and round(far(OLD, CHEESE), 1) == 11.3
# the first eight teeth and the last eight
assert machine(40, 0)[1][1]*8 > machine(40, 0)[1][0]*8 > 3 and abs(machine(40, 32)[1][0]) < .01
# the paper version: nearly two metres to the east instead of 0
assert 1.7 < -8 + sum(8*.8*sin(.64 - n/50) for n in (0, 8, 16, 24)) < 2
# the thread of 20 cm: one arrow of 10 cm, and five arrows of 2 cm
assert .024 < hypot(.2 - .2*cos(.5), .1 - .2*sin(.5)) < .026
# a sixth of a tooth is missing in the ring
assert .15 < 2*pi*50 - 314 < .17
# the play: job 1 with the machine of the stake, job 2 with 8 teeth, job 3 with 4 teeth and 8 machines
assert far(step(M0, -5, 4), place(45, 4)) < 1 and walk(16) > 2.5 > walk(8) > 1.1 > walk(4) and 32//4 <= 9 < 32//2
print('N2 4.4: all numbers are right')
