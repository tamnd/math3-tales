"""The numbers of the tale "An Endless Shelf and a Small Basket": baskets of jars, two bills for one thing, tails of lists."""
from fractions import Fraction
from itertools import product

ORDER = (3, -1, 0, 0, 2)          # 3 - x + 2x⁴ as the list of its amounts
STAIRS = [(1,) * (k + 1) for k in range(6)]   # 1, 1 + x, 1 + x + x², ...


def pack(amounts, jars):
    """The sum of the jars, each with its amount. A jar is a list that goes on with zeros."""
    size = max(len(j) for j in jars)
    return tuple(sum(a * (j[k] if k < len(j) else 0) for a, j in zip(amounts, jars, strict=True)) for k in range(size))


def single(k, size):
    return tuple(int(i == k) for i in range(size))


def rank(rows):
    rows, r = [[Fraction(a) for a in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                q = rows[i][c] / rows[r][c]
                rows[i] = [a - q * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


if __name__ == '__main__':
    assert pack(ORDER, [single(k, 5) for k in range(5)]) == ORDER
    assert pack((1,) * 23, [single(k, 30) for k in range(23)]) == (1,) * 23 + (0,) * 7
    assert pack((0, 1), [(1,), (1, 1)]) == pack((1, 1), [(1,), (0, 1)]) == (1, 1)     # two bills for 1 + x
    for k in range(1, 6):
        assert pack((-1, 1), [STAIRS[k - 1], STAIRS[k]]) == single(k, k + 1)          # x^k is one jar less the one before
    assert rank([s + (0,) * (6 - len(s)) for s in STAIRS]) == 6
    assert rank([(1, 0), (0, 1), (1, 1)]) == 2
    # with the list 1, 1, 1, ... as one more jar all lists are constant from some place on, and 1, 2, 3, ... is not
    for amounts in product(range(-2, 3), repeat=4):
        tail = pack(amounts, [single(0, 9), single(1, 9), single(2, 9), (1,) * 9])[3:]
        assert len(set(tail)) == 1
    # the numbering of the baskets: step n takes the jars 1 to n and fractions with numerator and denominator at most n
    steps = [{Fraction(p, q) for p in range(-n, n + 1) for q in range(1, n + 1)} for n in (1, 2)]
    assert sorted(steps[0]) == [-1, 0, 1] and len(steps[1]) == 7 and len(list(product(steps[1], repeat=2))) == 49
    assert pack((1, -1), [(1, 1, 1), (1, 1)]) == (0, 0, 1)                            # the two bills of x² with the last row
    # the questions at the end
    assert pack((1, 2, 4), [(1,), (1, 1), (1, 1, 1)]) == (7, 6, 4)
    assert pack((1, 1, -1), [(1, -1), (0, 1, -1), (1, 0, -1)]) == (0, 0, 0)
    print('ok')
