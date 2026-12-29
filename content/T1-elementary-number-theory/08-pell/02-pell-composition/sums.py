"""The numbers of T1 8.2: the rows on the barn door, the strips, and what comes out if one crosses two pairs."""
from math import sqrt


def cross(d, a, b):
    return a[0]*b[0]+d*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def miss(d, a):
    return a[0]**2-d*a[1]**2


# the door
ROWS = [(3, 2), (17, 12), (99, 70), (577, 408)]
assert all(miss(2, r) == 1 for r in ROWS) and 17*17 == 289 == 2*144+1 and 99*99 == 9801 == 2*4900+1
assert miss(2, (3+17, 2+12)) == 8 and 20*20 == 400 and 2*14*14 == 392
# the strips: length x + y r, width x - y r, area one
r = sqrt(2)
assert [round(x+y*r, 2) for x, y in ROWS] == [5.83, 33.97, 197.99, 1154.0] and round(2*r, 2) == 2.83
assert [round(3-2*r, 2), round(17-12*r, 3), round(99-70*r, 4)] == [.17, .029, .0051]
assert round(33.97/5.83, 2) == 5.83 and round(197.99/33.97, 2) == 5.83
assert all(abs((x+y*r)*(x-y*r)-1) < 1e-9 for x, y in ROWS)
# crossing
assert cross(2, (3, 2), (3, 2)) == (17, 12) and 3*3+2*2*2 == 17 and 3*2+2*3 == 12
assert cross(2, (3, 2), (17, 12)) == (99, 70) and 3*17 == 51 and 2*2*12 == 48 and 3*12 == 36 and 2*17 == 34
assert cross(2, (3, 2), (99, 70)) == (577, 408) and 3*99+2*2*70 == 297+280 == 577 and 3*70+2*99 == 210+198 == 408
assert 577**2 == 332929 == 2*408**2+1 and 2*408**2 == 332928
# sixty-one: the misses multiply
A, B = (8, 1), (39, 5)
assert (miss(61, A), miss(61, B)) == (3, -4) and cross(61, A, B) == (617, 79) and miss(61, (617, 79)) == -12
assert cross(61, A, A) == (125, 16) and miss(61, (125, 16)) == 9 and 8*39+61*5 == 312+305 and 8*5+39 == 79
assert cross(61, B, B) == (3046, 390) and miss(61, (3046, 390)) == 16 and miss(61, (1523, 195)) == 4
# the law with letters, on many numbers
for d in range(2, 30):
    for a in ((3, 2), (7, 5), (8, 3)):
        for b in ((5, 1), (9, 4), (2, 7)):
            assert miss(d, cross(d, a, b)) == miss(d, a)*miss(d, b)
# puzzles and cards
assert cross(3, (2, 1), (2, 1)) == (7, 4) and cross(3, (2, 1), (7, 4)) == (26, 15) and miss(3, (26, 15)) == 1
assert miss(83, (9, 1)) == -2 and cross(83, (9, 1), (9, 1)) == (164, 18) and miss(83, (82, 9)) == 1
assert abs(1+1/3+1/12-1/(12*34)-577/408) < 1e-15 and round(577/408, 9) == 1.414215686 and round(r, 9) == 1.414213562
# home: a strip that is twice as long and half as wide
assert 16*9 == 144 == 32*4.5 and 665-598 == 67
print('T1 8.2 ok')
