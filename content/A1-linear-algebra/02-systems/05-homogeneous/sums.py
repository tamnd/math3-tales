"""The numbers of A1 2.5 that a reader can check. A sort is (number, weight in 100 g, price in coins); a basket or exchange is (candles, jam, honey, nuts)."""
from fractions import Fraction as F
from itertools import product

CANDLE, JAM, HONEY, NUTS = (1, 1, 1), (1, 2, 3), (1, 4, 6), (1, 1, 2)
SORTS = (CANDLE, JAM, HONEY, NUTS)
LABEL = (9, 18, 26)


def label(v, sorts=SORTS):
    """The three lines of the label for v pieces of each sort."""
    return tuple(sum(n * s[i] for n, s in zip(v, sorts, strict=True)) for i in range(len(sorts[0])))


def rref(rows):
    """The reduced echelon form, with fractions."""
    m, r = [[F(x) for x in row] for row in rows], 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r: m[i] = [a - m[i][c] * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
        if r == len(m): break
    return m


# the old basket, the new one, and the one without any jam
assert label((2, 6, 1, 0)) == label((3, 3, 2, 1)) == label((4, 0, 3, 2)) == LABEL
# five full baskets hold the thirty jars; three out of each fill the five others, and ten bags of nuts are needed
assert 5 * 6 == 30 == 10 * 3 and 5 * 3 == 15 == 30 - 5 * 3 and 10 * 1 == 9 + 1
# Oliver's first tries: a jar of jam for a candle, and two jars for a candle and a jar of honey
assert label((1, -1, 0, 0)) == (0, -1, -2) and label((1, -2, 1, 0)) == (0, 1, 1)
# three jars of jam for two candles and a jar of honey: number and weight agree, the price is one coin short
assert label((2, -3, 1, 0)) == (0, 0, -1)
# and all exchanges of three sorts that keep number and weight are multiples of this one
assert [r[:3] for r in rref([[1, 1, 1], [1, 2, 4]])] == [[1, 0, -2], [0, 1, 3]]
# with the price there is only nothing for nothing
assert rref([[s[i] for s in SORTS[:3]] for i in range(3)]) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
# a candle for a bag of nuts: one coin too much; both together agree everywhere
assert label((-1, 0, 0, 1)) == (0, 0, 1)
assert tuple(a + b for a, b in zip((2, -3, 1, 0), (-1, 0, 0, 1), strict=True)) == (1, -3, 1, 1) and label((1, -3, 1, 1)) == (0, 0, 0)
assert label((2, -6, 2, 2)) == label((-1, 3, -1, -1)) == (0, 0, 0)
# the form with four sorts: the nuts are free
assert rref([[s[i] for s in SORTS] for i in range(3)]) == [[1, 0, 0, -1], [0, 1, 0, 3], [0, 0, 1, -1]]
# all baskets in the world that carry this label, and the postcard: 220 ways to pack nine things of four sorts
packs = [v for v in product(range(10), repeat=4) if sum(v) == 9]
assert len(packs) == 220 and [v for v in packs if label(v) == LABEL] == [(2, 6, 1, 0), (3, 3, 2, 1), (4, 0, 3, 2)]

# at home: four coins of 2 against three coins of 1 and one of 5
assert 4 == 3 + 1 and 4 * 2 == 3 * 1 + 5
assert rref([[1, 1, 1], [1, 2, 5]]) == [[1, 0, -3], [0, 1, 4]]
# puzzle 1: pencil 1, rubber 3, sharpener 4; the smallest exchange in whole things
small = [v for v in product(range(-6, 7), repeat=3) if any(v) and label(v, ((1, 1), (1, 3), (1, 4))) == (0, 0)]
assert (1, -3, 2) in small and all(v[0] % 1 == 0 and v == tuple(v[0] * x for x in (1, -3, 2)) for v in small)
# puzzle 2: candles and nuts on a label for number, weight, and weight with the basket (which weighs 5)
assert label((1, -1), ((1, 1, 1), (1, 1, 1))) == (0, 0, 0)
# puzzle 3: nuts for three coins
assert label((3, -6, 2, 1), (CANDLE, JAM, HONEY, (1, 1, 3))) == (0, 0, 0)
assert tuple(a + b for a, b in zip((2, 6, 1, 0), (3, -6, 2, 1), strict=True)) == (5, 0, 3, 1)
assert rref([[s[i] for s in (CANDLE, JAM, HONEY, (1, 1, 3))] for i in range(3)]) == [[1, 0, 0, -3], [0, 1, 0, 6], [0, 0, 1, -2]]
# any fourth sort gives an exchange: for one cake of soap (1, 3, 2) five candles go out
a, b, c = (-r[3] for r in rref([[s[i] for s in (CANDLE, JAM, HONEY, (1, 3, 2))] for i in range(3)]))
assert label((a, b, c, 1), (CANDLE, JAM, HONEY, (1, 3, 2))) == (0, 0, 0) and (a, b, c) == (-5, 7, -3)
print('ok')
