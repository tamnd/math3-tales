"""The numbers of the workshop of N1 Chapter 3: the first bell for a fork, ten cards, a strip in three parts, the puzzles."""
from fractions import Fraction as F
from itertools import permutations
from math import e, pi, sqrt

FORKS = (F(1, 2), F(1, 10), F(1, 100))
CARDS = (4, 9, 1, 7, 10, 2, 6, 3, 8, 5)
PIECES = dict(one=lambda k: 1 / k ** 2, eight=lambda k: (-1) ** (k + 1) / k, nine=lambda k: 1 / k)


def marks(lock, last):
    """The marks 0 to last, as decimal numbers."""
    row = [0.0]
    for k in range(1, last + 1):
        row.append(row[-1] + PIECES[lock](k))
    return row


def fits(lock, n, fork):
    """Are any two marks from bell n on closer together than the fork?"""
    if lock == 'one':
        return pi ** 2 / 6 - marks(lock, n)[n] <= fork
    return F(1, n + 1) < fork if lock == 'eight' else False


def runs(cards):
    """For each card: how long a rising run and how long a falling run can end with it."""
    up, down = [], []
    for i, c in enumerate(cards):
        up.append(1 + max((up[j] for j in range(i) if cards[j] < c), default=0))
        down.append(1 + max((down[j] for j in range(i) if cards[j] > c), default=0))
    return list(zip(up, down, strict=True))


def fold(mark):
    """The strip of 30 cm: the right end to the mark, then the left end to the new crease."""
    crease = (mark + 30) / F(2)
    return crease, crease / 2


if __name__ == '__main__':
    for lock in ('one', 'eight'):
        assert [next(n for n in range(1, 200) if fits(lock, n, f)) for f in FORKS] == [2, 10, 100], lock
    row = marks('eight', 4000)
    assert all(abs(max(row[n:]) - min(row[n:]) - 1 / (n + 1)) < 1e-12 for n in range(1, 130))
    row = marks('one', 4000)
    assert all(1 / (n + 1) < pi ** 2 / 6 - row[n] < 1 / n for n in range(1, 4000))
    assert f'{row[5]:.3f}' == '1.464' and f'{pi ** 2 / 6 - row[5]:.2f}' == '0.18' and next(m for m in range(5, 99) if row[m] - row[5] >= .1) == 12
    row = marks('nine', 4000)
    assert all(row[2 * n] - row[n] >= .5 for n in range(1, 2000))
    # the cards
    pairs = runs(CARDS)
    assert len(set(pairs)) == 10 and pairs[8] == (4, 2) and max(max(p) for p in pairs) == 4
    assert max(max(p) for p in runs((3, 2, 1, 6, 5, 4, 9, 8, 7))) == 3
    assert max(max(p) for p in runs([4 * (i // 4) + 4 - i % 4 for i in range(16)])) == 4
    assert all(max(max(p) for p in runs(row)) >= 3 for row in permutations(range(5)))
    # the strip
    m, seen = F(14), []
    for _ in range(3):
        crease, new = fold(m)
        assert new - 10 == (m - 10) / 4
        seen.append((float(m), float(crease), float(new)))
        m = new
    assert seen == [(14, 22, 11), (11, 20.5, 10.25), (10.25, 20.125, 10.0625)]
    a, b, c = fold(5), fold(fold(5)[1]), fold(fold(fold(5)[1])[1])
    assert [float(v) for v in (*a, *b, *c)] == [17.5, 8.75, 19.375, 9.6875, 19.84375, 9.921875] and fold(10)[1] == 10
    assert all(F(1, k) - F(1, k + 1) < F(1, k * k) < F(1, k - 1) - F(1, k) for k in range(2, 200))
    assert sum(F(3, 4 ** k) for k in range(40)) < 4 and 4 - sum(F(3, 4 ** k) for k in range(40)) == F(1, 4 ** 39) / 1
    # the puzzles
    assert F(1, 2 ** 7) < F(1, 100) < F(1, 2 ** 6)
    a = [F(1)]
    for _ in range(30):
        a.append(1 + 1 / a[-1])
    assert a[1:6] == [2, F(3, 2), F(5, 3), F(8, 5), F(13, 8)] and abs(a[30] - (1 + sqrt(5)) / 2) < 1e-9
    assert all(a[i] * a[i + 1] >= 2 and abs(a[i + 2] - a[i + 1]) <= abs(a[i + 1] - a[i]) / 2 for i in range(28))
    assert abs((1 + 1e-7) ** (1e7 + 5) - e) < 1e-5
    assert all(sqrt(n + 1) - sqrt(n) < .5 and sqrt(4 * n) - sqrt(n) >= 1 for n in range(1, 500))
    print('ok')
