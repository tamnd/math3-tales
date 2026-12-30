"""The numbers of the workshop of G1 5: ten strips on a string, the last rug that is needed, the rim of a cup, and the puzzles."""
from fractions import Fraction as F
from itertools import chain, combinations
from math import atan, pi

# the ten strips in centimetres, on a string from 0 to 24; an edge does not belong to its strip
STRIPS = {'A': (-1, 7), 'B': (-1, 4), 'C': (3, 9), 'D': (6, 13), 'E': (8, 17), 'F': (12, 19), 'G': (13, 20), 'H': (16, 22), 'I': (18, 26), 'J': (20, 26)}
LONG = 24
BEST, TRAP = 'ADFI', 'ADGI'
MARKS = (0, 7, 13, 19)
REACH = (2, 5, 10, 20, 50, 100, 200)
CUP = 4  # radius of the cup in centimetres


def bare(keep, lo=0, hi=LONG):
    """The closed pieces [a, b] of the string [lo, hi], perhaps with a = b, that the open strips leave bare."""
    out, at = [], lo
    for a, b in sorted(keep):
        if a >= at:
            out.append((at, a))
        at = max(at, b)
    if at <= hi:
        out.append((at, hi))
    return out


def covers(names):
    return bare([STRIPS[x] for x in names]) == []


def greedy():
    """Among the strips over the first bare place keep the one that reaches farthest."""
    at, out = 0, ''
    while at <= LONG:
        out += max((x for x, (a, b) in STRIPS.items() if a < at < b), key=lambda x: STRIPS[x][1])
        at = STRIPS[out[-1]][1]
    return out


def kept(e, n):
    """What a rug over 0 up to e, rug number n and a rug over 1 leave bare of [0, 1]."""
    return bare([(F(-1), e), (F(1, n + 1), F(1)), (F(9, 10), F(2))], F(0), F(1))


def rest(x):
    """A cup of radius CUP stands on the line. The rim from the top down to the bead whose shadow is x centimetres from the foot."""
    return CUP * 2 * atan(2 * CUP / x) if x else CUP * pi


def topologies(n):
    full, every = (1 << n) - 1, range(1 << n)
    for k in range(1 << ((1 << n) - 2)):
        t = {0, full} | {s for s in every if 0 < s < full and k >> (s - 1) & 1}
        if all(a & b in t and a | b in t for a in t for b in t):
            yield t


if __name__ == '__main__':
    # the game: all ten cover, four are the fewest, the four are unique, and the longest strip is not one of them
    assert covers(STRIPS) and greedy() == BEST and covers(BEST)
    sets = [''.join(c) for c in chain.from_iterable(combinations(STRIPS, k) for k in range(11))]
    good = [c for c in sets if covers(c)]
    assert min(map(len, good)) == 4 and [c for c in good if len(c) == 4] == [BEST]
    length = {x: b - a for x, (a, b) in STRIPS.items()}
    assert [x for x in length if length[x] == max(length.values())] == ['E'] and 'E' not in BEST
    on = {x: min(b, LONG) - max(a, 0) for x, (a, b) in STRIPS.items()}
    assert max(on, key=on.get) == 'E' and list(on.values()).count(on['E']) == 1
    assert bare([STRIPS[x] for x in TRAP]) == [(13, 13)]
    assert all(sum(a < m < b for m in MARKS) <= 1 for a, b in STRIPS.values())
    stuck = [c for c in good if not any(covers(c.replace(x, '')) for x in c)]
    assert sorted(map(len, stuck)) == [4] + 13 * [5] + [6] and 'BCDFHJ' in stuck and 'ACEHI' in stuck and 'ACEGI' in stuck
    # with the longest strip five are needed
    assert min(len(c) for c in good if 'E' in c) == 5
    # the second experiment: a rug over 0 up to 1/q
    for q in REACH:
        assert kept(F(1, q), q) == [] and kept(F(1, q), q - 1) == [(F(1, q), F(1, q))]
        assert all(kept(F(1, q), n) == [(F(1, q), F(1, n + 1))] for n in range(1, q))
    assert bare([(F(-1), F(2, 3)), (F(1, 3), F(2))], F(0), F(1)) == []
    # the cup: 8 cm across, the rim is 25.1 cm
    assert round(2 * pi * CUP, 1) == 25.1
    assert [round(rest(x), 1) for x in (0, 8, 16, 24, 80)] == [12.6, 6.3, 3.7, 2.6, .8] and round(rest(800), 2) == .08
    assert round(2 * rest(80), 1) == 1.6 and rest(800000) < .0001 and round(100 * 2 * rest(80) / (2 * pi * CUP)) == 6
    # puzzle 2: 33 taps, five halvings
    n = 33
    for want in (17, 9, 5, 3, 2):
        n = -(-n // 2)
        assert n == want
    # puzzle 3: the whole number n lies under rug (n-1, n+1) only
    assert all([m for m in range(-9, 10) if m - 1 < n < m + 1] == [n] for n in range(-8, 9))
    # puzzle 5: the aisle with 1/(1+y^2) metres on each side
    assert F(1, 1 + 3**2) == F(1, 10) and F(1, 1 + 7**2) == F(1, 50)
    # puzzle 6: the only Hausdorff topology on three points is the one with all eight sets
    def apart(t, x, y):
        return any(a >> x & 1 and b >> y & 1 and not a & b for a in t for b in t)
    assert [len(t) for t in topologies(3) if all(apart(t, x, y) for x, y in ((0, 1), (0, 2), (1, 2)))] == [8]
    # puzzle 8: x^2 - 10x has the lowest value -25 at 5, and x/(1+x^2) stays between -1/2 and 1/2
    assert min((x * x - 10 * x, x) for x in range(-50, 51)) == (-25, 5) and 0 * 0 - 0 == 10 * 10 - 10 * 10
    assert all(abs(F(x, 10) / (1 + F(x, 10)**2)) <= F(1, 2) for x in range(-500, 501)) and F(1) / 2 == F(1, 2)
    print('ok')
