"""The numbers of P1 9.2: two days of umbrellas, two dice, three dice, and letters from two sides."""
import random
import runpy
from collections import Counter
from fractions import Fraction as F
from math import exp, factorial, sqrt
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'sums.py'))
UMBRELLAS, mean, value, slope = ONE['UMBRELLAS'], ONE['mean'], ONE['value'], ONE['slope']
DIE = [F(0)] + [F(1, 6)] * 6
ODD = ((1, 2, 2, 3, 3, 4), (1, 3, 4, 5, 6, 8))  # the faces that nobody has seen before tale 9.5


def times(p, q):
    """The product of two polynomials: each pair of tickets goes to the peg of its sum."""
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def register(pulls=3600, seed=6):
    """The register of the archivist. The dice in the door are the odd ones, but nobody knows it yet."""
    r = random.Random(seed)
    c = Counter(r.choice(ODD[0]) + r.choice(ODD[1]) for _ in range(pulls))
    return [c[k] for k in range(13)]


def poisson(a, k):
    return exp(-a) * a ** k / factorial(k)


TWO_DAYS = times(UMBRELLAS, UMBRELLAS)
TWO_DICE = times(DIE, DIE)
THREE_DICE = times(TWO_DICE, DIE)
STAY = [F(2, 10), F(0), F(4, 10), F(0), F(1, 10), F(0), F(3, 10)]  # nobody fetches an umbrella, so both days count the same ones
REGISTER = register()

if __name__ == '__main__':
    assert TWO_DAYS == [F(n, 100) for n in (4, 16, 20, 20, 25, 6, 9)] and sum(TWO_DAYS) == 1
    assert UMBRELLAS[1] * UMBRELLAS[3] == F(12, 100) and mean(TWO_DAYS) == 3
    assert [UMBRELLAS[i] * UMBRELLAS[3 - i] for i in range(4)] == [F(6, 100), F(4, 100), F(4, 100), F(6, 100)]
    assert [36 * c for c in TWO_DICE] == [0, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    # a second way: count all pairs and all triples
    assert all(36 * TWO_DICE[t] == sum(a + b == t for a in range(1, 7) for b in range(1, 7)) for t in range(13))
    assert all(216 * THREE_DICE[t] == sum(a + b + c == t for a in range(1, 7) for b in range(1, 7) for c in range(1, 7)) for t in range(19))
    assert 216 * THREE_DICE[10] == 27 == 4 + 5 + 6 + 5 + 4 + 3 and 216 * THREE_DICE[9] == 25 == 5 + 6 + 5 + 4 + 3 + 2
    assert 111111 ** 2 == 12345654321
    assert 2 * value(DIE, 1) == 2
    print(REGISTER[2:], sum(REGISTER))
    assert sum(REGISTER) == 3600
    assert all(abs(n - 3600 * c) < 3 * sqrt(3600 * c * (1 - c)) for n, c in zip(REGISTER[2:], TWO_DICE[2:], strict=True))
    assert 22 < sqrt(3600 * 5 / 36) < 22.5
    for s in (.3, .8):
        assert abs(sum(poisson(2, k) * s ** k for k in range(60)) - exp(2 * (s - 1))) < 1e-12
    assert all(abs(sum(poisson(2, i) * poisson(3, k - i) for i in range(k + 1)) - poisson(5, k)) < 1e-12 for k in range(20))
    assert round(exp(-5), 4) == .0067 and round(exp(-2), 3) == .135 and round(exp(-3), 3) == .050
    assert mean(STAY) == 3 and STAY[3] == 0 and TWO_DAYS[3] == F(1, 5) and TWO_DAYS[6] == F(9, 100)
    # question 1 and 2
    assert times([F(1, 2), F(1, 2)], [F(1, 4), F(2, 4), F(1, 4)]) == [F(1, 8), F(3, 8), F(3, 8), F(1, 8)]
    ten = [F(1)]
    for _ in range(10):
        ten = times(ten, [F(3, 4), F(1, 4)])
    assert ten[0] == F(3, 4) ** 10 and mean(ten) == F(5, 2)
    die2 = times([F(0)] + [F(1, 4)] * 4, DIE)
    assert [24 * c for c in die2] == [0, 0, 1, 2, 3, 4, 4, 4, 3, 2, 1]
    assert REGISTER[2:] == [105, 211, 308, 420, 494, 568, 513, 389, 303, 189, 100]
    assert all(abs(n - 3600 * c) < 2 * sqrt(3600 * c * (1 - c)) for n, c in zip(REGISTER[2:], TWO_DICE[2:], strict=True))
    assert UMBRELLAS[0] ** 7 == F(128, 10 ** 7)
    assert slope(TWO_DAYS, 1) == 2 * slope(UMBRELLAS, 1) == 3
