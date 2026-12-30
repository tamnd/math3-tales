"""The numbers of A1 4.4: what can be built from two bricks, and polynomials from other polynomials."""
from fractions import Fraction as F

U, V = (2, 1), (1, 2)
WELL = (4, 5)
CART = [(3, 3), (4, 2), (0, 0)]
TARGET = (3, -2, 5)  # 3 - 2x + 5x^2
ORDINARY = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
STAIRS = [(1, 0, 0), (1, 1, 0), (1, 1, 1)]  # 1, 1 + x, 1 + x + x^2
CURVES = [(1, -2, 1), (0, 2, -2), (0, 0, 1)]  # (1-t)^2, 2t(1-t), t^2


def combine(numbers, bricks):
    return tuple(sum(c * b[i] for c, b in zip(numbers, bricks, strict=True)) for i in range(len(bricks[0])))


def address(place):
    """The two numbers a and b with a U + b V = place."""
    x, y = place
    return F(2 * x - y, 3), F(2 * y - x, 3)


def arc(points, t):
    """The place at the time t on the arc that three points describe."""
    return combine(((1 - t) ** 2, 2 * t * (1 - t), t ** 2), points)


if __name__ == '__main__':
    assert address(WELL) == (1, 2) and combine((1, 2), (U, V)) == WELL
    for place in [(x, y) for x in range(-4, 5) for y in range(-4, 5)]:
        assert combine(address(place), (U, V)) == place
    assert address((1, 0)) == (F(2, 3), F(-1, 3)) and address((-1, 1)) == (-1, 1) and address((0, 0)) == (0, 0)
    assert [address(p) for p in CART] == [(1, 1), (2, 0), (0, 0)]
    # only multiples of (2, 1): x is always twice y, and the well is not there
    assert WELL[0] != 2 * WELL[1]
    # 2 u + 1 v + 4 (3, 3) = 6 u + 5 v
    assert combine((2, 1, 4), (U, V, CART[0])) == combine((6, 5), (U, V)) == (17, 16)
    # polynomials
    assert combine(TARGET, ORDINARY) == TARGET and combine((5, -7, 5), STAIRS) == TARGET
    assert combine((1, -1, 0), [STAIRS[1], STAIRS[0], STAIRS[2]]) == (0, 1, 0) and combine((1, -1), [STAIRS[2], STAIRS[1]]) == (0, 0, 1)
    assert combine((1, 1), [(1, 1, 0), (0, 1, 1)]) == (1, 2, 1)  # and not 1 + x^2
    assert combine((1, 1, 1), CURVES) == (1, 0, 0) and combine((0, F(1, 2), 1), CURVES) == (0, 1, 0)
    # the questions
    assert combine((2, -1), [(1, 1, 0), (0, 1, 1)]) == (2, 1, -1)
    print('ok')
