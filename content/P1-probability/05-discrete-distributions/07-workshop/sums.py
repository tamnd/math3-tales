"""The numbers of the workshop of P1 5: rice on squares, waits with a die, hooks for letters, and the puzzles."""
import random
from fractions import Fraction
from math import comb, exp, factorial, hypot, log, sqrt
from pathlib import Path

SQUARES, GRAINS = 36, 54


def poisson(m, k):
    return exp(-m) * m ** k / factorial(k)


def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def rice(seed):
    """54 grains on a board of 6 by 6 squares, as places between 0 and 6."""
    rng = random.Random(seed)
    return [(6 * rng.random(), 6 * rng.random()) for _ in range(GRAINS)]


def polite(seed):
    """One grain or two in each square."""
    rng, grains = random.Random(seed), []
    for i, two in enumerate(rng.sample([0, 1] * 18, 36)):
        spots = rng.sample([(.28, .3), (.7, .3), (.3, .7), (.7, .7), (.5, .5)], 1 + two)
        grains += [(i % 6 + u + rng.uniform(-.13, .13), i // 6 + v + rng.uniform(-.13, .13)) for u, v in spots]
    return grains


def lumpy(seed):
    """Eighteen lumps of three grains, each lump inside one square."""
    rng, grains = random.Random(seed), []
    for _ in range(18):
        x, y = rng.randrange(6) + rng.uniform(.25, .75), rng.randrange(6) + rng.uniform(.25, .75)
        grains += [(x + rng.uniform(-.2, .2), y + rng.uniform(-.2, .2)) for _ in range(3)]
    return grains


def clear(grains):
    """Move the grains a little inside their squares, clear of the lines and of each other. The counts stay as they are."""
    grains = [(int(x), int(y), x % 1, y % 1) for x, y in grains]
    for _ in range(300):
        for i, (a, b, x, y) in enumerate(grains):
            for j, (c, d, u, v) in enumerate(grains[:i]):
                if (a, b) == (c, d) and (far := hypot(x - u, y - v)) < .31:
                    push = (.32 - far) / 2 / (far or 1)
                    dx, dy = ((x - u) * push, (y - v) * push) if far else (.1, 0)
                    x, y, u, v = (min(.8, max(.2, w)) for w in (x + dx, y + dy, u - dx, v - dy))
                    grains[j] = (c, d, u, v)
            grains[i] = (a, b, min(.8, max(.2, x)), min(.8, max(.2, y)))
    return [(a + x, b + y) for a, b, x, y in grains]


def counts(grains):
    count = [0] * SQUARES
    for x, y in grains:
        count[int(y) * 6 + int(x)] += 1
    return count


def tally(count, last=5):
    return [count.count(k) for k in range(last)] + [sum(c >= last for c in count)]


def spread(count):
    mean = sum(count) / len(count)
    return sum((c - mean) ** 2 for c in count) / len(count)


def waits(sixes, seed):
    rng, out, n = random.Random(seed), [], 0
    while len(out) < sixes:
        n += 1
        if rng.randrange(6) == 5:
            out.append(n)
            n = 0
    return out


def hooks(m, too_many=.01):
    """The smallest number of hooks so that letters are on the floor on at most one morning of 100."""
    h, done = 0, poisson(m, 0)
    while 1 - done > too_many:
        h += 1
        done += poisson(m, h)
    return h


# One evening: the rice, and the waits. The three boards of the game: A wet rice, B laid by hand, C by chance.
FALLEN, WAITS = rice(505), waits(36, 505)
EVENING = clear(FALLEN)
THROWN = {'A': lumpy(508), 'B': polite(508), 'C': rice(508)}
BOARDS = {name: clear(grains) for name, grains in THROWN.items()}


def short(grains):
    """The grains as signs for play.js: three digits for each place, in hundredths of a square."""
    return ''.join(f'{int(100 * x):03d}{int(100 * y):03d}' for x, y in grains)


def table(m, last):
    row = [SQUARES * poisson(m, k) for k in range(last)]
    return [round(v, 1) for v in [*row, SQUARES - sum(row)]]


def floor(m, h):
    """Mornings of 1000 with a letter on the floor."""
    return 1000 * (1 - sum(poisson(m, k) for k in range(h + 1)))


def none_or_one(n, p):
    """The chances of no success and of exactly one in n trials."""
    return binom(n, p, 0), binom(n, p, 1)


if __name__ == '__main__':
    assert Fraction(GRAINS, SQUARES) == Fraction(3, 2)
    assert table(1.5, 5) == [8.0, 12.0, 9.0, 4.5, 1.7, .7]
    assert tally(counts(EVENING)) == [9, 10, 9, 6, 2, 0]
    assert counts(EVENING) == counts(FALLEN) and all(counts(BOARDS[n]) == counts(THROWN[n]) for n in BOARDS)
    assert all(0 <= v < 6 for grains in BOARDS.values() for spot in grains for v in spot)
    assert [len(g) for g in BOARDS.values()] == [54] * 3
    assert [counts(g).count(0) for g in BOARDS.values()] == [22, 0, 7] and max(counts(BOARDS['B'])) == 2
    assert [spread(counts(g)) for g in BOARDS.values()] == [4.25, .25, 1.25] and round(54 * 35 / 36 ** 2, 2) == 1.46
    for grains in [EVENING, *BOARDS.values()]:
        assert min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(grains) for b in grains[:i]) > .28

    # the waits
    assert [round(36 * (5 / 6) ** n, 1) for n in (0, 3, 6, 9, 12)] == [36, 20.8, 12.1, 7.0, 4.0]
    assert [sum(w > n for w in WAITS) for n in (0, 3, 6, 9, 12)] == [36, 20, 15, 10, 4]
    assert round((5 / 6) ** 3, 2) == .58 and round(20 / 36, 2) == .56 and round(10 / 15, 2) == .67

    assert round(sqrt(.58 * .42 / 15), 2) == .13
    # the same row in pieces of ten
    row = [int(i == w) for w in WAITS for i in range(1, w + 1)]
    pieces = [sum(row[i:i + 10]) for i in range(0, len(row), 10)]
    assert len(row) == 240 and tally(pieces, 3) == [2, 12, 6, 4]
    assert [round(24 * binom(10, 1 / 6, k), 1) for k in range(3)] == [3.9, 7.8, 7.0]
    assert round(24 * (1 - sum(binom(10, 1 / 6, k) for k in range(3))), 1) == 5.4

    # the hooks
    assert [hooks(m) for m in (2.5, 5, 10)] == [7, 11, 18]
    assert round(floor(2.5, 6), 1) == 14.2 and round(floor(2.5, 7), 1) == 4.2
    assert round(exp(-2.5), 4) == .0821 and round(exp(-5), 5) == .00674

    # the puzzles
    assert comb(10, 8) + comb(10, 9) + 1 == 56 and round(56 / 1024, 3) == .055
    assert round((5 / 6) ** 4, 3) == .482
    assert Fraction(2 * comb(4, 2), comb(8, 2)) == Fraction(3, 7)
    fifty, one_less = none_or_one(50, Fraction(1, 50)), none_or_one(49, Fraction(1, 50))
    assert [round(float(v), 3) for v in fifty] == [.364, .372] and one_less[0] == one_less[1]
    second = [(n - 1) * Fraction(1, 36) * Fraction(5, 6) ** (n - 2) for n in (6, 7)]
    assert second[0] == second[1] and round(float(second[0]), 3) == .067
    assert .98 ** 227 > .01 > .98 ** 228 and round(-50 * log(.01)) == 230
    assert round(exp(-4), 3) == .018
    assert round(sum(50 / k for k in range(1, 51))) == 225

    # play.js begins with the boards of Figure 2
    play = Path(__file__).with_name('play.js').read_text()
    assert all(short(g) in play for g in BOARDS.values())
    print('ok')
