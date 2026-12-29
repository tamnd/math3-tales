"""The sums of N1 7.3: the jump that has no speed, the wheel that stands and then runs, the four bad places, the puzzles and the cards."""
from fractions import Fraction as F
from math import isclose, pi, sin


def wheel(t):                                  # how far the rim has gone, in metres: it stands until ten, then it goes with the water at 2
    return max(F(0), 2*(F(t)-10))


def mean(f, a, h):
    return (f(F(a)+F(h))-f(F(a)))/F(h)


# a jump of a hand (ten centimetres): in a tenth, a hundredth, a thousandth of a second
assert [F(1, 10)/h for h in (F(1, 10), F(1, 100), F(1, 1000))] == [1, 10, 100]
# the wheel: every average before ten is 0, every average after ten is 2
assert all(mean(wheel, 10, -h) == 0 and mean(wheel, 10, h) == 2 for h in (F(1), F(1, 2), F(1, 10), F(1, 100), F(1, 10**6)))
assert [wheel(t) for t in (8, 9, 10, 11, 12)] == [0, 0, 0, 2, 4]
# the sheets: enlarged, the picture of the corner stays the same; the lath of the water is 10 cm for a second and 10 cm for a metre
assert all((wheel(10+x*h)-wheel(10))/h == wheel(10+x)-wheel(10) for h in (F(1, 10), F(1, 100)) for x in (F(-1), F(-1, 3), F(2, 5), F(1)))
# not at nine, not at eleven: there one number stays
assert mean(wheel, 9, F(1, 10)) == mean(wheel, 9, -F(1, 10)) == 0 and mean(wheel, 11, F(1, 10)) == mean(wheel, 11, -F(1, 10)) == 2
# the proof: a gap is a speed times a time; at the wheel of the water 2.01 * 0.1
assert mean(lambda t: t*t/10, 10, F(1, 10))*F(1, 10) == F('0.201')
# the bad places: the third root over 0, the two that tremble
assert all(isclose((h**(1/3))/h, h**(-2/3)) for h in (.1, .001)) and isclose(.001**(1/3)/.001, 100) and isclose(1e-6**(1/3)/1e-6, 10000)
hi, lo = [1/(2*pi*k+pi/2) for k in (5, 500)], [1/(2*pi*k-pi/2) for k in (5, 500)]
assert all(isclose(sin(1/h), 1, abs_tol=1e-9) for h in hi) and all(isclose(sin(1/h), -1, abs_tol=1e-9) for h in lo)
assert all(abs(h*sin(1/h)) <= h for h in (.1, .01, .001))
# puzzles: the sledge stands four seconds and then goes 1 m/s; the wheel that goes with the cork until ten and then on at 2; x|x|
sledge = lambda t: max(F(0), F(t)-4)           # noqa: E731
assert mean(sledge, 4, -F(1, 9)) == 0 and mean(sledge, 4, F(1, 9)) == 1 and mean(sledge, 5, F(1, 9)) == mean(sledge, 5, -F(1, 9)) == 1
soft = lambda t: t*t/10 if t <= 10 else 10+2*(t-10)   # noqa: E731
assert mean(soft, 10, F(1, 100)) == 2 and mean(soft, 10, -F(1, 100)) == 2-F(1, 1000)
# the cards: 2.5 inches and 2 inches in centimetres; the ball turns from 90 to 110 miles an hour within 0.7 thousandths of a second
assert isclose(2.5*2.54, 6.35) and isclose(2*2.54, 5.08)
mph = .44704
assert round(90*mph) == 40 and round(110*mph) == 49 and isclose(5.125*.0283495*200*mph/.0007, 18436, rel_tol=.01) and 1.8 < 18436/9.81/1000 < 1.9
print('ok')
