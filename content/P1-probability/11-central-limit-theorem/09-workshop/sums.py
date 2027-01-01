"""Check of the numbers of the workshop "The Morning after the Fair"."""
from fractions import Fraction
from math import ceil, comb, erfc, exp, lgamma, log, pi, sqrt
from random import Random

TABLE, DICE, STRIPS = 14, 10, 30               # the fixed start of the machine, the dice for a strip, the strips
COINS, NETS, HALF = 25, 20, 1.96 / 2 * 5       # coins in the cup, nets, half of a net in coins
SEATS, TICKETS = 300, 320
ENOUGH = {Fraction(1, 2): 12, Fraction(1, 4): 16, Fraction(1, 10): 79, Fraction(1, 25): 246}


def hill(x):
    """The normal curve."""
    return exp(-x * x / 2) / sqrt(2 * pi)


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def boxes(n, p):
    """The chances of the boxes 0 to n, if a grain goes to the right with the chance p."""
    p = float(p)
    return [exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(p) + (n - k) * log(1 - p)) for k in range(n + 1)]


def error(n, p):
    """The largest error of the hill with the half step."""
    p, total, worst = float(p), 0.0, 0.0
    m, d = n * p, sqrt(n * p * (1 - p))
    for k, x in enumerate(boxes(n, p)):
        total += x
        worst = max(worst, abs(total - below((k + .5 - m) / d)))
    return worst


def dice(n):
    """The number of ways to each sum of n dice."""
    ways = [1]
    for _ in range(n):
        more = [0] * (len(ways) + 6)
        for s, w in enumerate(ways):
            for face in range(1, 7):
                more[s + face] += w
        ways = more
    return ways


def morning(count):
    """Thirty sums of some dice, in order. The machine starts at a fixed place."""
    throw = Random(TABLE)
    return sorted(sum(throw.randint(1, 6) for _ in range(count)) for _ in range(STRIPS))


def cups():
    """The heads in twenty cups of coins, with the same fixed start."""
    throw = Random(TABLE)
    return [sum(throw.random() < .5 for _ in range(COINS)) for _ in range(NETS)]


def guests(together):
    """Who comes to the ferry: True for a ticket that is used. Groups of one or of two decide together."""
    throw = Random(TABLE)
    return [come for _ in range(TICKETS // together) for come in [throw.random() < .9] * together]


def days():
    """The book of the seller, and the same days after shuffling."""
    book = [c == 'G' for c in 'GGGGGBBBGGGGBBBBGGGB']
    mixed = book[:]
    Random(3).shuffle(mixed)
    return book, mixed


if __name__ == '__main__':
    # the buns
    assert 26480 - 1604 == 24876 and round(24876 / 10000, 2) == 2.49 and 2.11 < 2.4876 < 2.69
    # the bent pins: the exact chances once more with fractions
    tenth = Fraction(1, 10)
    assert round(.9 ** 12, 2) == .28 and abs(boxes(12, tenth)[0] - .9 ** 12) < 1e-12
    assert all(abs(x - comb(79, k) * tenth ** k * (1 - tenth) ** (79 - k)) < 1e-11 for k, x in enumerate(boxes(79, tenth)))
    assert [round(error(n, tenth), 3) for n in (12, 48)] == [.045, .026] and round(48 * (.026 / .02) ** 2) == 81
    for p, n in ENOUGH.items():
        assert error(n, p) <= .02 and all(error(k, p) > .02 for k in range(12, n)), p
        assert all(error(k, p) <= .02 for k in range(n, 900)), p
    assert 12 + 67 == ENOUGH[tenth]
    # why the test asks for at least twelve rows: very small boards can pass by accident
    assert round(error(1, tenth), 3) == .009 and all(error(n, tenth) > .02 for n in range(2, 79))
    assert error(1, Fraction(1, 2)) > .02 and all(error(n, Fraction(1, 2)) <= .02 for n in range(2, 300))
    # the strips
    ways, all_ways = dice(DICE), 6 ** DICE
    assert all_ways == 60_466_176 and ways[60] == 1 and round(all_ways / 30 / 365.25, -2) == 5500
    short, middle, long = (sum(w) / all_ways * STRIPS for w in (ways[:30], ways[30:41], ways[41:]))
    assert (round(short, 1), round(middle, 1), round(long, 1)) == (4.7, 20.6, 4.7) and round(sqrt(350 / 12), 2) == 5.4
    least = sum((sum(ways[k:]) / all_ways) ** STRIPS for k in range(1, 61))
    most = sum(1 - (sum(ways[:k]) / all_ways) ** STRIPS for k in range(1, 61))
    assert round(least, 1) == 24.1 and round(most, 1) == 45.9
    cut = morning(DICE)
    assert (sum(x <= 29 for x in cut), sum(30 <= x <= 40 for x in cut), sum(x >= 41 for x in cut), cut[0], cut[-1]) == (5, 23, 2, 23, 45)
    assert cut[9] == 32 and round(below(-.43), 3) == .334 and round(35 - .43 * 5.4, 1) == 32.7
    # the nets
    heads = cups()
    assert abs(HALF - 4.9) < 1e-12 and [k for k in range(26) if abs(k - 12.5) < HALF] == list(range(8, 18))
    assert [i for i, h in enumerate(heads, 1) if abs(h - 12.5) > HALF] == [4] and heads[3] == 18
    good = sum(comb(COINS, k) for k in range(8, 18)) / 2 ** COINS
    assert round(good, 3) == .957 and round(1 / (1 - good)) == 23 and round(good ** NETS, 2) == .41
    # the puzzles
    assert round(100 / 6, 1) == 16.7 and round(500 / 36, 1) == 13.9 and round(sqrt(500 / 36), 2) == 3.73
    hundred = dice(100)
    assert round(sqrt(3500 / 12), 2) == 17.08 and round(39.5 / 17.08, 2) == 2.31 and round(1 - below(2.31), 4) == .0104
    assert round(float(Fraction(sum(hundred[390:]), 6 ** 100)), 4) == .0103
    assert ceil((1.96 * .3 / .03) ** 2) == 385 and round((1.96 * .3 / .03) ** 2, 1) == 384.2
    assert 1200 / 12 == 100 and round(2 * below(-6) * 1e9) == 2 and round(2 * below(2) - 1, 2) == .95
    assert round(sqrt(50), 2) == 7.07 and round(.399 / 7.07, 3) == .056 and round(comb(200, 100) / 2 ** 200, 4) == .0563 and round(1 / .0563) == 18
    nine = Fraction(9, 10)

    def many(n, k):
        return float(sum(comb(n, j) * nine ** j * (1 - nine) ** (n - j) for j in range(k, n + 1)))
    assert round(sqrt(28.8), 2) == 5.37 and round(12.5 / 5.37, 2) == 2.33 and round(1 - below(2.33), 3) == .010
    single, couples = many(TICKETS, SEATS + 1), many(TICKETS // 2, SEATS // 2 + 1)
    assert round(single, 3) == .007 and round(couples, 3) == .036 and round(couples / single) == 5 and round(2 * sqrt(14.4), 2) == 7.59
    assert guests(1).count(True) == guests(2).count(True) == 286
    assert round(100 * 1.1 ** 10) == 259 and round(100 / 1.1 ** 10) == 39
    book, mixed = days()
    assert len(book) == 20 and book.count(True) == mixed.count(True) == 12 and mixed != book
    print('ok')
