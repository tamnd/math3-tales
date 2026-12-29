"""Every number of G1 5.3 that a reader can check: the pushes in the Unfinished Gallery, the round rugs, the strips."""
from fractions import Fraction as F
from math import sqrt

# the clock and the count
strips = [4, 3, 6, 3, 4]
assert len(strips) == 5 and sum(strips) == 20
assert 5+3+8 == 16

# the runner is |xy| < 1, in steps: ten steps to the north it reaches 1/10, a hundred steps 1/100
reach = lambda y: 1/F(y)
assert reach(10) == F(1, 10) and reach(100) == F(1, 100)
leaves = lambda push: 1/F(push)                 # a pole pushed by this much leaves the runner here
assert leaves(F(1, 250)) == 250 and leaves(F(1, 100)) == 2*leaves(F(1, 50))

# how long until the clack? A step of 0.75 m, 340 m/s in air, about 4000 m/s along wood
def wait(push_m, step=.75):
    way = step*step/push_m
    return way/340+way/4000

assert wait(.08e-3) < 24 < wait(.06e-3)         # a hair of 0.06 to 0.08 mm: twenty-four seconds
assert 5 < wait(5e-6)/60 < 10 < wait(2e-6)/60 < 15   # a thread of a spider of 2 to 5 thousandths of a millimetre: a pot of tea
assert wait(.015) < wait(.0075) < 1             # a finger, and half a finger

# round rugs of radius r on a pole of length 1, n of them with equal gaps: half the width of the strip
def half(n, r): return sqrt(max(0, r*r-1/(2*n)**2))

def fewest(r):
    """The least number of rugs when strips cover the unit square. Open strips must be wider than 1 together."""
    wide = [0.0]
    while wide[-1] <= 1+1e-9:
        t = len(wide); wide.append(max(wide[t-n]+2*half(n, r) for n in range(1, t+1)))
    return len(wide)-1

W = {n: 2*half(n, .3) for n in range(1, 7)}
assert W[1] == 0 and .331 < W[2] < .332 and .498 < W[3] < .499
assert W[2]*3 < 1 and W[3]*2 < 1                # 2+2+2 and 3+3 both miss by a hair
assert 2*W[2]+W[3] > 1.1                        # 2+3+2 is enough
assert fewest(.3) == 7 and fewest(.2) == 14

# equal gaps are the best that a pole can do: with two rugs in any other places the strip is not wider
for a in range(1, 100):
    for b in range(a, 100):
        p, q = a/100, b/100; far = max(p, 1-q, (q-p)/2)
        assert far >= .25-1e-12

# 5.2 and the rugs of radius 1, 2, 3, ...: the parabola leaves each of them
assert all((x := k+1)**2+x**4 > k*k for k in range(1, 50))
