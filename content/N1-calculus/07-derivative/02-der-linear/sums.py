"""The sums of N1 7.2: the lath on the door, the two rulers, the three glasses, the paddle in the water, and the puzzles."""
from fractions import Fraction as F
from math import isclose, sqrt


def s(t):
    return F(t)**2/10


def gap(h, m=2):                               # how far the water is ahead of a rim that goes at m from ten seconds on
    return s(10+F(h))-(10+F(m)*F(h))


T, HU = F(1, 10), F(1, 100)
# the door: a second is ten centimetres, a metre is ten centimetres, twelve seconds
assert [s(t)*10 for t in (0, 5, 10, 12)] == [0, 25, 100, 144]
# the right ruler: ten centimetres after a second, a millimetre after a tenth, a hundredth of a millimetre after a hundredth
assert [gap(h)*1000 for h in (1, T, HU)] == [100, 1, HU] and [gap(h)/h for h in (F(1), T, HU)] == [T, HU, F(1, 1000)]
# the ruler laid by eye goes at 1.8: thirty centimetres, 2.1 centimetres, two millimetres and a bit
assert [gap(h, F('1.8'))*100 for h in (1, T, HU)] == [30, F('2.1'), F('.201')] and [gap(h, F('1.8'))/h for h in (F(1), T, HU)] == [F('.3'), F('.21'), F('.201')]
assert all(gap(h, m)/h == 2-F(m)+F(h)/10 for h in (F(1, 7), F(-1, 9)) for m in (1, F('1.99'), 3))
# the paddle is in the water for a third of a second, and a finger is two centimetres
third = F(1, 3)
assert isclose(gap(third)*100, 1.11, abs_tol=.002) and gap(third)*100 < 2 < 10 == gap(1)*100 and isclose(gap(third, F('1.8'))*100, 7.78, abs_tol=.003)
assert isclose(sqrt(.2), .447, abs_tol=.0005) and isclose(2*third*100, 66.67, abs_tol=.01) and isclose((s(10+third)-10)*100, 67.78, abs_tol=.01)
# in the head
assert s(F('10.1')) == F('10.201') and isclose(sqrt(4.1), 2.02485, abs_tol=5e-6) and 2+F('.1')/4 == F('2.025') and isclose(1.01**5, 1.05101, abs_tol=5e-6)
# puzzles: 9.9 seconds, 1/0.98, the wrong ruler with 1.99
assert 10-2*T == F('9.8') and s(F('9.9')) == F('9.801') and isclose(1/.98, 1.0204, abs_tol=5e-5) and gap(F(1, 1000), F('1.99'))/F(1, 1000) == F('.0101')
# the card: six miles, three miles from each end
assert round(3**2*8/12, 1) == 6.0 and 13+3/12 == 13.25
print('ok')
