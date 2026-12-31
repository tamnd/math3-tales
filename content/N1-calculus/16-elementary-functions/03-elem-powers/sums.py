"""Every number of N1 16.3 that a reader can check: the foam, the two rows that close on the root of two, and the gears."""
from fractions import Fraction as F
from math import e, exp, log, sqrt

BELOW = (1.4, 1.41, 1.414, 1.4142)
ABOVE = (1.5, 1.42, 1.415, 1.4143)
ROOT = sqrt(2)
FOAM = exp(ROOT * log(2))
BASES = (2, 10, e, 1, .5)

if __name__ == '__main__':
    assert [round(2**x, 4) for x in BELOW] == [2.639, 2.6574, 2.6647, 2.6651] and [round(2**x, 4) for x in ABOVE] == [2.8284, 2.6759, 2.6666, 2.6653]
    assert all(2**a < FOAM < 2**b and a < ROOT < b for a in BELOW for b in ABOVE) and round(2**1.4142, 5) == 2.66512 and round(2**1.4143, 5) == 2.6653
    assert round((ROOT - 1) * 60, 2) == 24.85 and round((ROOT * 60 - 84) * 60) == 51                                  # 1 hour, 24 minutes and 51 seconds
    assert round(.41 * 60, 1) == 24.6 and 2 ** F(3) == 8
    print('gear', log(2), 'minute', ROOT * log(2), 'foam', FOAM)
    assert round(ROOT * log(2), 6) == .980258 and round(FOAM, 6) == 2.665144 and round(1.414214 * .693147, 3) == .980
    assert abs(exp(log(2) / 2) - ROOT) < 1e-15 and abs(exp(3 * log(2)) - 8) < 1e-14
    for a, gear, one, two in ((2, .693, 2, 2.665), (10, 2.303, 10, 25.955), (e, 1, 2.718, 4.113), (1, 0, 1, 1), (.5, -.693, .5, .375)):
        assert round(log(a), 3) == gear and round(a, 3) == one and round(exp(ROOT * log(a)), 3) == two
    # the slope of the foam: 0.693 at the start and twice as much after one hour
    h = 1e-6
    assert all(abs((a**(x + h) - a**(x - h)) / 2 / h - log(a) * a**x) < 1e-5 for a in (.5, 2, 3) for x in (0, .7, 1, 1.5)) and round(2 * log(2), 3) == 1.386
    assert all(abs(((x + h)**ROOT - (x - h)**ROOT) / 2 / h - ROOT * x**(ROOT - 1)) < 1e-6 for x in (.5, 1, 2, 3))
    # reading backwards
    assert round(log(10) / log(2), 2) == 3.32 and round(2**3.3219, 3) == 10 and round((log(10) / log(2) - 3) * 60) == 19
    # -8
    assert (-2)**3 == -8 and 2**6 == 64 == (-8)**2
    # e to the power 10 from a small sum
    rest = 10 - 14 * log(2)
    assert 2**14 == 16384 and round(rest, 3) == .296 and round(16384 * exp(rest)) == 22026 and rest < log(2) / 2
    parts = [rest**n for n in range(6)]
    small = 1 + rest + parts[2] / 2 + parts[3] / 6 + parts[4] / 24 + parts[5] / 120
    assert abs(small * 16384 - 22026.47) < .1
    # the questions
    assert round(2**ROOT * 2**(2 - ROOT), 9) == 4 and abs(FOAM**ROOT - 4) < 1e-12 and round(-log(.1) / log(2), 2) == 3.32
