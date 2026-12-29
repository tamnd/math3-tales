"""Checks each number of N2 1.1: the shouts, the two maps, the segment and the puzzles."""
from fractions import Fraction as F


def add(p, q): return tuple(a+b for a, b in zip(p, q, strict=True))
def sub(p, q): return tuple(a-b for a, b in zip(p, q, strict=True))
def part(p, q, t): return tuple(a+t*(b-a) for a, b in zip(p, q, strict=True))


CLOCK, WELL, HUT, ROOF, SHED = (0, 0), (2, 2), (3, 1), (5, 3), (7, 5)
NOTE = (3, 1)

# Barsev reads the place of the hut as a step, first from the well and then from the roof
assert add(WELL, NOTE) == ROOF
lost = add(ROOF, NOTE)
assert lost == (8, 4)
assert sub(HUT, lost) == (-5, -3) and add(lost, (-5, -3)) == HUT
assert sub(ROOF, HUT) == WELL and sub(lost, HUT) == ROOF  # wrong by the place where he stood
assert add(CLOCK, NOTE) == HUT

# the map of Edmund has its nought at the shed
def his(p): return sub(p, SHED)
assert his(SHED) == (0, 0) and his(HUT) == (-4, -4)
assert add(HUT, SHED) == (10, 6) and add(his(HUT), his(SHED)) == (-4, -4) == his(HUT)
assert his((10, 6)) != (-4, -4)  # the two sums are two different places
assert part(HUT, SHED, F(1, 2)) == ROOF and part(his(HUT), his(SHED), F(1, 2)) == (-2, -2) == his(ROOF)
assert sub(SHED, HUT) == (4, 4) == sub(his(SHED), his(HUT))
assert sub(SHED, ROOF) == (2, 2)

# the puzzles
assert sub(WELL, (6, 1)) == (-4, 1) and add(WELL, (-4, 1)) == (-2, 3)
assert part(HUT, SHED, F(1, 4)) == (4, 2)
assert his(WELL) == (-5, -3) and add((-5, -3), SHED) == WELL and sub(SHED, WELL) == (5, 3)

# the play: from, target and the right step of each job. In job 3 the numbers are those of Edmund
JOBS = [((2, 2), (3, 1), (1, -1)), ((8, 4), (3, 1), (-5, -3)), ((1, 5), (3, 1), (2, -4)), ((3, 1), (5, 3), (2, 2))]
for start, target, step in JOBS:
    assert add(start, step) == target and all(0 <= a <= 9 for a in start+target)
assert his((1, 5)) == (-6, 0) and sub(his(HUT), his((1, 5))) == (2, -4)
print('N2 1.1: all numbers are right')
