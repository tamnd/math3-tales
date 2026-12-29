"""Every number of A1 9.4 that a reader can check."""
from fractions import Fraction as F
from math import exp, isclose, log, log2, sqrt


def pots(minutes, a=80, b=20, half=10):
    """The two teapots after some minutes. The difference halves in ten minutes and the sum stays."""
    m, d = F(a+b, 2), F(a-b, 2)
    s = F(1, 2)**(minutes//half) if minutes % half == 0 else 2**(-minutes/half)
    return m+d*s, m-d*s


assert [pots(t) for t in (0, 10, 20, 30)] == [(80, 20), (65, 35), (F(115, 2), F(85, 2)), (F(215, 4), F(185, 4))]
gap = [pots(t)[0]-pots(t)[1] for t in range(0, 70, 10)]
assert gap[:4] == [60, 30, 15, F(15, 2)] and gap[6] == F(15, 16) and all(sum(pots(t)) == 100 for t in range(0, 200, 10))
# the straight line of Oliver: 7.5 degrees in each glass
assert (60-F(15, 2))/F(15, 2) == 7
# the rule at each moment: T' = A T with A = k(-1 1; 1 -1), and the difference halves in ten minutes if 2k = ln 2 / 10
k = log(2)/20
assert isclose(k, .0347, abs_tol=5e-5) and isclose(60*k, 2.08, abs_tol=5e-3)


def times(t):
    return (k*(t[1]-t[0]), k*(t[0]-t[1]))


assert times((1, 1)) == (0, 0) and all(isclose(x, y) for x, y in zip(times((1, -1)), (-2*k, 2*k), strict=True))
assert (50+30, 50-30) == (80, 20)
for t in (0, 3.5, 10, 17, 30, 61):
    x, y = 50+30*exp(-2*k*t), 50-30*exp(-2*k*t)
    assert isclose(x, float(pots(t)[0])) and isclose(y, float(pots(t)[1]))
    h = 1e-6
    slope = (30*exp(-2*k*(t+h))-30*exp(-2*k*(t-h)))/(2*h)
    assert isclose(slope, times((x, y))[0], rel_tol=1e-6)
# small steps of the same rule lead to the same numbers
u = (80.0, 20.0)
for _ in range(30000):
    d = times(u); u = (u[0]+d[0]/1000, u[1]+d[1]/1000)
assert isclose(u[0], 53.75, abs_tol=1e-3)
# how good the clock is: a quarter of a degree in the difference
assert round(10*log2(7.75/7.5)*60) == 28 and 3 < 10*log2((F(15, 16)+.25)/F(15, 16)) < 4
# puzzles
assert pots(40) == (F(415, 8), F(385, 8)) and float(pots(40)[0]) == 51.875 and gap[4] == F(15, 4)
assert pots(20, 90, 10) == (60, 40)
assert round(60/sqrt(2), 1) == 42.4 and 60/sqrt(2) < 45
# the play: a glass is ten minutes, and the difference keeps the same share in each glass
for share in (F(1, 2), F(2, 3), F(3, 4), F(4, 5)):
    for n in range(2, 6):
        now = 60*share**n
        after = now*share
        assert after/now == share and 60*(after/now)**(n+1) == after
print('fine')
