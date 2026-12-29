"""Checks each number of N2 2.1: the fence, the room of a place, the puzzles and the ropes of the play."""
from fractions import Fraction as F
from math import hypot, pi, sqrt

# the way from stone one at (4, 0) to the gate at (6.6, 0.74), in kilometres
assert round(hypot(6.6-4, 0.74)*10) == 27
assert round(2*pi*300) == 1885  # metres
assert 1885/3.8/1000*60 < 31  # half an hour for a slow walker

# the room of a place is 3 minus its distance. One length is 100 metres
ROOM = {F(2): 100, F('2.9'): 10, F('2.99'): 1, F('2.999'): F('0.1'), F(3): 0}
for d, metres in ROOM.items():
    assert (3-d)*100 == metres
    half = (d+3)/2
    assert (d < half < 3) == (d < 3)  # halfway from an inner place to the wire is an inner place

# puzzle 1: the sheep at (2, 2.1)
assert F(2)**2+F('2.1')**2 == F('8.41') == F('2.9')**2
assert (3-F('2.9'))*100 == 10
# puzzle 3: the balls with the radius 1 + 1/k
assert not F('1.01') < 1+F(1, 100) and all(F('1.01') < 1+F(1, k) for k in range(1, 100))
assert all(1 < 1+F(1, k) for k in range(1, 1000))
assert [1+F(1, k) for k in (1, 2, 3)] == [2, F(3, 2), F(4, 3)]

# the play: a place and the longest rope that stays on its side of the fence, in metres
ROPES = [F(90), F(9), F('0.9'), F('0.09')]
JOBS = [(F(2), 0), (F('2.9'), 1), (F('2.99'), 2), (F(3), None), (F('3.02'), 2)]
for d, best in JOBS:
    room = abs(3-d)*100
    fits = [i for i, r in enumerate(ROPES) if r <= room]
    assert (fits[0] if fits else None) == best
    assert all(r != room for r in ROPES)  # no rope ends exactly at the wire

# stone two is inside the fence, 21 metres from it
assert round((3-sqrt(1+2.6**2))*100) == 21
print('N2 2.1: all numbers are right')
