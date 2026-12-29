"""The numbers of A2 1.4: rods made with fractions, the dominoes, the prices and the books of the play."""
from fractions import Fraction
from functools import cache
from math import e, isqrt, pi, sqrt

# The rod across the plate lies between these marks, and no small fraction is equal to it.
assert 1.4 < 1.41 < 1.414 < sqrt(2) < 1.42 < 1.5 and all(isqrt(2*q*q)**2 != 2*q*q for q in range(1, 5000))
assert 3 < pi < 3.2 and str(e).startswith('2.718')

# Rods as rows of fractions over 1, sqrt2, sqrt3, sqrt5; sqrt6 is not among them.
ROD = {'1': (1, 0, 0, 0), '√2': (0, 1, 0, 0), '√3': (0, 0, 1, 0), '√5': (0, 0, 0, 1), '√8': (0, 2, 0, 0), '1 + √2': (1, 1, 0, 0)}


def rank(rows):
    rows, r = [[Fraction(x) for x in v] for v in rows], 0
    for c in range(4):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r+1, len(rows)):
            q = rows[i][c]/rows[r][c]; rows[i] = [a-q*b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def free(names):
    return rank([ROD[n] for n in names]) == len(names)


# The squares of a + b sqrt2 + c sqrt3 give sqrt6 for no small whole numbers over a common part.
near = min(abs(a+b*sqrt(2)+c*sqrt(3)-d*sqrt(6)) for d in range(1, 9) for a in range(-12, 13) for b in range(-12, 13) for c in range(-12, 13))
assert near > 1e-6
assert abs(sqrt(8)-2*sqrt(2)) < 1e-12 and abs(sqrt(12)-2*sqrt(3)) < 1e-12

# The play: no single book has a double. Which jobs can be bound?
NESTED = [['1'], ['1', '√2'], ['1', '√2', '√3']]
JOBS = [NESTED, [['1', '√2'], ['1 + √2', '√3']], [['1', '√2'], ['√3', '√5']], [['1', '√5'], ['√2', '√5'], ['1 + √2', '√5']], NESTED]
assert all(free(b) for j in JOBS for b in j)
bound = [free(sorted({n for b in j for n in b})) for j in JOBS]
assert bound == [True, False, True, False, True]
assert all(free(sorted({*JOBS[3][i], *JOBS[3][k]})) for i in range(3) for k in range(i))  # any two of the three can be bound

# Puzzle 2 and 3.
assert free(['1 + √2', '1']) and free(['1 + √2', '√2']) and rank([(1, 1, 0, 0), (1, -1, 0, 0)]) == 2
price = lambda a, b: Fraction(a)  # noqa: E731
assert price(3, 2) == 3 and [float(price(Fraction(x), 0)) for x in ('1.4', '1.41', '1.414')] == [1.4, 1.41, 1.414]


# Dominoes on four by four squares: the numbers at which no further one fits.
@cache
def ends(used=0):
    out = set()
    for i in range(16):
        for j in ([i+1] if i % 4 < 3 else []) + ([i+4] if i < 12 else []):
            if not used & (1 << i | 1 << j): out |= {k+1 for k in ends(used | 1 << i | 1 << j)}
    return frozenset(out or {0})


assert ends() == {6, 7, 8}
