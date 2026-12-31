"""The numbers of the workshop of P1 Chapter 10: ten coins tipped again and again, a bottle top, patient cheats, and rice on a tray."""
import random
from fractions import Fraction as F
from math import comb, log, sqrt

COINS, TIPS, MORNINGS, START, EVENING = 10, 20, 100, 1713, 1724
TRUE_TOP = .38  # the computer's bottle top falls on its back with this chance


def evening(tips=TIPS, start=EVENING):
    """The number of heads in each tip of ten coins."""
    r = random.Random(start)
    return [sum(r.random() < .5 for _ in range(COINS)) for _ in range(tips)]


def top(times=200, start=EVENING):
    """How often the bottle top lay on its back."""
    r = random.Random(start)
    return sum(r.random() < TRUE_TOP for _ in range(times))


def heads(n):
    """The exact chances of 0 to n heads of a fair coin."""
    return [F(comb(n, k), 2 ** n) for k in range(n + 1)]


def farther(a=50, b=200):
    """The exact chances that the button is farther from the middle after b throws than after a, as far, and nearer."""
    out = [F(0)] * 3
    later = heads(b - a)
    for j, p in enumerate(heads(a)):
        for k, q in enumerate(later):
            old, new = abs(2 * j - a), abs(2 * (j + k) - b)
            out[0 if new > old else 1 if new == old else 2] += p * q
    return [float(x) for x in out]


def outside(k, n):
    """Is one half outside the strip? The share is more than two usual strays, 1/sqrt(n), away from it."""
    return (2 * k - n) ** 2 > 4 * n


def once(n):
    """The exact chance that a fair coin looks crooked, if one looks only after n throws."""
    return float(sum(p for k, p in enumerate(heads(n)) if outside(k, n)))


def patient(mornings=MORNINGS):
    """The chance that it has looked crooked on some morning up to each morning, ten throws a night."""
    p, out, r = [1.0], 0.0, []
    for n in range(1, COINS * mornings + 1):
        q = [0.0] * (n + 1)
        for k, v in enumerate(p):
            q[k] += v / 2
            q[k + 1] += v / 2
        if n % COINS == 0:
            for k in range(n + 1):
                if outside(k, n):
                    out += q[k]
                    q[k] = 0
            r.append(out)
        p = q
    return r


def cheats(count=10, start=START):
    """For each cheat: the first morning on which the fair coin looks crooked, or None; and does it on the last one?"""
    r = random.Random(start)
    out = []
    for _ in range(count):
        k, first = 0, None
        for m in range(1, MORNINGS + 1):
            k += sum(r.random() < .5 for _ in range(COINS))
            if first is None and outside(k, m * COINS):
                first = m
        out.append((first, outside(k, MORNINGS * COINS)))
    return out


def path(start, mornings=MORNINGS):
    """The number of heads after each morning."""
    r, k, out = random.Random(start), 0, []
    for _ in range(mornings):
        k += sum(r.random() < .5 for _ in range(COINS))
        out.append(k)
    return out


def rice(count, start=START, poured=False):
    """Places of grains on a tray from -1 to 1 in both directions, shaken evenly or poured over the middle."""
    r, out = random.Random(start), []
    while len(out) < count:
        x, y = (r.gauss(0, .5), r.gauss(0, .5)) if poured else (2 * r.random() - 1, 2 * r.random() - 1)
        if abs(x) < 1 and abs(y) < 1:
            out.append((x, y))
    return out


def inside(grains):
    return sum(x * x + y * y < 1 for x, y in grains)


def edge(n, doubt=.05):
    """How near a share is after n cases, by Hoeffding, but for the doubt."""
    return sqrt(log(2 / doubt) / (2 * n))


def notch(x):
    """The line of the puzzle: 1 at both ends and 0 in the middle, straight between."""
    return abs(2 * x - 1)


if __name__ == '__main__':
    # first experiment
    h = evening()
    after = [sum(h[:m]) for m in (1, 5, 10, 15, 20)]
    assert after == [7, 25, 55, 80, 105]
    ends = [2 * sum(evening(start=s)) - 200 for s in range(1716, 1726)]
    assert ends == [-30, 0, -10, -4, 34, -24, 0, 6, 10, 0]
    assert [round(x, 2) for x in farther()] == [.68, .10, .22]
    assert round(float(heads(50)[25]), 3) == .112 and round(float(heads(200)[100]), 3) == .056
    assert round(edge(200), 3) == .096 and top() == 78 and abs(top() / 200 - TRUE_TOP) < edge(200)
    # second experiment
    r = patient()
    assert [round(once(n), 4) for n in (10, 100, 1000)] == [.0215, .0352, .0463]
    assert [round(r[m - 1], 2) for m in (1, 10, 50, 100)] == [.02, .16, .28, .33]
    c = cheats()
    assert [a for a, _ in c] == [None, None, None, None, 4, None, None, 11, 75, 3] and not any(b for _, b in c)
    assert [next(d for d in range(0, 99, 2) if outside((n + d) // 2, n)) for n in (10, 20, 30, 40, 50, 100, 200)] == [8, 10, 12, 14, 16, 22, 30]
    # the button is outside when it stands more than 2 sqrt(n) squares from 0, and ten counts on paper
    assert all(outside(k, n) == (abs(2 * k - n) > 2 * sqrt(n)) for n in (10, 50, 200) for k in range(n + 1))
    assert 1.5 < 10 * r[9] < 1.7
    # third experiment
    g, p = rice(500), rice(500, poured=True)
    assert [inside(g[:n]) for n in (50, 100, 200, 500)] == [34, 77, 151, 386]
    assert [inside(p[:n]) for n in (50, 100, 200, 500)] == [46, 94, 187, 469]
    assert round(4 * edge(500), 2) == .24
    # puzzles
    assert round(edge(800), 3) == .048 and round(600 * edge(500), 1) == 36.4
    assert sum(F(comb(4, k), 16) * notch(F(k, 4)) for k in range(5)) == F(3, 8)
    assert sum(F(comb(2, k), 4) * notch(F(k, 2)) for k in range(3)) == F(1, 2)
    print('strokes', [h.count(k) for k in range(11)])
    print('ok')
