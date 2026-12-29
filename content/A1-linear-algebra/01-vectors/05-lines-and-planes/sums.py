"""Check the numbers of A1 1.5. Run: python3 sums.py"""
from math import atan, degrees, hypot, isclose, radians, sqrt, tan


def road(p, d, t):
    return tuple(a+t*b for a, b in zip(p, d, strict=True))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


# metres: to the right, forward, and up from the river. Two windows, and two tubes
left, right, a, o = (0, 0, 45), (10, 0, 45), (1, 10, -2), (1, 20, 1)
assert [road(left, a, t) for t in (1, 2, 20)] == [(1, 10, 43), (2, 20, 41), (20, 200, 5)]
assert road(right, o, 10) == (20, 200, 55)
assert road(left, a, -1) == (-1, -10, 47)                      # behind the window
# on the map there is one crossing: t = 10+s and 10t = 20s
assert [(t, s) for t in range(-50, 51) for s in range(-50, 51) if road(left, a, t)[:2] == road(right, o, s)[:2]] == [(20, 10)]
assert 55-5 == 50 and 55-45 == 10
# the tube of Oliver, turned down to the lamp
assert road(right, (1, 20, -4), 10) == road(left, a, 20)
# seen from the side they have the same height only at the windows, ten metres apart: 45-2y/10 = 45+y/20
assert all((45-.2*y == 45+.05*y) == (y == 0) for y in range(0, 400))
# the shortest way from one road to the other, with the cross product of 1.6
n = (a[1]*o[2]-a[2]*o[1], a[2]*o[0]-a[0]*o[2], a[0]*o[1]-a[1]*o[0])
assert n == (50, -3, 10) and dot(n, a) == 0 == dot(n, o)
gap = abs(dot(n, (10, 0, 0)))/sqrt(dot(n, n))
assert 9.7 < gap < 9.9
# half a degree of the tube, two hundred metres away
w = 200*(1/57.2958)/2
assert 1.7 < w < 1.8
# the two directions differ by less than three degrees, so half a degree moves the crossing by tens of metres
da, do = degrees(atan(1/10)), degrees(atan(1/20))
assert 2.8 < da-do < 2.9
y = 10/(tan(radians(da+.5))-tan(radians(do)))
assert 165 < y < 175
# the height of a star that rises: the sky turns 15 degrees in an hour, so 15 minutes are at most 3.75 degrees
assert 360/24*.25 == 3.75

# puzzle 1: the boat of the handbook
boat = [road((1, 3), (2, -1), t) for t in (-1, 0, 1, 2, 3)]
assert boat == [(-1, 4), (1, 3), (3, 2), (5, 1), (7, 0)] and all(x+2*y == 7 for x, y in boat) and dot((1, 2), (2, -1)) == 0
# puzzle 2: the roads cross at (6, 3), and the boats are there at different times
assert road((0, 0), (2, 1), 3) == (6, 3) == road((6, 1), (0, 1), 2)
assert min(hypot(2*t-6, t-1-t) for t in [k/100 for k in range(0, 1000)]) == 1.0 and road((0, 0), (2, 1), 3) == (6, 3) and road((6, 1), (0, 1), 3) == (6, 4)
# puzzle 3: the floor z = 5
assert road(left, a, 20)[2] == 5 and isclose((45-5)/2, 20)
print('sums: ok')
