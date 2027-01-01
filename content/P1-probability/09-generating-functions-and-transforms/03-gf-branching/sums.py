"""The numbers of P1 9.3: a family with 0, 1 or 2 children who carry the name, and three other families."""
import random
from fractions import Fraction as F
from itertools import product

QUINCE = [F(1, 4), F(1, 4), F(1, 2)]
SHRINK = [F(1, 2), F(1, 4), F(1, 4)]
EVEN = [F(1, 2), F(0), F(1, 2)]
SINGLE = [F(0), F(1), F(0)]


def value(p, s):
    return sum(c * s ** k for k, c in enumerate(p))


def mean(p):
    return sum(k * c for k, c in enumerate(p))


def ended(p, pages):
    """The chances that the name has ended by page 1, 2, 3 and so on after the first name."""
    out, q = [], F(0)
    for i in range(pages):
        q = value(p, q) if i < 6 else value(p, float(q))
        out.append(q)
    return out


def second(p):
    """The law of the number of names on the second page after the first, from all cases."""
    out = [F(0)] * 5
    for k, c in enumerate(p):
        for kids in product(range(3), repeat=k):
            w = c
            for i in kids:
                w *= p[i]
            out[sum(kids)] += w
    return out


def families(count=10000, seed=1, pages=100, large=200):
    """Invented families. A family with 200 names on one page is taken as safe: it would end with the chance 1 to 2 to the power 200."""
    r, lost = random.Random(seed), 0
    for _ in range(count):
        z = 1
        for _ in range(pages):
            z = sum(r.choice((0, 1, 2, 2)) for _ in range(z))
            if z == 0 or z >= large:
                break
        lost += z == 0
    return lost


if __name__ == '__main__':
    assert mean(QUINCE) == F(5, 4) and mean(SHRINK) == F(3, 4) and mean(EVEN) == mean(SINGLE) == 1
    q = ended(QUINCE, 60)
    assert q[0] == F(1, 4) and q[1] == F(11, 32) and [round(float(v), 3) for v in q[:5]] == [.25, .344, .395, .427, .448]
    print([round(float(q[i - 1]), 4) for i in (1, 2, 3, 4, 5, 10, 20)])
    assert q[9] < F(1, 2) and round(float(q[9]), 3) == .489 and round(q[19], 3) == .499
    assert value(QUINCE, F(1, 2)) == F(1, 2) and value(QUINCE, 1) == 1
    assert all(4 * (value(QUINCE, x) - x) == (2 * x - 1) * (x - 1) for x in (F(1, 7), F(3, 5), F(2)))
    # the second page in two ways: all cases, and the hanger in the hanger
    law = second(QUINCE)
    assert law[0] == F(11, 32) and mean(law) == F(25, 16) and all(value(law, s) == value(QUINCE, value(QUINCE, s)) for s in (F(0), F(1, 3), F(1, 2), F(2)))
    assert F(1, 4) ** 10 == F(1, 1048576) and F(1, 2) ** 3 == F(1, 8) and F(1, 2) ** 10 == F(1, 1024)
    lost = families()
    print(lost)
    assert abs(lost - 5000) < 100
    assert all(4 * (value(SHRINK, x) - x) == (x - 1) * (x - 2) and 2 * (value(EVEN, x) - x) == (x - 1) ** 2 for x in (F(1, 7), F(3, 5), F(2)))
    e = ended(EVEN, 100)
    print(e[9], e[99], 1 / (1 - e[99]))
    print([round(float(v), 3) for v in ended(SHRINK, 20)])
    # question 1 and 2, and the note
    two = [F(1, 16), F(6, 16), F(9, 16)]
    assert value(two, F(1, 9)) == F(1, 9) and mean(two) == F(3, 2)
    assert F(1, 4) + F(1, 4) * F(1, 2) + F(1, 2) * F(1, 4) == F(1, 2)
    x, first = 0., []
    for _ in range(3000):
        x = ((3 + x) / 4) ** 5
        first.append(x)
    print([round(v, 3) for v in first[:10]], round(x, 4))
