"""Every number of A1 1.4 that a reader can check. One square of the notebook is one pace of rope, and each rope is ten paces long."""
from fractions import Fraction as F
from math import acos, cos, degrees, hypot, isclose, radians, sqrt

ROAD = (3, 4)


def dot(a, b):
    """The sum of the products of the entries."""
    return sum(x*y for x, y in zip(a, b, strict=True))


def shadow(a, road=ROAD):
    """The signed length of the shadow of a on the road."""
    return F(dot(a, road)) / F(round(hypot(*road)))


oliver, alice, ivo = (6, 8), (0, 10), (-8, 6)
assert hypot(*ROAD) == 5 and all(hypot(*r) == 10 for r in (oliver, alice, ivo))
assert [shadow(r) for r in (oliver, alice, ivo)] == [10, 8, 0]
assert shadow((5, 0)) == 3 and shadow((0, 5)) == 4           # five squares to the right, five squares up
assert shadow((-8, 0)) == F(-48, 10) and shadow((0, 6)) == F(48, 10)
assert [dot(ROAD, r) for r in (oliver, alice, ivo)] == [50, 40, 0]
assert dot(ROAD, (0, -10)) == -40

pull = {'oliver': 250, 'alice': 250, 'ivo': 500}             # newtons on the dials
need = 600
before = pull['oliver']*1 + pull['alice']*F(8, 10) + pull['ivo']*0
assert before == 450 < need
assert before + F(pull['ivo'], 3) > need                     # Alice: a third of it would do
assert before + pull['ivo']*F(8, 10) == 850 > need
assert round(hypot(alice[0]-ivo[0], alice[1]-ivo[1])) == 9   # how far Ivo walks

assert round(100*cos(radians(45)), 1) == 70.7                # the draft
assert isclose(dot((4, 2), (1, 3)), hypot(4, 2)*sqrt(5))     # the example of the handbook
turn = degrees(acos(dot(ROAD, alice)/(5*10)))
assert round(turn) == 37

path = (4, 3)                                                # puzzle 1
assert [shadow(p, path) for p in ((100, 0), (0, 100), (-60, 80))] == [80, 60, 0] and hypot(60, 80) == 100
a, b, c = (1, 2, 2), (2, 1, 2), (2, -2, 1)                   # puzzle 2
assert dot(a, b) == 8 and dot(a, c) == 0 and all(dot(v, v) == 9 for v in (a, b, c)) and round(degrees(acos(8/9))) == 27
assert sqrt(10**2-6**2) == 8 and round(sqrt(20**2-6**2)/20, 2) == .95   # puzzle 3

assert round(degrees(acos(150/500)), 1) == 72.5              # the play: 150 newtons more are enough
assert isclose(cos(radians(60)), .5) and round(degrees(acos(-.6)), 1) == 126.9
