"""The numbers of F1 6.5: questions for a guild, sums and products of classes, and whole numbers from pairs."""
from fractions import Fraction

GUILDS = [(0, 4, 8, 12), (1, 5, 9), (2, 6, 10), (3, 7, 11)]
QUESTIONS = {'number': lambda n: n, 'odd': lambda n: n % 2 == 1, 'by3': lambda n: n % 3, 'by4': lambda n: n % 4}
ADD = [[(a + b) % 4 for b in range(4)] for a in range(4)]
MUL = [[a * b % 4 for b in range(4)] for a in range(4)]


def fit(question):
    return all(len({question(n) for n in g}) == 1 for g in GUILDS)


def alike(p, q):
    return p[0] + q[1] == p[1] + q[0]


def short(p):
    m = min(p)
    return p[0] - m, p[1] - m


if __name__ == '__main__':
    assert [fit(QUESTIONS[k]) for k in ('number', 'odd', 'by3', 'by4')] == [False, True, False, True]
    assert [[QUESTIONS[k](n) for n in GUILDS[3]] for k in ('number', 'odd', 'by3', 'by4')] == [[3, 7, 11], [True] * 3, [0, 1, 2], [3] * 3]
    assert [(a + b, (a + b) % 4, a * b, a * b % 4) for a, b in ((1, 2), (5, 6), (9, 10))] == [(3, 3, 2, 2), (11, 3, 30, 2), (19, 3, 90, 2)]
    for n in range(1, 9):
        for a in range(-9, 10):
            for b in range(-9, 10):
                for k in range(-2, 3):
                    assert ((a + n * k) + (b + n) - (a + b)) % n == 0 == ((a + n * k) * (b + n) - a * b) % n
    assert (10 + 4) % 12 == (22 + 4) % 12 == (34 + 16) % 12 == 2 and (5 + 9) % 12 == 2 and 5 * 9 == 45 and 45 % 12 == 9
    grid = [(a, b) for a in range(8) for b in range(8)]
    for p in grid:
        assert alike(p, p) and alike(p, short(p)) and 0 in short(p)
        for q in grid:
            assert alike(p, q) == alike(q, p) == (p[0] - p[1] == q[0] - q[1])
            assert alike((p[0] + 7, p[1] + 1), (p[0] + 6, p[1]))
    assert alike((7, 5), (2, 0)) and alike((2, 7), (0, 5)) and short((2, 7)) == (0, 5) and 7 + 0 == 5 + 2 and 2 + 5 == 7 + 0
    assert (7 + 2, 5 + 7) == (9, 12) and short((9, 12)) == (0, 3) == short((2 + 0, 0 + 5))
    assert {a % 4 for a in (0, 6, 12)} == {0, 2} and all((a + 6) % 3 == a % 3 for a in range(20)) and all(2 * (a + 6) % 6 == 2 * a % 6 for a in range(20))
    assert Fraction(1 + 1, 3 + 2) == Fraction(2, 5) and Fraction(1 + 2, 3 + 4) == Fraction(3, 7)
    five = sorted({Fraction(a, b) for b in range(1, 6) for a in range(b + 1)})
    for x, y, z in zip(five, five[1:], five[2:], strict=False):
        assert y == Fraction(x.numerator + z.numerator, x.denominator + z.denominator)
    print('ok')
