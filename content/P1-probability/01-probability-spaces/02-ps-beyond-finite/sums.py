"""The numbers of P1 1.2: the throw of the first head, an endless row of throws, and crumbs on a square tray."""
from fractions import Fraction
from itertools import product
from math import pi
from random import Random

HALF = Fraction(1, 2)
SEED, CRUMBS, RADIUS = 7, 400, 0.3
ROWS = ['TTHTHH', 'HTHTHT', 'THHHTT', 'TTTTTT', 'HHTHTH', 'THTTHH']  # six evenings on the porter's list


def first(row):
    """The number of the throw that brings the first head, or 0."""
    return row.find('H') + 1


def crumbs():
    r = Random(SEED)
    return [(r.random(), r.random()) for _ in range(CRUMBS)]


def on_plate(p):
    return (p[0] - .5) ** 2 + (p[1] - .5) ** 2 <= RADIUS ** 2


HITS = sum(map(on_plate, crumbs()))
MISSING = ''.join('T' if ROWS[i][i] == 'H' else 'H' for i in range(6))

if __name__ == '__main__':
    # exact weights, and a second way: all rows of n throws
    for n in range(1, 11):
        rows = list(product('HT', repeat=n))
        assert Fraction(sum(first(''.join(r)) == n for r in rows), len(rows)) == HALF ** n
        assert sum(HALF ** k for k in range(1, n + 1)) == 1 - HALF ** n
    rows = [''.join(r) for r in product('HT', repeat=3)]
    assert [sum(first(r) == k for r in rows) for k in (1, 2, 3, 0)] == [4, 2, 1, 1]
    assert HALF ** 10 == Fraction(1, 1024)
    # even throws: 1/4, 5/16, 21/64, ... -> 1/3
    part = [sum(HALF ** (2 * k) for k in range(1, n + 1)) for n in range(1, 30)]
    assert part[:3] == [Fraction(1, 4), Fraction(5, 16), Fraction(21, 64)] and abs(part[-1] - Fraction(1, 3)) < 1e-15
    odd = [sum(HALF ** (2 * k - 1) for k in range(1, n + 1)) for n in range(1, 30)]
    assert all(o == 2 * e for o, e in zip(odd, part, strict=True))
    r = Random(3)
    even = 0
    for _ in range(20000):
        n = 1
        while r.random() < .5:
            n += 1
        even += n % 2 == 0
    assert abs(even / 20000 - 1 / 3) < .02
    # the evening that is on no line
    assert MISSING == 'HHTHHT' and all(MISSING[i] != ROWS[i][i] for i in range(6)) and MISSING not in ROWS
    # the tray
    assert round(pi * RADIUS ** 2, 3) == 0.283 and round(400 * pi * RADIUS ** 2) == 113
    print('hits', HITS, HITS / CRUMBS, round(2 * (0.283 * 0.717 / 400) ** .5, 3))
    # think about it: a multiple of three; the left half of the tray without its edge
    assert abs(sum(1 / 8 ** k for k in range(1, 30)) - 1 / 7) < 1e-12
    # history: Buffon's games; 154 throws
    print('ok')
