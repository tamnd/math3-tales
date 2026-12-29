"""Every number of N1 5.1 that a reader can check. The sheet of Monday, the slit at noon and the bet about it."""
from fractions import Fraction as F
from math import isclose, sqrt


def water(t):
    """The height in centimetres, t hours after noon."""
    return 240+4*t+t*t


# the drum
assert 400*2 == 800 and 24*5 == 120 and round(120/3.14159265) == 38           # 80 cm of paper, 120 cm round, 38 cm across
assert F(1, 50)*60 == F(6, 5)                                                 # a wire of 1 mm hides 0.02 h = 1.2 minutes
assert 40*365+10 == 14610                                                     # sheets in forty years
assert 318 > 300                                                              # over the doorstep
# the table, minutes from noon
table = {-60: 237, -30: 238.3, -15: 239.1, -6: 239.6, 6: 240.4, 15: 241.1, 30: 242.3, 60: 245}
assert all(abs(float(water(F(m, 60)))-h) <= .0501 for m, h in table.items())
assert water(0) == 240


def holds(minutes, near):
    """All moments nearer to noon than this, and not noon, have water nearer to 240 than `near`. The two ends are the worst."""
    return all(abs(water(s*F(minutes, 60)*F(k, 200))-240) < near for s in (1, -1) for k in range(1, 201))


assert holds(25, 2) and not holds(30, 2)                                      # a finger is two centimetres
assert holds(7, F(1, 2)) and not holds(8, F(1, 2))
assert holds(1, F(1, 10)) and not holds(2, F(1, 10))
assert abs(water(F(1, 60))-240) < F(1, 10)
assert isclose((sqrt(6)-2)*60, 26.97, abs_tol=.01)
assert all(abs(water(F(m, 60))-318) > 70 for m in range(-60, 61))             # nobody near noon comes near 318
assert all(abs(water(F(k, 6000))-F(481, 2)) > F(3, 10) for k in range(-100, 101) if k and abs(k) < 5)    # 240.5 fails too
assert abs(water(F(1, 60))-240.5) > .4 and 240.5-240 == .5
# the secret
for x, y in ((.9, 1.9), (.99, 1.99), (.999, 1.999), (1.001, 2.001), (1.01, 2.01), (1.1, 2.1)):
    assert isclose((x*x-1)/(x-1), y)
assert all(isclose((2*x+1)/(x+1), 2-1/(x+1)) for x in (1, 5, 100)) and round((2*100+1)/101, 2) == 1.99
# the puzzles
assert isclose(((3.001)**2-9)/(3.001-3), 6.001, abs_tol=1e-9)
assert [abs(x)/x for x in (-.1, .1)] == [-1, 1]
assert all(abs((2*x+1)-7) < F(1, 10) for x in (3-F(49, 1000), 3+F(49, 1000))) and 2*F(1, 20) == F(1, 10)
# the first card
assert 1831 > 1830 and 1831-14 == 1817
