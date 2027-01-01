"""The numbers of tale 10.3: fields inside a round floor and fields on its edge, boards along y = x², and the dust of the fractions."""
from fractions import Fraction as F
from math import pi


def kind(i, j, k):
    """The field from (i/k, j/k) to ((i+1)/k, (j+1)/k): 'in' the disc of radius 1, 'out' of it, or on its 'edge'."""
    near = sum(min(abs(c), abs(c + 1))**2 for c in (i, j))
    far = sum(max(abs(c), abs(c + 1))**2 for c in (i, j))
    return 'in' if far <= k * k else 'out' if near >= k * k else 'edge'


def fields(k):
    return {(i, j): kind(i, j, k) for i in range(-k, k) for j in range(-k, k)}


def count(k):
    kinds = list(fields(k).values())
    return kinds.count('in'), kinds.count('edge')


ROWS = {k: count(k) for k in (2, 4, 16, 128)}


def boards(n):
    """The boards along y = x² from 0 to 1: the strip i of n needs a board from (i/n)² to ((i+1)/n)²."""
    return [(F(i, n), F(i, n)**2, F(i + 1, n), F(i + 1, n)**2) for i in range(n)]


if __name__ == '__main__':
    assert ROWS == {2: (4, 12), 4: (32, 28), 16: (732, 124), 128: (50920, 1020)}, ROWS
    for k, (a, b) in ROWS.items():
        assert b == 8 * k - 4 and a / k**2 < pi < (a + b) / k**2
        # no corner of a field lies on the edge, apart from the four ends of the axes: so "edge field" has no doubtful case
        assert sum(i * i + j * j == k * k for i in range(1, k) for j in range(1, k)) == 0
    shown = {k: [round(v / k**2, 3) for v in (a, a + b, b)] for k, (a, b) in ROWS.items()}
    assert shown == {2: [1, 4, 3], 4: [2, 3.75, 1.75], 16: [2.859, 3.344, .484], 128: [3.108, 3.170, .062]}, shown
    assert all(count(k)[1] <= 8 * k - 4 for k in range(1, 60))
    for n in (4, 8, 100):
        assert sum((c - a) * (d - b) for a, b, c, d in boards(n)) == F(1, n)
    # the boards for the dust: 1/2, 1/4, 1/8 ... of the allowed area stay below the allowed area
    assert all(sum(F(1, 2**j) for j in range(1, m)) < 1 for m in range(1, 40))
    # a height of 5 metres on the edge, where it was 1: the upper sum grows by 4 times the area of the edge fields, for 128 strips by about 0.25
    assert round(4 * 1020 / 128**2, 3) == .249 and 8 / 1000 == .008 < .105 * .148
    assert int(1000 * pi / 10) == 314
    # in each field of the net with n strips there is a place with two fractions: its corner. And a place with a root: corner + (1/n)(1/√2).
    assert 0 < 2**-.5 < 1
    print('ok')
