"""Every number of N1 5.3 that a reader can check. The burnt day, the day of the loose tongue, Wednesday and the puzzles."""
from fractions import Fraction as F
from math import isclose, pi, sin


def first(t):
    """The burnt day, first arm, t hours from noon."""
    return 150+3*t


def second(t):
    return 88+5*t


mins = [F(m, 60) for m in range(-90, 91) if m]
assert first(0)+second(0) == 238
# a finger for each arm: 40 minutes and 24 minutes, and the shorter time is not enough for the sum
assert all(abs(first(t)-150) < 2 for t in mins if abs(t) < F(40, 60)) and abs(first(F(40, 60))-150) == 2
assert all(abs(second(t)-88) < 2 for t in mins if abs(t) < F(24, 60)) and abs(second(F(24, 60))-88) == 2
assert abs(first(F(24, 60))-150) == F(6, 5) and F(6, 5)+2 == F(16, 5) and F(16, 5) > 2
t = F(-23, 60)
assert abs(first(t)-150) < 2 and abs(second(t)-88) < 2 and abs(first(t)+second(t)-238) > 3
# half a finger for each: 20 minutes and 12 minutes
assert abs(first(F(20, 60))-150) == 1 and abs(second(F(12, 60))-88) == 1
assert all(abs(first(t)+second(t)-238) < 2 for t in mins if abs(t) < F(12, 60))
assert abs(first(F(12, 60))+second(F(12, 60))-238) == F(8, 5)
# the loose tongue: what one arm wins the other one loses
assert all(isclose((140+10*sin(k))+(100-10*sin(k)), 240) for k in range(50))


# Wednesday
def arms(t):
    return 140+2*t, 96+t


assert sum(arms(0)) == 236 and 236+8 == 244
assert sum(arms(F(40, 60))) == 238 and 238+8 == 246                           # what the third pen writes at 12:40, before and after the fall
assert sum(arms(-1)) == 233
# the secret
for h in (1e-3, 1e-4):
    x = 2+h
    assert abs((x**3-8)/(x-2)-12) < 7*h
    assert abs(h*sin(1/h)) <= h
assert [round((x**3-8)/(x-2), 2) for x in (1.9, 1.99, 2.01, 2.1)] == [11.41, 11.94, 12.06, 12.61]
assert 2**2+2*2+4 == 12
# the puzzles
assert (4+5, 4*5, F(4, 5)) == (9, 20, F(4, 5))
assert all(isclose((x*x-25)/(x-5), x+5) for x in (4.9, 5.1)) and 5+5 == 10
assert F(1, 2)/3 == F(1, 6) and 3*F(1, 6) == F(1, 2)
assert isclose(sin(pi), 0, abs_tol=1e-12)
