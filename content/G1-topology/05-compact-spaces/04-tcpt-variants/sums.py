"""Every number of G1 5.4 that a reader can check: the halving of the string, the dots on paper, the hops back, the road."""
from fractions import Fraction as F
from itertools import pairwise
from random import Random

# ten halvings
assert F(1, 2)**10 < F(1, 1000) < F(1, 2)**9

# the paper version: 20 dots, 16 cm, three halvings, always the half with more dots
least, cm = 20, F(16)
for _ in range(3): least, cm = -(-least//2), cm/2
assert (least, cm) == (3, 2)

# to and fro: forget every second hop
hops = [1 if n % 2 else 0 for n in range(1, 101)]
assert set(hops[1::2]) == {0} and set(hops[::2]) == {1}

# puzzle 1: inside the string from -2 to 2, near 1 and near -1, never at them
x = {n: (1 if n % 2 == 0 else -1)*(1+F(1, n)) for n in range(1, 2000)}
assert all(-2 <= v <= 2 and abs(v) != 1 for v in x.values())
assert x[1998]-1 < F(1, 1000) and -1-x[1999] < F(1, 1000)

# puzzle 2: one grain on each whole number, a garden of less than one step holds no second grain
assert all(abs(a-b) >= 1 for a in range(-9, 10) for b in range(-9, 10) if a != b)

# the road up to the square of the first infinite number: a house is (m, n), after m times all the numbers come n more
key = lambda h: h                              # Python compares pairs in the order of the road
smith, miller = (1, 0), (2, 0)
assert (0, 10**9) < smith < (1, 1) < miller and max([(0, 1000), (1, 3), (2, 0)], key=key) == miller

# a cricket that only hops back: from house 1000 at most 999 hops; from the third house after the blacksmith 3, then one, then k-1
def back(h, k):
    """The longest way back when the cricket takes house k as soon as he must choose a numbered house."""
    n = 0
    while h != (0, 1):
        h = (h[0], h[1]-1) if h[1] > (0 if h[0] else 1) else (h[0]-1, k); n += 1
    return n

assert back((0, 1000), 7) == 999
assert all(back((1, 3), k) == 3+1+k-1 for k in (1, 5, 1000))

# Alice's rugs: a few of them leave the house of the longest one bare
rng = Random(5)
for _ in range(200):
    few = [(rng.randrange(4), rng.randrange(50)) for _ in range(5)]; top = max(few)
    assert not any(top < a for a in few)

# the wall of switches: whatever hops are kept, some number has 0, 1, 0, 1, ... at those places of its binary digits
for _ in range(50):
    kept = sorted(rng.sample(range(1, 200), 12)); on = set(kept[1::2])
    t = sum(F(1, 2**n) for n in on)
    digits = [int(t*2**n) % 2 for n in kept]
    assert all(a != b for a, b in pairwise(digits))
