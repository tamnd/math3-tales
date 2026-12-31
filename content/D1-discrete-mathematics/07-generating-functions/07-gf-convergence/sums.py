"""The numbers of D1 7.7: what the scale shows when a number goes in the place of x."""
from math import comb, e, factorial, sqrt

SIZE = 400
ONES = [1] * SIZE
TWOS = [2 ** n for n in range(SIZE)]
PATHS = [1, 1]
while len(PATHS) < SIZE:
    PATHS.append(PATHS[-1] + PATHS[-2])
CATALAN = [comb(2 * n, n) // (n + 1) for n in range(SIZE)]
FACTORIALS = [factorial(n) for n in range(SIZE)]
R = (sqrt(5) - 1) / 2


def totals(cards, x, size=8):
    """The running totals of the weights a_n x^n."""
    out, total, power = [], 0, 1
    for c in cards[:size]:
        total += c * power
        power *= x
        out.append(total)
    return out


def exponential(x, size=8):
    out, total, card = [], 0, 1.0
    for n in range(size):
        total += card
        card *= x / (n + 1)
        out.append(total)
    return out


def label(x):
    """The label of the paver's line."""
    return 1 / (1 - x - x * x)


def root(x, sign=-1):
    """The two solutions of C = 1 + x C C."""
    return (1 + sign * sqrt(1 - 4 * x)) / (2 * x)


def inverse(a, size=8):
    b = [1 / a[0]]
    for n in range(1, size):
        b.append(-sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0])
    return b


if __name__ == '__main__':
    assert totals(ONES, .5, 6) == [1, 1.5, 1.75, 1.875, 1.9375, 1.96875]
    assert totals(ONES, 2, 6) == [1, 3, 7, 15, 31, 63]
    assert totals(ONES, -1, 6) == [1, 0, 1, 0, 1, 0]
    for x in (.5, -.7, 3):
        for n in range(6):
            assert abs(totals(ONES, x)[n] - (1 - x ** (n + 1)) / (1 - x)) < 1e-9
    assert [round(v, 6) for v in totals(PATHS, .1, 7)] == [1, 1.1, 1.12, 1.123, 1.1235, 1.12358, 1.123593]
    assert abs(totals(PATHS, .1, 60)[-1] - 100 / 89) < 1e-12 and round(100 / 89, 7) == 1.1235955
    assert abs(1 - R - R * R) < 1e-12 and round(R, 3) == .618
    assert [round(PATHS[n + 1] / PATHS[n], 3) for n in range(7)] == [1, 2, 1.5, 1.667, 1.6, 1.625, 1.615]
    assert abs(PATHS[60] / PATHS[59] - 1 / R) < 1e-9
    assert totals(PATHS, .61, 400)[-1] < 1e3 < totals(PATHS, .63, 399)[-1]
    assert abs(totals(PATHS, .6, 390)[-1] - 25) < 1e-3 and abs(label(.6) - 25) < 1e-9
    assert all(CATALAN[n + 1] * (n + 2) == CATALAN[n] * (4 * n + 2) for n in range(50))
    assert round(root(.1), 3) == 1.127 and round(root(.1, 1), 3) == 8.873
    assert abs(totals(CATALAN, .1, 60)[-1] - root(.1)) < 1e-9
    assert [round(v, 4) for v in totals(CATALAN, .1, 5)] == [1, 1.1, 1.12, 1.125, 1.1264]
    assert root(.25) == 2 and 1.9 < totals(CATALAN, .25, 400)[-1] < 2
    assert round(e, 5) == 2.71828 and round(1 / e, 5) == .36788
    shares = exponential(-1, 9)
    assert [round(s, 4) for s in shares] == [1, 0, .5, .3333, .375, .3667, .3681, .3679, .3679]
    assert all((s > 1 / e) == (n % 2 == 0) for n, s in enumerate(shares))
    assert abs(exponential(1, 25)[-1] - e) < 1e-12
    assert max([1, 2] * 9) == 2 and all(c * .5 ** n <= 2 * .5 ** n for n, c in enumerate([1, 2] * 9))
    assert totals([1, 0, -1, 0] * 3, 1, 8) == [1, 1, 0, 0, 1, 1, 0, 0]
    assert round(shares[7], 5) == .36786 < 1 / e
    assert abs(sum(n / 2 ** n for n in range(1, 80)) - 2) < 1e-12
    assert inverse(FACTORIALS, 5) == [1, -1, -1, -3, -13]
    assert factorial(20) / 10 ** 20 < 1 < factorial(25) / 10 ** 25
    assert abs(totals([3 ** n for n in range(60)], 1 / 6, 60)[-1] - 2) < 1e-12
    weights = [factorial(n) / 10 ** n for n in range(30)]
    assert all(weights[n + 1] < weights[n] for n in range(9)) and all(weights[n + 1] > weights[n] for n in range(10, 29))
    print('ok')
