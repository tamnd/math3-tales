"""Check the numbers of A1 1.7. Run: python3 sums.py"""
from math import acos, comb, degrees, isclose, sqrt

CAT = """
0010001000
0011011000
0011111000
0010101000
0011111001
0001110001
0011111001
0111111101
0111111110
0110110000"""


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def size(a):
    return sqrt(dot(a, a))


def gap(a, b):
    return size([x-y for x, y in zip(a, b, strict=True)])


wed = [int(c) for c in CAT if c in '01']
tail = [(4, 9), (5, 9), (6, 9), (7, 9)]
other = [(4, 0), (5, 0), (6, 0), (7, 0)]
eye = (3, 5)
thu = wed[:]
for r, c in tail:
    assert thu[10*r+c] == 1
    thu[10*r+c] = 0
for r, c in [*other, eye]:
    assert thu[10*r+c] == 0
    thu[10*r+c] = 1

assert len(wed) == len(thu) == 100
assert wed[:4] == thu[:4] == [0, 0, 1, 0]                     # short, short, long, short
assert sum(wed) == 50 and sum(thu) == 51                      # 50 white buttons on Wednesday, 49 on Thursday: one is missing in the box
assert wed[99] == thu[99] == 0                                # the last place is white, and there lies the peppermint
assert ''.join(map(str, wed[:23])) == '00100010000011011000001'   # the 23 buttons of Friday: two ears and a bit

# the two nights
diff = [x-y for x, y in zip(wed, thu, strict=True)]
assert sorted(diff) == [-1]*5+[0]*91+[1]*4
assert gap(wed, thu) == 3
assert isclose(size(wed), 7.07, abs_tol=.005) and isclose(size(thu), 7.14, abs_tol=.005)
assert dot(wed, thu) == 46
cosine = 46/(size(wed)*size(thu))
assert isclose(cosine, .911, abs_tol=.0005) and isclose(degrees(acos(cosine)), 24.4, abs_tol=.05)

# a page from a coin: 52 places differ, and nine or fewer is out of the question
assert isclose(sqrt(52), 7.2, abs_tol=.02)
assert sum(comb(100, k) for k in range(10))/2**100 < 2e-18

# the same cat, pushed one button to the left
left = [x for r in range(10) for x in [*wed[10*r+1:10*r+10], 0]]
assert sum(left) == 50 and sum(x != y for x, y in zip(wed, left, strict=True)) == 38
assert isclose(gap(wed, left), 6.16, abs_tol=.005)

# the garden arrow of Monday and the small examples
assert (3-1)**2+(5-3)**2+(2-1)**2 == 9
assert 100*100 == 10000

# puzzles
assert dot((1, -1, 1, -1, 2), (1, -1, 1, -1, 2)) == 8 and isclose(sqrt(8), 2.83, abs_tol=.005)
assert dot((1, 2, -1, 0), (2, 0, 2, 7)) == 0
assert dot((.5, 2, 4.5, 1.25), (4, 1, 2, 3)) == 16.75
assert size([1]*4) == 2 and size([1]*100) == 10
assert isclose(degrees(acos(1/10)), 84.3, abs_tol=.05) and isclose(degrees(acos(1/sqrt(2))), 45)

# the cards
assert 176*176 == 30976
assert 23*73 == 1679
print('sums: ok')
