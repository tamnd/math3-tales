"""Checks each number of N2 2.2: the goat, the old ewe, the puzzles and the five animals of the play."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin

# the goat: 60/k to the east, 40 or 0 to the north. All numbers are paces from the post
goat = [(F(60, k), 40 if k % 2 else 0) for k in range(1, 200)]
assert goat[:6] == [(60, 40), (30, 0), (20, 40), (15, 0), (12, 40), (10, 0)]
assert round(hypot(*goat[4])) == 42 and hypot(*goat[4]) > hypot(*goat[3])
assert all(hypot(*p) > 30 for p in goat[::2])  # each second sound is outside of thirty paces

# the old ewe walks half of what is left
ewe = [(F(80, 2**k), F(60, 2**k)) for k in range(12)]
assert ewe[3] == (10, F('7.5')) and ewe[4] == (5, F('3.75'))
far = [F(100, 2**k) for k in range(12)]
for (x, y), d in zip(ewe, far, strict=True):
    assert x*x+y*y == d*d and max(x, y) <= d <= x+y
assert far[:5] == [100, 50, 25, F('12.5'), F('6.25')]
assert far[6] > 1 > far[7] and round(float(far[7]), 2) == 0.78  # the eighth sound
assert min(k for k in range(12) if far[k]*100 < 10)+1 == 11  # the width of a hand is 10 centimetres

# the puzzles
assert round(hypot(20, 30), 2) == 36.06 and hypot(20, 30)/36 > 1 > hypot(20, 30)/37
assert all(d < 3 for d in (2.9, 2.99, 2.999))

# the play: five animals, the place to which they come, or None
def turn(k): return (50*cos(k*pi/5), 50*sin(k*pi/5))


ANIMALS = [(lambda k: (64/2**(k-1), 48/2**(k-1)), (0, 0)), (lambda k: (60/k, 40*(k % 2)), None),
           (lambda k: (40+40/k, 30-30/k), (40, 30)), (turn, None), (lambda k: ((-1)**k*60/k, 40/k), (0, 0))]
for f, place in ANIMALS:
    if place:
        assert all(hypot(f(k)[0]-place[0], f(k)[1]-place[1]) < 1 for k in range(100, 400))
    else:
        assert all(hypot(f(k)[0]-f(k+1)[0], f(k)[1]-f(k+1)[1]) > 30 for k in range(1, 400))
    assert all(-62 <= f(k)[0] <= 82 and -52 <= f(k)[1] <= 52 for k in range(1, 101))
print('N2 2.2: all numbers are right')
