"""Every number of N1 1.3 that a reader can check."""
from fractions import Fraction as F
from math import sqrt


def step(q):
    """From a mark on one side of the landing to a mark on the same side that is nearer (tale 1.1)."""
    return (2 * q + 2) / (q + 2)


short, far = F('1.41421356'), F('1.41421357')                                   # the two cuts of Oliver
assert short ** 2 == F('1.9999999932878736') and short ** 2 < 2 < far ** 2 and str(float(far ** 2)).startswith('2.0000000215')

order = [1 - F(1, n) for n in range(2, 3000)]                                    # the order that nobody picked up
assert order[:5] == [F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(5, 6)] and order == sorted(order) and max(order) < 1
assert min(a for a in order if a > F(99, 100)) == F(100, 101)
assert min(a for a in order if a > F(999, 1000)) == F(1000, 1001) and F(999, 1000) in order     # puzzle 3
for hair in (F(1, 10), F(1, 100), F(7, 5000)):                                   # however thin the hair is, a thread is in it
    assert any(a > 1 - hair for a in order)

marks = sorted({F(p, q) for q in range(1, 61) for p in range(0, 2 * q + 1)})     # red and blue on the rope of Edmund
red, blue = [m for m in marks if m * m < 2], [m for m in marks if m * m >= 2]
assert max(red) < min(blue) and F(1) in red and F(3, 2) in blue and all(m * m != 2 for m in marks)
assert {F(1), F(7, 5), F(41, 29)} <= set(red) and {F(3, 2), F(17, 12)} <= set(blue) and F(3, 2) ** 2 == F(9, 4)
for m in marks:                                                                  # no last red one and no first blue one
    n = step(m)
    assert (m < n and n * n < 2) if m in red else (n < m and n * n > 2)
assert all(q < 2 for q in red) and F(-5) ** 2 > 2                                # so the table says: q < 0 or q * q < 2

strip = [20 * (1 - F(1, 2 ** k)) for k in range(1, 9)]                           # the strip of paper
assert [float(x) for x in strip[:4]] == [10, 15, 17.5, 18.75] and 20 - strip[-1] < F(1, 10) < 20 - strip[-2]

free = F('1.39')                                                                 # puzzle 1
assert free < (free + F('1.40')) / 2 < F('1.40')
threads = [F((-1) ** n, n) for n in range(1, 500)]                               # puzzle 2
assert threads[:5] == [-1, F(1, 2), F(-1, 3), F(1, 4), F(-1, 5)] and max(threads) == F(1, 2) and min(threads) == -1
assert max(F(3, 10), F(9, 10), F(1, 2)) == F(9, 10) and 1.41421356 < sqrt(2) < 1.41421357
