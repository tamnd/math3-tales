"""The numbers of F1 11.6: the bounds of a heap, the move 10 x - 9 on the heap 0, 0.9, 0.99, ..., and the rolling from both sides."""
from fractions import Fraction as F


def roll(b):
    return (b + 2 / F(b)) / 2


def nines(n, digit=9):
    """The heap 0, 0.9, 0.99, ... with n digits at most."""
    return [F(int(str(digit) * k or '0'), 10**k) for k in range(n + 1)]


def digits(n):
    """The largest decimal with n digits after the point and a square below 2."""
    k = 0
    for i in range(n + 1):
        k *= 10 if i else 1
        while (k + 1)**2 < 2 * 100**i:
            k += 1
    return F(k, 10**n)


if __name__ == '__main__':
    heap = nines(12)
    assert heap[:4] == [0, F(9, 10), F(99, 100), F(999, 1000)] and all(x < 1 for x in heap)
    assert [10 * x - 9 for x in heap] == [-9] + heap[:-1]
    assert 10 * F(1) - 9 == 1 and [10 * x - 3 for x in nines(12, 3)] == [-3] + nines(12, 3)[:-1] and 10 * F(1, 3) - 3 == F(1, 3)
    assert digits(8) == F(141421356, 10**8)
    run = [F(2)]
    for _ in range(3):
        run.append(roll(run[-1]))
    assert run == [2, F(3, 2), F(17, 12), F(577, 408)]
    for b in {F(a, c) for c in range(1, 25) for a in range(c, 3 * c)}:   # a test, not a proof
        if b * b > 2:
            assert roll(b) < b and roll(b)**2 > 2
        else:
            assert (2 / b)**2 > 2 and roll(2 / b)**2 > 2 and 2 / roll(2 / b) > b and (2 / roll(2 / b))**2 < 2
