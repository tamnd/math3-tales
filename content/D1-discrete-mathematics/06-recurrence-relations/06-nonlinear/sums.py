"""The numbers of D1 6.6: a rule that squares, two rules that a new name makes tame, and the slab that no trick helps."""
from fractions import Fraction
from itertools import product
from math import log2


def pages(first, count):
    """The number of paths on the cover and on each page after it: each number is the square of the one before."""
    row = [first]
    while len(row) < count:
        row.append(row[-1]**2)
    return row


def slab(n):
    """All ways to cut a slab of n metres: it stays whole, or it is cut in the middle and each half has the same choice."""
    return [(n,)] + ([] if n == 1 else [a + b for a in slab(n // 2) for b in slab(n // 2)])


def sort(row):
    """Put a row in order by joining two ordered halves. The answer: the row and the number of times a stone was lifted."""
    if len(row) == 1:
        return row, 0
    (left, a), (right, b) = sort(row[:len(row) // 2]), sort(row[len(row) // 2:])
    out = []
    while left or right:
        front = left if not right or left and left[0] < right[0] else right
        out.append(front[0])
        front.pop(0)
    return out, a + b + len(out)


PAGE = pages(2, 12)
CUTS = [1]
while len(CUTS) < 8:
    CUTS.append(CUTS[-1]**2 + 1)
DIGITS = [len(str(v)) for v in PAGE]
SHARE = [Fraction(1)]
while len(SHARE) < 31:
    SHARE.append(SHARE[-1] / (1 + SHARE[-1]))

if __name__ == '__main__':
    assert PAGE[:6] == [2, 4, 16, 256, 65536, 4294967296] and all(v == 2**2**n for n, v in enumerate(PAGE))
    assert all(len(set(product('gb', repeat=2**n))) == PAGE[n] for n in range(5))
    assert [PAGE[i + 1] // PAGE[i] for i in range(4)] == [2, 4, 16, 256]
    three = pages(3, 3)
    assert three == [3, 9, 81] and [a + b for a, b in zip(PAGE, three, strict=False)] == [5, 13, 97] and 5**2 - 13 == 12 == 2 * 2 * 3
    # The digits, ten centimetres each, on a wall of 25 metres.
    assert DIGITS[5:12] == [10, 20, 39, 78, 155, 309, 617] and DIGITS[10] - 250 == 59 and str(PAGE[10])[:4] == '1797'
    # The bucket and the sorted stones.
    assert SHARE[:4] == [1, Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)] and SHARE[30] == Fraction(1, 31)
    for k in range(5):
        row = [(7 * i) % 2**k for i in range(2**k)]
        assert sort(row) == (sorted(row), k * 2**k)
    assert [k * 2**k for k in range(5)] == [0, 2, 8, 24, 64] and all(m == 2 * h + n for h, m, n in ((0, 2, 2), (2, 8, 4), (8, 24, 8), (24, 64, 16)))
    # The slab.
    assert CUTS[:7] == [1, 2, 5, 26, 677, 458330, 210066388901]
    assert all(len(set(slab(2**n))) == len(slab(2**n)) == CUTS[n] and all(sum(p) == 2**n for p in slab(2**n)) for n in range(5))
    assert sorted(slab(4)) == [(1, 1, 1, 1), (1, 1, 2), (2, 1, 1), (2, 2), (4,)]
    assert all(PAGE[n - 1] <= CUTS[n] < PAGE[n] for n in range(1, 8)) and [round(log2(v), 2) for v in CUTS[:5]] == [0, 1, 2.32, 4.7, 9.4]
    assert all(b + 1 <= a for a, b in zip(PAGE, CUTS, strict=False)) and all(2 * b + 1 >= 3 for b in CUTS)
    assert all(len(str(PAGE[n])) <= 2 * len(str(CUTS[n])) <= 2 * len(str(PAGE[n])) for n in range(8))
    # "Think about it": cubes from 2, the strength with two litres a day, and the half of a squared row.
    cube = [2]
    for _ in range(3):
        cube.append(cube[-1]**3)
    assert cube == [2, 8, 512, 134217728] and all(v == 2**3**n for n, v in enumerate(cube))
    x = Fraction(1)
    for n in range(10):
        assert x == Fraction(1, 2 * n + 1)
        x = x / (1 + 2 * x)
    shifted = [1]
    for _ in range(4):
        shifted.append(shifted[-1]**2 + 2 * shifted[-1])
    assert shifted == [1, 3, 15, 255, 65535] and [v + 1 for v in shifted] == PAGE[:5]
    # Aho and Sloane: the whole part of k to the power 2**n is the row 1, 2, 5, 26, 677.
    assert [int(1.5028368010497564**2**n) for n in range(6)] == CUTS[:6]
    print('6.6: all numbers are right')
