"""The numbers of A1 13.6: a tidy valley of eight times eight fields, five pieces, three ways to pack a bag, and a walk into a pond."""
from math import cos, hypot, isclose, pi, sin, sqrt

SIGNS = ('++++++++', '++++----', '++----++', '++--++--', '+--++--+')
STRIPS = tuple(tuple(1 if c == '+' else -1 for c in row) for row in SIGNS)
WEIGHTS = (20, 10, 4, 2, 1)
SIGMA = tuple(8 * w for w in WEIGHTS)
WATER, BAG = 8, 40


def first(k):
    """The map that is put together from the first k pieces."""
    return tuple(tuple(sum(w * p[i] * p[j] for w, p in zip(WEIGHTS[:k], STRIPS, strict=False)) for j in range(8)) for i in range(8))


VALLEY = first(5)
OLIVER = tuple(row if i < 5 else (0,) * 8 for i, row in enumerate(VALLEY))
ALICE = tuple(tuple(v if v >= 13 else 0 for v in row) for row in VALLEY)
FAST, SLOW, EQUAL = SIGMA, (100, 90, 80, 70, 60), (70,) * 5


def misses(m):
    return [a - b for p, q in zip(VALLEY, m, strict=True) for a, b in zip(p, q, strict=True)]


def typical(m):
    """The root of the average of the squares of all misses."""
    return sqrt(sum(d * d for d in misses(m)) / 64)


def share(s, k):
    return sum(v * v for v in s[:k]) / sum(v * v for v in s)


if __name__ == '__main__':
    fields = [v for row in VALLEY for v in row]
    assert {v: fields.count(v) for v in fields} == dict.fromkeys((37, 35, 25, 23, 13, 11, 9, 7), 8)
    assert VALLEY[0] == (37, 35, 23, 25, 9, 7, 11, 13) and fields.count(7) == sum(v < WATER for v in fields) == 8
    # the strips have the length sqrt(8) and stand at right angles, so the singular values are 8 times the weights
    assert all(sum(a * b for a, b in zip(p, q, strict=True)) == (8 if p is q else 0) for p in STRIPS for q in STRIPS)
    assert SIGMA == (160, 80, 32, 16, 8)
    # three ways to pack
    assert sum(v != 0 for row in OLIVER for v in row) == sum(v != 0 for row in ALICE for v in row) == BAG == 40 and 13 * 3 <= BAG < 14 * 3
    assert [round(typical(m), 2) for m in (OLIVER, ALICE, first(2))] == [13.98, 5.6, 4.58]
    assert {v for row in first(1) for v in row} == {20} and {v for row in first(2) for v in row} == {30, 10}
    # the bill
    bill = [(17 * k, max(map(abs, misses(first(k)))), round(typical(first(k)), 2)) for k in range(1, 6)]
    assert bill == [(17, 17, 11), (34, 7, 4.58), (51, 3, 2.24), (68, 1, 1), (85, 0, 0)]
    # the error without looking
    assert 32 * 32 + 16 * 16 + 8 * 8 == 1344 and round(sqrt(1344), 2) == 36.66 and isclose(sqrt(1344) / 8, typical(first(2)))
    assert sum(v * v for v in SIGMA) == 33344 and 160 * 160 + 80 * 80 == 32000 and round(100 * 32000 / 33344) == 96
    # each arrow in the sheet of the two best arms is pulled at least 80
    assert min(hypot(160 * cos(i * pi / 180), 80 * sin(i * pi / 180)) for i in range(360)) >= 80
    assert [round(100 * share(s, 2)) for s in (FAST, SLOW, EQUAL)] == [96, 55, 40]
    # the walk: fields five to eight of the first row
    assert VALLEY[0][4:] == (9, 7, 11, 13) and first(2)[0][4:] == (10,) * 4 and WATER - 7 == 1 and 10 - 7 == 3 < typical(first(2)) < 10
    # think about it
    assert round(hypot(1, .5), 3) == 1.118
    assert 10 * (200 + 300 + 1) == 5010 and 200 * 300 == 60000 and 119 * 501 < 60000 < 120 * 501
