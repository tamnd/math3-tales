"""The numbers of the workshop of N1 4: books over an edge, the bill that is steered, the strip of paper, and nine puzzles."""
from fractions import Fraction as F
from itertools import accumulate, count
from math import e, exp, factorial, isclose, log, pi, sqrt


def shifts(n):
    """How far each book hangs out over the next, in lengths of a book, from the top down."""
    return [F(1, 2 * k) for k in range(1, n + 1)]


def steer(goal, n):
    """The rule: a charge while the total is not above the goal, else a refund. Rows (slip, total)."""
    total, up, down, out = F(0), 1, 2, []
    for _ in range(n):
        if total <= goal:
            slip, up = F(1, up), up + 2
        else:
            slip, down = F(-1, down), down + 2
        total += slip
        out.append((slip, total))
    return out


def books_for(lengths):
    total = 0
    for n in count(1):
        total += 1 / (2 * n)
        if total >= lengths:
            return n


if __name__ == '__main__':
    s = [24 * x for x in shifts(5)]
    assert s == [12, 6, 4, 3, F(12, 5)] and list(accumulate(s)) == [12, 18, 22, 25, F(137, 5)]
    assert [books_for(k) for k in (1, 2, 3)] == [4, 31, 227] and round(sum(1 / (2 * k) for k in range(1, 53)), 2) == 2.27
    # the centre of the n upper books lies exactly over the edge of the next one
    for n in range(1, 40):
        right = [sum(shifts(n)[j:]) for j in range(n)] # right end of book j, seen from the edge under book n
        assert sum(r - F(1, 2) for r in right) == 0
    # the steered bill
    run = steer(F(3, 2), 40)
    assert [i for i, (x, _) in enumerate(run, 1) if x < 0][:4] == [4, 10, 16, 22]
    assert [f'{float(run[i - 1][1]):.3f}' for i in (3, 4, 9, 10)] == ['1.533', '1.033', '1.522', '1.272']
    assert [f'{float(run[i - 1][1]):.3f}' for i in range(11, 21)] == ['1.331', '1.383', '1.431', '1.474', '1.514', '1.348', '1.385', '1.419', '1.451', '1.482']
    ups, downs = [[0, *accumulate(F(1, k) for k in range(j, 200, 2))] for j in (1, 2)]
    near = [(i + j, i, j) for i in range(60) for j in range(3, 9) if abs(ups[i] - downs[j] - F(3, 2)) < F(1, 50)]
    assert min(near) == (20, 17, 3)                                       # no path needs fewer than 20 slips
    assert f'{float(ups[10]):.3f}' == '2.133' and f'{float(downs[3]):.3f}' == '0.917' and all(float(ups[60] - d) > 1.5 for d in downs[:9])
    # the strip
    each = list(accumulate(F(1, 3 ** k) for k in range(1, 6)))
    assert each[:4] == [F(1, 3), F(4, 9), F(13, 27), F(40, 81)] and [1 - 2 * x for x in each[:4]] == [F(1, 3), F(1, 9), F(1, 27), F(1, 81)]
    assert all(isclose(sum((m + 1) ** -k for k in range(1, 80)), 1 / m) for m in (1, 2, 3, 4, 9))
    # the puzzles
    assert isclose(sum(1 / (n * (n + 1)) for n in range(1, 10 ** 5)), 1, abs_tol=2e-5) and isclose(sum(n / 3 ** n for n in range(1, 60)), 3 / 4)
    assert F(27, 99) == F(3, 11)
    assert sum(1 / k for k in range(1, 12368)) > 10 > sum(1 / k for k in range(1, 12367))
    assert isclose(sum(n / 2 ** n for n in range(1, 80)), 2)
    lei = lambda n: sum((-1) ** k / (2 * k + 1) for k in range(n))
    assert 1 / (2 * 500 + 1) <= 1 / 1000 < 1 / (2 * 499 + 1) and abs(lei(500) - pi / 4) < 1 / 1000
    two = lambda m: sum(1 / (2 * k - 1) + 1 / (2 * k) - 1 / k for k in range(1, m + 1))
    assert isclose(two(100000), log(2), abs_tol=1e-5) and round(1 + 1 / 2 - 1 + 1 / 3 + 1 / 4 - 1 / 2, 3) == .583
    tele = lambda n: sum(F(1, (2 * k - 1) * (2 * k + 1)) for k in range(1, n + 1))
    assert all(tele(n) == F(1, 2) - F(1, 2 * (2 * n + 1)) for n in range(1, 50))
    assert all(isclose(((-1) ** n / sqrt(n)) ** 2, 1 / n) for n in range(1, 50))
    assert isclose(sum((-1) ** n / factorial(n) for n in range(25)), 1 / e) and round(exp(-1), 3) == .368
    print('ok')
