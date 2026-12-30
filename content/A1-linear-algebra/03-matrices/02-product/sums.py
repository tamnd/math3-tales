"""The numbers of A1 3.2: the two machines for the shop sign, the boxes of Edmund, and the work of a product."""
STRETCH, TURN = ((2, 0), (0, 1)), ((0, -1), (1, 0))
GOODS = ((1, 2, 5), (4, 3, 2))  # kilograms and coins for one tin of tea, one bag of sugar, one sack of flour
BOXES = ((2, 1), (1, 2), (1, 3))  # tea, sugar and flour in one breakfast box and in one baking box
LOSE = ((0, 1), (0, 0))
SHADOW = ((1, 0), (0, 0))
ONE = ((1, 0), (0, 1))
CORNERS, STEPS = 100_000, 5  # the dragon of the film


def product(a, b):
    if len(a[0]) != len(b):
        raise ValueError('the inner sizes do not match')
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def times(m, x):
    return tuple(sum(a * b for a, b in zip(row, x, strict=True)) for row in m)


def entrywise(a, b):
    return tuple(tuple(x * y for x, y in zip(r, s, strict=True)) for r, s in zip(a, b, strict=True))


GOOD, BAD = product(TURN, STRETCH), product(STRETCH, TURN)  # the sign for the pillar, and the fat candle


if __name__ == '__main__':
    assert times(STRETCH, (1, 0)) == (2, 0) and times(TURN, (2, 0)) == (0, 2)
    assert times(STRETCH, (0, 1)) == (0, 1) and times(TURN, (0, 1)) == (-1, 0)
    assert GOOD == ((0, -1), (2, 0))
    assert times(TURN, (1, 0)) == (0, 1) and times(STRETCH, (0, 1)) == (0, 1)
    assert times(TURN, (0, 1)) == (-1, 0) and times(STRETCH, (-1, 0)) == (-2, 0)
    assert BAD == ((0, -2), (1, 0)) != GOOD
    assert entrywise(TURN, STRETCH) == ((0, 0), (0, 0))  # the sheet of Oliver
    c = product(GOODS, BOXES)
    assert c == ((9, 20), (13, 16))
    assert (1 * 1 + 2 * 2 + 5 * 3, 4 * 1 + 3 * 2 + 2 * 3) == (20, 16)
    assert times(c, (3, 2)) == (67, 71) == times(GOODS, times(BOXES, (3, 2)))  # three breakfast boxes and two baking boxes
    assert times(BOXES, (3, 2)) == (8, 7, 9)
    assert len(product(BOXES, GOODS)) == 3
    try:
        product(GOODS, GOODS)
    except ValueError:
        pass
    else:
        raise AssertionError
    tall = ((1, 0), (0, 3))
    assert product(STRETCH, tall) == product(tall, STRETCH) == ((2, 0), (0, 3))
    half = product(TURN, TURN)
    assert half == ((-1, 0), (0, -1))
    assert product(half, half) == ONE
    assert product(product(TURN, STRETCH), LOSE) == product(TURN, product(STRETCH, LOSE))
    assert product(LOSE, LOSE) == ((0, 0), (0, 0))
    assert times(LOSE, (1, 2)) == (2, 0) and times(LOSE, (2, 0)) == (0, 0)
    assert product(SHADOW, ONE) == product(SHADOW, ((1, 0), (0, 5)))  # the same shadow, two different sheets
    assert product(LOSE, ((1, 2), (3, 4))) == product(LOSE, ((5, 6), (3, 4))) == ((3, 4), (0, 0))
    assert STEPS * 4 * CORNERS == 2_000_000
    assert (STEPS - 1) * 8 + 4 * CORNERS == 400_032
    assert 1000 ** 3 == 10 ** 9 and 2 * 1000 ** 2 == 2_000_000
    assert times(LOSE, (2, 3)) == (3, 0)
    # answers
    lean = ((1, 1), (0, 1))
    assert product(lean, lean) == ((1, 2), (0, 1)) and product(product(lean, lean), lean) == ((1, 3), (0, 1))
    a, b = ((1, 2), (3, 4)), ((2, 0), (1, 3))
    assert product(a, b) == ((4, 6), (10, 12)) and product(b, a) == ((2, 4), (10, 14))
