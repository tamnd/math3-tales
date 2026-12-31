"""The numbers of P1 13.3: one place of five from one fair number, by a staircase and by sticks. Start 2100, 1000 tigers."""
from fractions import Fraction as Q
from math import sqrt

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(Q(x, BIG))
    return out


STEP = [Q(1, 2)] + [Q(1, 8)] * 4  # from the garden: garden, tea house, kite loft, orchard, ferry
CAT = [Q(28, 100)] * 3 + [Q(8, 100)] * 2  # basket, stove, armchair, piano, suitcase


def stairs(weights, u):
    """The first step whose top lies above u, and the number of questions (the last step needs none)."""
    total = Q(0)
    for i, w in enumerate(weights):
        total += w
        if u < total or i == len(weights) - 1:
            return i, min(i + 1, len(weights) - 1)
    return None


def sticks(weights):
    """Cut long bars until each stick has one length. It returns (own part, other place) of each stick and the heights after each cut."""
    k = len(weights)
    high = [k * w for w in weights]
    out, story, open_ = [(Q(1), i) for i in range(k)], [list(high)], set(range(k))
    while True:
        short = [i for i in sorted(open_) if high[i] < 1]
        if not short:
            break
        s = short[-1]
        long = next(i for i in sorted(open_) if high[i] > 1)
        out[s] = (high[s], long)
        high[long] -= 1 - high[s]
        open_.remove(s)
        assert sum(high[i] for i in open_) == len(open_)
        story.append((s, long, 1 - high[s], [high[i] if i in open_ else None for i in range(k)]))
    assert all(high[i] == 1 for i in open_)
    return out, story


def one_throw(table, u):
    k = len(table)
    i = int(k * u)
    rest = k * u - i
    own, other = table[i]
    return i, rest, i if rest < own else other


def law(table):
    k = len(table)
    return [sum((own if i == j else 0) + (1 - own if other == j and i != j else 0) for i, (own, other) in enumerate(table)) / k for j in range(k)]


TIGER, _ = sticks(STEP)
EUCLID, CUTS = sticks(CAT)
COUNTS = [0] * 5
for _u in fair(GONG, 1000):
    COUNTS[one_throw(TIGER, _u)[2]] += 1

if __name__ == '__main__':
    assert [5 * w for w in STEP] == [Q(5, 2)] + [Q(5, 8)] * 4
    assert law(TIGER) == STEP and law(EUCLID) == CAT
    assert TIGER == [(1, 0)] + [(Q(5, 8), 0)] * 4
    print([(float(5 * u), one_throw(TIGER, u)[0], round(float(one_throw(TIGER, u)[1]), 3), one_throw(TIGER, u)[2], stairs(STEP, u)) for u in fair(GONG, 5)])
    mean = sum(w * min(i + 1, 4) for i, w in enumerate(STEP))
    print('questions', mean, float(mean))
    # exact law by a grid of 8000 places on the line from 0 to 1, for both ways
    grid = [Q(2 * k + 1, 16000) for k in range(8000)]
    for way in (lambda u: one_throw(TIGER, u)[2], lambda u: stairs(STEP, u)[0]):
        assert [Q(sum(way(u) == j for u in grid), 8000) for j in range(5)] == STEP
    print('cat', [(float(a), b) for a, b in EUCLID])
    for line in CUTS[1:]:
        print(line[0], line[1], float(line[2]), [None if h is None else float(h) for h in line[3]])
    print('counts', COUNTS, sqrt(1000 / 4), sqrt(1000 * 7 / 64))
    print('dial mod 5', [sum(x % 5 == r for x in range(8)) for r in range(5)])
