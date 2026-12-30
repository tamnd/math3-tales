"""The numbers of A1 3.5: the parcels, the order, the prices, the wrong mirror, the roads and the angle between two parcels."""
from math import acos, degrees, sqrt

K = ((1, 2), (2, 3), (0, 4))  # rows: tea, sugar, candles. Columns: small parcel, large parcel
ORDER = ((5,), (2,))
PRICES = ((4,), (3,), (2,))
CARD = ((1, 2, 1), (4, 3, 2))  # rows: weight, price. Columns: tea, sugar, candles
ROADS = ((0, 3, 5), (3, 0, 4), (5, 4, 0))
RIGHT, UP = ((1, 1), (0, 1)), ((1, 0), (1, 1))
WIDE, SWAP = ((2, 0), (0, 1)), ((0, 1), (1, 0))


def turned(m):
    return tuple(zip(*m, strict=True))


def product(a, b):
    assert len(a[0]) == len(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


GOODS = product(K, ORDER)
PARCEL_PRICES = product(turned(K), PRICES)
WRONG = product(turned(K), GOODS)
GRAM = product(turned(K), K)
LENGTHS = sqrt(GRAM[0][0]), sqrt(GRAM[1][1])
ANGLE = degrees(acos(GRAM[0][1] / LENGTHS[0] / LENGTHS[1]))

if __name__ == '__main__':
    assert turned(K) == ((1, 2, 0), (2, 3, 4)) and turned(turned(K)) == K
    assert GOODS == ((9,), (16,), (8,))
    assert WRONG == ((41,), (98,))
    assert PARCEL_PRICES == ((10,), (25,))
    assert product(turned(PRICES), GOODS) == ((100,),) == product(turned(PARCEL_PRICES), ORDER)
    assert product(PRICES, turned(GOODS)) == ((36, 64, 32), (27, 48, 24), (18, 32, 16))
    both = product(CARD, K)
    assert both == ((5, 12), (10, 25)) and turned(both) == product(turned(K), turned(CARD))
    assert len(product(turned(CARD), turned(K))) == 3
    assert turned(RIGHT) == UP
    quarter = ((0, -1), (1, 0))
    assert product(turned(quarter), quarter) == ((1, 0), (0, 1)) != product(UP, RIGHT)
    assert turned(ROADS) == ROADS
    assert GRAM == ((5, 8), (8, 29)) and round(8 / LENGTHS[0] / LENGTHS[1], 2) == .66
    assert product(WIDE, SWAP) == ((0, 2), (1, 0)) and product(SWAP, WIDE) == ((0, 1), (2, 0))
    # the questions
    assert turned(((1, 0, 2), (3, -1, 4))) == ((1, 3), (0, -1), (2, 4))
    a, back = ((2, 1), (1, 1)), ((1, -1), (-1, 2))
    assert product(a, back) == ((1, 0), (0, 1))
    s, k = ((1, 3), (3, 3)), ((0, 1), (-1, 0))
    assert tuple(tuple(x + y for x, y in zip(p, q, strict=True)) for p, q in zip(s, k, strict=True)) == ((1, 4), (2, 3))
    square = ('ROTAS', 'OPERA', 'TENET', 'AREPO', 'SATOR')
    assert tuple(''.join(c) for c in turned(square)) == square
