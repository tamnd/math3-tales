"""The numbers of P1 5.3: a small urn with eight lots, the seven bearers, and three towns."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, sqrt


def hyper(total, marked, drawn, k):
    return Fraction(comb(marked, k) * comb(total - marked, drawn - k), comb(total, drawn)) if k <= drawn else Fraction(0)


def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def share(total, drawn, p=.5):
    """The standard deviation of the share in a sample, lots staying outside."""
    return sqrt(p * (1 - p) / drawn * (total - drawn) / (total - 1))


SMALL = [hyper(8, 3, 2, k) for k in range(3)]
BACK = [binom(2, Fraction(3, 8), k) for k in range(3)]
SEVEN = [float(hyper(500, 10, 7, k)) for k in range(4)]
SEVEN_BACK = [float(binom(7, Fraction(1, 50), k)) for k in range(4)]
TOWNS = [500, 5000, 5000000]
SPREAD = [Fraction(15 * n * (8 - n), 64 * 7) for n in range(9)]   # variance, lots outside
SPREAD_BACK = [Fraction(15 * n, 64) for n in range(9)]

if __name__ == '__main__':
    import random
    lots = 'LLLsssss'
    pairs = list(combinations(range(8), 2))
    count = [sum((lots[a] == 'L') + (lots[b] == 'L') == k for a, b in pairs) for k in range(3)]
    assert len(pairs) == 28 and count == [10, 15, 3] and [Fraction(c, 28) for c in count] == SMALL
    rows = list(permutations(range(8), 2))
    table = {x + y: sum(lots[a] == x and lots[b] == y for a, b in rows) for x in 'Ls' for y in 'Ls'}
    assert len(rows) == 56 and table == {'LL': 6, 'Ls': 15, 'sL': 15, 'ss': 20}
    assert Fraction(21, 56) == Fraction(3, 8)
    # the last place too, for three lots drawn from the small urn
    triples = list(permutations(range(8), 3))
    assert all(Fraction(sum(lots[t[i]] == 'L' for t in triples), len(triples)) == Fraction(3, 8) for i in range(3))
    # mean and variance
    mean = sum(k * p for k, p in enumerate(SMALL))
    var = sum(k * k * p for k, p in enumerate(SMALL)) - mean ** 2
    assert mean == Fraction(21, 28) == Fraction(3, 4) == sum(k * p for k, p in enumerate(BACK))
    assert var == Fraction(45, 112) and var / Fraction(15, 32) == Fraction(6, 7) and round(float(var), 3) == .402
    assert BACK == [Fraction(25, 64), Fraction(30, 64), Fraction(9, 64)] and round(15 / 32, 3) == .469
    assert [round(float(p), 3) for p in SMALL] == [.357, .536, .107] and [round(float(p), 3) for p in BACK] == [.391, .469, .141]
    for n in range(1, 9):
        law = [hyper(8, 3, n, k) for k in range(4)]
        m = sum(k * p for k, p in enumerate(law))
        assert sum(law) == 1 and m == Fraction(3 * n, 8) and sum(k * k * p for k, p in enumerate(law)) - m * m == SPREAD[n]
    # the extra term of one ordered pair of places, from the 56 rows, and by the trick with the whole urn
    pair = Fraction(table['LL'], 56) - Fraction(3, 8) ** 2
    assert pair == Fraction(-15, 448) == -Fraction(15, 64) / 7 and round(float(pair), 4) == -.0335 and Fraction(15, 32) + 2 * pair == var
    assert round(.469 - 2 * .0335, 3) == .402 and round(100 / 4 * 400 / 499, 1) == 20.0 and round(sqrt(100 / 4 * 400 / 499), 2) == 4.48
    # the seven bearers
    assert [round(p, 4) for p in SEVEN] == [.8674, .1254, .007, .0002] and [round(p, 4) for p in SEVEN_BACK] == [.8681, .1240, .0076, .0003]
    assert abs(sum(k * float(hyper(500, 10, 7, k)) for k in range(8)) - .14) < 1e-12 and round(493 / 499, 3) == .988
    assert [round(share(t, 100), 3) for t in TOWNS] == [.045, .05, .05] and [round(share(t, 400), 3) for t in TOWNS] == [.011, .024, .025]
    assert [round(share(t, 100), 4) for t in TOWNS] == [.0448, .0495, .05] and [round(share(t, 400), 4) for t in TOWNS] == [.0112, .024, .025]
    # a second way: 20000 small draws with a fixed start; the error of each share is about 0.0035
    rng = random.Random(503)
    seen = [sum(lots[i] == 'L' for i in rng.sample(range(8), 2)) for _ in range(20000)]
    assert all(abs(seen.count(k) / 20000 - float(SMALL[k])) < .014 for k in range(3))
    # the answers and the history notes
    assert Fraction(comb(6, 2) * comb(4, 2), comb(10, 4)) == Fraction(3, 7) and hyper(10, 6, 4, 2) == Fraction(90, 210)
    assert comb(8, 4) == 70 and hyper(8, 4, 4, 3) == Fraction(16, 70)
    print('ok')
