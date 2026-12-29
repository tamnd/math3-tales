"""The numbers of N2 3.3. Places are metres on the path from stone two, times are minutes."""
from fractions import Fraction as F
from math import isclose, sqrt

# the list of Barsev: two hours for the 3,600 metres of the zigzag, one hour for the 3,200 metres after it
UP, LEVEL = F(3600, 120), F(3200, 60)
def metre(t): return UP*t if t <= 120 else 3600+LEVEL*(t-120)


assert UP == 30 and UP*60/1000 == F(9, 5) and LEVEL*60 == 3200
assert [metre(t) for t in (20, 45, 70, 90, 120, 180)] == [600, 1350, 2100, 2700, 3600, 6800]
assert 6580 < metre(176) < 6590                                   # "slowly", 6,600 in round numbers

# the practice: everyone keeps an even pace and does what the list says
V = {'Oliver': 40, 'Alice': 30, 'professor': 20}
assert [v*20 for v in V.values()] == [800, 600, 400] and F(600, 40) == 15 and F(600, 20) == 30
assert [v*90 for v in V.values()] == [3600, 2700, 1800]            # three corners of the zigzag, 900 metres apart
assert round(1350/40) == 34

# the clock for the leg: it counts the steps of one leg
S = {'Oliver': F(3, 2), 'professor': F(6, 5)}
assert 900/S['Oliver'] == 600 and 900/S['professor'] == 750
assert 600/S['Oliver'] == 400 and 600/S['professor'] == 500
assert 3600/S['Oliver'] == 2400 and 3600/S['professor'] == 3000
assert 2400*F(3, 2) == 3000*F(6, 5) == 3600

# the afternoon: they start at three different times and are at the top at half past four
top = 16*60+30
assert [top-3600//v for v in V.values()] == [15*60, 14*60+30, 13*60+30]
assert F(800, 30) < 27 and 800/25 == 32 and top+30 == 17*60         # the Long Bend, a hole for a peg each 25 metres
assert 2700/30+14*60+30 == 16*60

# the two halves of the way
assert metre(90) == 2700 and F(6800, 2) == 3400 and 3400-2700 == 700
assert round(F(700)/UP) == 23

# a leg of the zigzag is the step (8, 4, 1) and has the length 9
assert 8*8+4*4+1 == 81 and F(8, 9)**2+F(4, 9)**2+F(1, 9)**2 == 1
assert tuple(600*F(k, 9) for k in (8, 4, 1)) == (F(1600, 3), F(800, 3), F(200, 3))

# the puzzles
assert sqrt(3**2+4**2) == 5 and F(60, 60) == 1
assert isclose(sqrt((2*F(3, 5))**2+(2*F(4, 5))**2), 2)
assert 4000/2 == 2000 and 2000+200 == 2200                       # out and back again
assert 6+6 == 12 and F(12, 2) == 6 and F(6, 6)+F(6, 3) == 3 and F(3, 2) == 1.5 and 6+F(1, 2)*3 == 7.5

# the play: the professor goes back 300 metres for his hat
assert 900-600 == 300 and 2100+2*300 == 2700
for u in range(0, 201): assert len({v*u for v in V.values()}) == (3 if u else 1)
assert 60*1.5 == 90

# the card: 400 turns of twelve and a half feet
assert 400*12.5 == 5000
print('N2 3.3: all numbers are right')
