"""Every number of N1 4.2 that a reader can check. The largest steps that hold, the bundles, and ninety stones."""
from fractions import Fraction as F
from itertools import accumulate
from math import isqrt, log

H = [F(0), *accumulate(F(1, n) for n in range(1, 701))]                      # out by, in metres, after n stones


def balance(n):
    """Push the pile of n stones out as far as it holds. A stone is two metres long. Give the step of each stone, from the top."""
    middle, steps = F(0), []                                                  # the middle of all above, counted from the end of the top stone inwards
    end = F(0)                                                                # the end of the stone at the bottom so far
    middle = F(1)
    for k in range(1, n+1):
        steps.append(middle-end)                                              # the next edge comes exactly under the middle
        end = middle
        middle = (k*middle+end+1)/(k+1)
    return steps


assert balance(40) == [F(1, n) for n in range(1, 41)]                         # so the steps are 1, 1/2, 1/3 and so on
assert F(1, 256)*100 < F(2, 5) and round(100/9, 1) == 11.1                    # stone nine: 4 mm or 11 cm


def stones(m):
    return next(n for n, h in enumerate(H) if h >= m)


assert [stones(m) for m in range(1, 7)] == [1, 4, 11, 31, 83, 227]
assert [stones(m)-(stones(m-1) if m > 1 else 0) for m in range(1, 7)] == [1, 3, 7, 20, 52, 144]
assert 0 < 4-H[30] < F(51, 10000)                                             # half a centimetre short
assert round(100/30, 1) == 3.3 and round(1000/300, 1) == 3.3                  # two fingers in cm, a crumb in mm
assert H[20]-H[10] > F(1, 2) and H[40]-H[20] > F(1, 2) and H[80]-H[40] > F(1, 2)
for k in range(1, 10):                                                        # each bundle
    b = [F(1, n) for n in range(2**(k-1)+1, 2**k+1)]
    assert len(b) == 2**(k-1) and min(b) == F(1, 2**k) and sum(b) >= F(1, 2) and H[2**k] >= 1+F(k, 2)
assert 1+F(8, 2) == 5 and 2**8 == 256
assert round(float(H[50]), 2) == 4.5 and round(float(H[70]), 2) == 4.83
assert round(float(H[81]), 3) == 4.978 and H[82] < 5 < H[83] and round(float(H[83]), 3) == 5.002
assert 81+9 == 90 and round(float(H[90]), 2) == 5.08 and 90*5 == 450 and 90-83 == 7
# the secret
h, n = 0.0, 0
while h < 10:
    n += 1
    h += 1/n
assert n == 12367
assert all(log(n) < H[n] <= 1+log(n) for n in range(1, 700))
# the puzzles
assert abs(10**6/(2*10**6+1)-.5) < 1e-6 and 1+F(18, 2) == 10 and 2**18 == 262144
assert all(isqrt(n) <= n for n in range(1, 100))                              # 1/sqrt(n) is at least 1/n
assert next(n for n in range(1, 100) if H[n]/2 > 1) == 4 and next(n for n in range(1, 100) if H[n]/2 > 2) == 31      # bricks and books
# the second card: harmonic stacks have half of H_n block lengths; with four blocks the best is 1.16789
assert round(float(H[4]/2), 3) == 1.042 and float(H[4]/2) < 1.16789 and float(H[3]/2) < 1
assert 2**3 == 8                                                              # twice as far with a row like the cube root of n
