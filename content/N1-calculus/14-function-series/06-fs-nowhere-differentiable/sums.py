"""The hill of zigzags: every number of N1 14.6. Run it, and it checks itself."""
from fractions import Fraction as F
from math import floor


def zig(x):
    """The first layer: the distance from x to the nearest whole number."""
    return abs(x - floor(x + F(1, 2)))


def hill(n, x):
    """Height in metres after n evenings."""
    x = F(x)
    return sum((zig(2**k * x) / 2**k for k in range(n)), F(0))


def piece(n, x):
    """The straight piece over x after n evenings: left end, right end, slope. At a corner the piece to its right."""
    a = F(floor(F(x) * 2**n), 2**n)
    b = a + F(1, 2**n)
    return a, b, (hill(n, b) - hill(n, a)) * 2**n


if __name__ == '__main__':
    assert [[str(hill(n, x)) for x in (F(1, 2), F(1, 4), F(1, 8))] for n in (1, 2, 3, 10)] == [
        ['1/2', '1/4', '1/8'], ['1/2', '1/2', '1/4'], ['1/2', '1/2', '3/8'], ['1/2', '1/2', '3/8']]
    assert [round(float(hill(n, F(1, 3))), 3) for n in (1, 2, 3, 10)] == [.333, .5, .583, .666]
    # all layers after evening n: each at most 1/2**(k+1), together 1/2**n
    for n in range(1, 9):
        points = [F(j, 2**11) for j in range(2**11 + 1)]
        assert max(hill(11, x) - hill(n, x) for x in points) <= F(1, 2**n)
        # the corners of evening n never move again
        assert all(hill(n, F(j, 2**n)) == hill(12, F(j, 2**n)) for j in range(2**n + 1))
        # the middle of each piece is lifted by half the width of the piece
        w = F(1, 2**n)
        for j in range(2**n):
            a, b = j * w, (j + 1) * w
            assert hill(n + 1, (a + b) / 2) == (hill(n, a) + hill(n, b)) / 2 + w / 2
    assert float(1000 * F(1, 2**10)) < 1
    slopes = {str(x): [int(piece(n, x)[2]) for n in range(1, 9)] for x in (F(0), F(1, 3), F(3, 10), F(1, 2))}
    assert slopes == {
        '0': [1, 2, 3, 4, 5, 6, 7, 8], '1/3': [1, 0, 1, 0, 1, 0, 1, 0], '3/10': [1, 0, 1, 2, 1, 0, 1, 2], '1/2': [-1, 0, 1, 2, 3, 4, 5, 6]}, slopes
    # the piece above the quarter from 1/4 to 1/2 is a quarter-size copy
    assert all(hill(12, F(1, 4) + F(j, 1024)) == F(1, 2) + hill(10, F(j, 256)) / 4 for j in range(257))
    # question 3: with teeth of height 1/4**k the hill is x(1 - x), after n evenings exactly at the corners
    for j in range(129):
        x = F(j, 128)
        assert sum(zig(2**(k - 1) * x) * 2 / 4**k for k in range(1, 8)) == x * (1 - x)
    print('ok')
