"""The numbers of P1 13.6: three nights with milk in the garden, 10 000 rounds from the start 2100."""
from fractions import Fraction as Q
from itertools import pairwise, product
from math import sqrt

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100
GARDEN, STAY, COME = Q(2, 5), Q(1, 2), Q(1, 3)
EXACT = Q(11, 15)
ROUNDS = 10_000


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(x / BIG)
    return out


def nights(u, first=2 / 5):
    """The nights of one round on which the tiger is in the garden: three fair numbers, a small one means garden."""
    here, count = u[0] < first, 0
    count += here
    for v in u[1:]:
        here = v < (1 / 2 if here else 1 / 3)
        count += here
    return count


NUMBERS = fair(GONG, 3 * ROUNDS)
TRIPLES = [NUMBERS[3 * k:3 * k + 3] for k in range(ROUNDS)]
COUNT = [nights(u) for u in TRIPLES]
DRUNK = [int(c > 0) for c in COUNT]


def mean(row):
    return sum(row) / len(row)


def spread(row):
    m = mean(row)
    return sqrt(sum((a - m) ** 2 for a in row) / (len(row) - 1))


def report(row):
    return mean(row), spread(row) / sqrt(len(row))


def paths():
    """All eight cases of garden and not garden, with their exact chances."""
    out = {}
    for path in product((1, 0), repeat=3):
        c = GARDEN if path[0] else 1 - GARDEN
        for a, b in pairwise(path):
            q = STAY if a else COME
            c *= q if b else 1 - q
        out[path] = c
    return out


SLOPE = Q(36, 100)
PACKETS = [report(DRUNK[100 * k:100 * k + 100]) for k in range(100)]
TWINS = [(int(nights(u) > 0) + int(nights([1 - a for a in u]) > 0)) / 2 for u in TRIPLES[:ROUNDS // 2]]
CORRECTED = [d - float(SLOPE) * (c - 1.2) for d, c in zip(DRUNK, COUNT, strict=True)]
WRONG = [int(nights(u, 1 / 2) > 0) for u in TRIPLES]

if __name__ == '__main__':
    # the exact answer in two ways
    p = paths()
    assert sum(p.values()) == 1 and sum(c for path, c in p.items() if any(path)) == EXACT == 1 - Q(3, 5) * Q(2, 3) ** 2
    assert sum(c * sum(path) for path, c in p.items()) == Q(6, 5) == 3 * GARDEN
    print('garden nights', [sum(c for path, c in p.items() if sum(path) == k) for k in range(4)])
    # the first six rounds
    assert COUNT[:6] == [2, 1, 0, 0, 2, 3] and sum(DRUNK[:6]) == 4
    assert [round(a, 4) for a in TRIPLES[2]] == [.7937, .6159, .5225] and nights([1 - a for a in TRIPLES[2]]) == 3
    # the row of estimates
    for n, hits, half in ((100, 73, .087), (1000, 744, .027), (10_000, 7307, .0087)):
        q = hits / n
        assert sum(DRUNK[:n]) == hits and round(1.96 * sqrt(q * (1 - q) / n), 4 if n > 1000 else 3) == half
    assert round(.73 * .27, 3) == .197 and round(sqrt(.197), 3) == .444 and round((1.96 * .444 / .01) ** 2) == 7573
    # one hundred packets
    caught = sum(abs(a - float(EXACT)) <= 1.96 * e for a, e in PACKETS)
    assert caught == 98
    print('missed', [(k, round(a, 2), round(1.96 * e, 3)) for k, (a, e) in enumerate(PACKETS) if abs(a - float(EXACT)) > 1.96 * e])
    # the wrong rule for the first night
    m, e = report(WRONG)
    assert (round(m, 4), round(1.96 * e, 4)) == (.7745, .0082) and 1 - Q(1, 2) * Q(2, 3) ** 2 == Q(7, 9)
    # the twins
    both, var = Q(1, 5) * Q(1, 3) ** 2, EXACT * (1 - EXACT)
    assert both == Q(1, 45) and (1 - EXACT) ** 2 == Q(16, 225) and round(1000 * both) == 22 and round(1000 * (1 - EXACT) ** 2) == 71
    assert (both - (1 - EXACT) ** 2) / var == Q(-1, 4)
    misses = sum(a == 0 for a in TWINS)
    print('pairs that both miss', misses, 'expected', float(5000 * both))
    m, e = report(TWINS)
    assert (round(m, 4), round(1.96 * e, 4)) == (.7315, .0075)
    # the garden nights
    assert sum(COUNT) == 11_926 and round(.7307 + .36 * (1.2 - 1.1926), 4) == .7334
    m, e = report(CORRECTED)
    assert (round(m, 4), round(1.96 * e, 4)) == (.7334, .0056)
    cv = sum(c * sum(path) ** 2 for path, c in p.items()) - Q(36, 25)
    cov = sum(c * sum(path) for path, c in p.items() if any(path)) - Q(6, 5) * EXACT
    assert cv == Q(67, 75) and cov == Q(8, 25) and round(cov / cv, 2) == SLOPE
    mc, md = mean(COUNT), mean(DRUNK)  # the best line through the points of the rounds themselves
    slope = sum((c - mc) * (d - md) for c, d in zip(COUNT, DRUNK, strict=True)) / sum((c - mc) ** 2 for c in COUNT)
    assert round(slope, 2) == .36
    assert round(.36 * 1.2, 3) == .432 and round(1 - .36 * 1.8, 3) == .352 and COUNT[2] == 0 and COUNT[5] == 3
    left = (var - 2 * SLOPE * cov + SLOPE**2 * cv) / var
    assert round(left, 2) == Q(41, 100) and round(1 / left, 1) == Q(24, 10)
    print('left', float(left), 'like', float(10_000 / left))
    # the rare event
    assert round(.95 ** (1 / 1000), 5) and round((1 - .003) ** 1000, 2) == .05
