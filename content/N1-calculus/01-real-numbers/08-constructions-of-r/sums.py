"""The numbers of N1 1.8: heaps of fractions, two rows to one place, and a sum of heaps."""
from fractions import Fraction as F
from math import isqrt


def heap_one(q):
    return q < 1


def heap_root(q):
    return q <= 0 or q * q < 2


def low(k):
    return F(isqrt(2 * 10 ** (2 * k)), 10 ** k)


def high(k):
    return low(k) + F(1, 10 ** k)


def split(p, r, s):
    """Two fractions below r and s whose sum is p, for p < r + s."""
    d = (r + s - p) / 2
    return r - d, s - d


if __name__ == '__main__':
    assert [low(k) for k in range(4)] == [1, F('1.4'), F('1.41'), F('1.414')]
    assert [high(k) for k in range(4)] == [2, F('1.5'), F('1.42'), F('1.415')]
    grid = [F(p, q) for q in range(1, 25) for p in range(-3 * q, 3 * q + 1)]
    for heap in (heap_one, heap_root):
        assert any(map(heap, grid)) and not all(map(heap, grid))
        row = [heap(q) for q in sorted(grid)]
        assert row == sorted(row, reverse=True)  # first the members, then the rest
    # no last one: from q the heap has a larger member
    for q in grid:
        if heap_one(q):
            assert q < (q + 1) / 2 and heap_one((q + 1) / 2)
        if heap_root(q) and q > 0:
            better = (2 * q + 2) / (q + 2)
            assert q < better and heap_root(better)
    assert split(F('0.8'), F(1, 2), F(1, 3)) == (F(29, 60), F(19, 60))
    assert F(1, 2) + F(1, 3) == F(5, 6)
    # the terms of the first row from number k on lie within 1/10^k of each other
    assert all(abs(low(i) - low(j)) < F(1, 10 ** k) for k in range(6) for i in range(k, 9) for j in range(k, 9))
    # one third and two thirds, added with rows from below and with rows from above
    below = [(F(10 ** k // 3, 10 ** k), F(2 * 10 ** k // 3, 10 ** k)) for k in (1, 2, 3)]
    above = [(a + F(1, 10 ** k), b + F(1, 10 ** k)) for k, (a, b) in enumerate(below, 1)]
    assert below == [(F('0.3'), F('0.6')), (F('0.33'), F('0.66')), (F('0.333'), F('0.666'))]
    assert above == [(F('0.4'), F('0.7')), (F('0.34'), F('0.67')), (F('0.334'), F('0.667'))]
    assert [a + b for a, b in below] == [F('0.9'), F('0.99'), F('0.999')]
    assert [a + b for a, b in above] == [F('1.1'), F('1.01'), F('1.001')]
    assert [sum(y) - sum(x) for x, y in zip(below, above, strict=True)] == [F('0.2'), F('0.02'), F('0.002')]
    print('ok')
