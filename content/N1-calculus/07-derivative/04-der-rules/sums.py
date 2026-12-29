"""The sums of N1 7.4: the train of wheels, the opening with two moving boards, the lemon, the rules and the puzzles."""
from fractions import Fraction as F


def d(f, a, h=F(1, 10**6)):                    # the average over 2h round a, exact for squares and nearly exact for the rest
    return (f(F(a)+h)-f(F(a)-h))/(2*h)


half, girth, lift = F(12, 24), 40, F(1, 20)    # turns of the drum for a turn of the crank, rope for a turn, gate for a centimetre of rope
assert half*girth == 20 and half*girth*lift == 1 and 10*half == 5 and 10*half*girth == 200 and 10*half*girth*lift == 10
# the opening: at five seconds 40 wide and 5 high, both boards make one centimetre a second
wide, high = lambda t: 35+F(t), lambda t: F(t)   # noqa: E731
area = lambda t: wide(t)*high(t)               # noqa: E731
assert (wide(5), high(5), area(5), area(6)-area(5)) == (40, 5, 200, 46) and 41*6 == 246
assert [(area(5+h)-area(5))/h for h in (F(1), F(1, 10), F(1, 100))] == [46, F('45.1'), F('45.01')] and d(area, 5) == 45
assert (area(F('5.1'))-area(5), 40*F('.1'), 5*F('.1'), F('.1')**2) == (F('4.51'), 4, F('.5'), F('.01'))
assert max(d(area, t) for t in range(0, 11)) == 55 < 60
# the lemon: one turn takes 48u-9.6u^2 centimetres after u turns
rope1 = lambda u: 48*F(u)-F('9.6')*F(u)**2     # noqa: E731
rope = lambda u: 24*F(u)**2-F('3.2')*F(u)**3   # noqa: E731
assert [rope1(u) for u in (0, 1, 2, F('2.5'), 3, 4, 5)] == [0, F('38.4'), F('57.6'), 60, F('57.6'), F('38.4'), 0] and rope(5) == 200
assert abs(d(rope, F('2.5'))-60) < F(1, 10**6)
gate = lambda t: rope(F(t)/2)/20               # noqa: E731
assert gate(5) == 5 and gate(10) == 10 and abs(d(gate, 5)-F('1.5')) < F(1, 10**6) and half*60*lift == F('1.5')
assert 40*F('1.5')+5*1 == 65 and 40*F('1.5') == 60 and abs(d(lambda t: wide(t)*gate(t), 5)-65) < F(1, 10**4)
# the rules: t^2/10 has t/5; (1+x^2)^10 has 20x(1+x^2)^9; the quotient
assert d(lambda t: t*t/10, 10) == 2 and abs(d(lambda x: (1+x*x)**10, 1)-20*2**9) < F(1, 100)
assert abs(d(lambda x: x/(1+x*x), 2)-F(1-4, 25)) < F(1, 10**6)
# puzzles: 10 teeth drive 30, a drum of 60; a sheet of 20 x 30 that shrinks; (3t+1)^2 at 2
assert F(10, 30)*60 == 20 and 20*F(-1)+30*F(2) == 40 and d(lambda t: t*3*t, 2) == 12 and d(lambda t: (3*t+1)**2, 2) == 2*7*3 == 42
print('ok')
