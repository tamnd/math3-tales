"""The sums of N1 5.5: the drawer with the broken sheets, Wednesday's shift, the rain barrel and the scales."""
from fractions import Fraction as F
from math import ceil, floor, isclose, log2, pi, sin


def sneeze(t):
    return 200 if t else 262


def bill(m):
    return 2*ceil(F(m)/30)


def quarrel(m):
    return 240+10*sin(2*pi*log2(abs(m)/60))


def cord(m):                                    # the cord on the wheel, m minutes from ten past three
    return 180+200/abs(m)


def near(f, a, v, s, e=.01):                    # does f go to v from the side s
    return all(abs(f(a+s*F(1, 10**k))-v) < e for k in range(4, 9))


# a drop of ink mends the sneeze, and no drop mends the bill, neither six nor eight nor seven
assert near(sneeze, 0, 200, 1) and near(sneeze, 0, 200, -1) and sneeze(0) == 262
assert near(bill, 90, 6, -1) and near(bill, 90, 8, 1) and bill(90) == 6
assert all(max(abs(v-6), abs(v-8)) >= 1 for v in [k/10 for k in range(40, 101)])
# the cord leaves the paper, which ends at 400, less than a minute before ten past three
assert cord(-1) == 380 < 400 < cord(-.9) and cord(-60) < 184 and isclose(200/220, .909, abs_tol=.001)
# the quarrel goes to nothing: 250 and 230 as near to noon as one likes
assert all(isclose(quarrel(60*2**(-k+.25)), 250) and isclose(quarrel(60*2**(-k-.25)), 230) for k in range(20))
# Wednesday: between 12:00 and 12:40 the line is eight too high, and the shift makes it whole


def wednesday(m):
    return 236+F(3*m, 60)+(8 if 0 < m <= 40 else 0)


assert near(wednesday, 0, 236, -1) and near(wednesday, 0, 244, 1) and near(wednesday, 40, 246, -1) and near(wednesday, 40, 238, 1)
assert all(wednesday(m)-(8 if 0 < m <= 40 else 0) == 236+F(3*m, 60) for m in range(-60, 61)) and 8*2 == 16
# the barrel is a metre deep: at most 100 steps of a centimetre, 1000 of a millimetre. This week 21, then +12, +5, +19
assert 100//1 == 100 and 1000//1 == 1000 and 21+12+5+19 < 100
# the scales: a kilogram is two centimetres of water, so eight are four kilograms
assert 8/2 == 4
room = dict(bucket=11.0, iron=3.1, book=5.2, clock=1.7, lamp=1.3, pot=2.4, bag=3.4, scuttle=.9)
assert all(abs(w-4) > .5 for w in room.values()) and isclose(1.2+2.8, 4)        # the kettle, empty and with its water
# puzzles
assert [floor(2*F(k, 100)) for k in (49, 50, 99, 100, 149, 150, 199, 200)] == [0, 1, 1, 2, 2, 3, 3, 4]
assert 100//5 == 20 and F(2, 10)*750 / 10 == 15       # 0.2 mm of rain on 750 square centimetres are 15 cubic centimetres
print('ok')
