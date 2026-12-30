"""The numbers of A1 5.7: two countries that share a road, and other pairs of spaces."""
from fractions import Fraction as F

LEVEL = ((1, 1, 0), (1, -1, 0))      # the list of the first ambassador
STEEP = ((1, 0, 1), (1, 0, -1))      # the list of the second one
ROAD, NORTH, UP = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ORDER = (5, 4, 2)                    # keys of the one, keys of the other, keys for the common part
THREE = ((1, 0), (0, 1), (1, 1))     # three roads in one plane


def rank(rows):
    m, r = [[F(v) for v in row] for row in rows], 0
    for j in range(len(m[0])):
        k = next((i for i in range(r, len(m)) if m[i][j]), None)
        if k is not None:
            m[r], m[k] = m[k], m[r]
            for i in range(r + 1, len(m)):
                q = m[i][j] / m[r][j]
                m[i] = [a - q * b for a, b in zip(m[i], m[r], strict=True)]
            r += 1
    return r


def meet(u, w):
    """The dimension of the common part of two spaces that are given by bases: the free choices in u-recipe = w-recipe."""
    return len(u) + len(w) - rank((*u, *w))


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


if __name__ == '__main__':
    assert not set(LEVEL) & set(STEEP) and rank(LEVEL) == rank(STEEP) == 2
    assert add(*LEVEL) == add(*STEEP) == (2, 0, 0)
    assert meet(LEVEL, STEEP) == 1 and rank((*LEVEL, *STEEP)) == 3
    assert rank((*LEVEL, ROAD, NORTH)) == 2 and rank((*STEEP, ROAD, UP)) == 2 and rank((ROAD, NORTH, UP)) == 3
    # a u1 + b u2 = c w1 + d w2 only for a = b = c = d
    n = range(-3, 4)
    for a, b, c, d in ((a, b, c, d) for a in n for b in n for c in n for d in n):
        assert ((a + b, a - b, 0) == (c + d, 0, c - d)) == (a == b == c == d)
    # one step in each country gives a place that is in neither, and two ways to split one vector
    x = add(NORTH, UP)
    assert x == (0, 1, 1) and rank((*LEVEL, x)) == 3 == rank((*STEEP, x))
    assert add((1, 1, 0), UP) == add(NORTH, (1, 0, 1)) == (1, 1, 1)
    # five keys, four keys and two in common, as unit vectors
    unit = [tuple(int(i == j) for j in range(10)) for i in range(10)]
    u, w = unit[:5], unit[3:7]
    assert (len(u), len(w), meet(u, w)) == ORDER and rank((*u, *w)) == 7
    # the table of pairs: the dimension of the one, of the other, of the common part, of the sum
    e = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    pairs = (((e[0],), (e[0],), 1, 1), ((e[0],), (e[1],), 0, 2), ((e[0], e[1]), (e[2],), 0, 3), ((e[0], e[1]), (e[0], e[2]), 1, 3),
             ((e[0], e[1]), (e[2], e[3]), 0, 4))
    assert all(meet(u, w) == both and rank((*u, *w)) == total == len(u) + len(w) - both for u, w, both, total in pairs)
    # two spaces of dimension 7 among the lists of ten numbers
    assert 7 + 7 - 10 == 4 and meet(unit[:7], unit[3:]) == 4
    # three lines in a plane: any two share only the zero vector, and together they have dimension 2
    assert all(meet((THREE[i],), (THREE[j],)) == 0 for i, j in ((0, 1), (0, 2), (1, 2))) and rank(THREE) == 2
    # think about it
    p, q = ((1, 0, 0), (0, 1, 1)), ((1, 1, 1), (0, 0, 1))
    assert add(*p) == (1, 1, 1) and meet(p, q) == 1 and 4 + 4 - 6 == 2
    print('ok')
