"""The numbers of the workshop of T1 Chapter 2: five dials, dealt cards, a thread on twelve notches, the puzzles, and the squares."""
import runpy
from math import gcd, lcm, prod
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
TWO = runpy.run_path(str(HERE.with_name('02-ord-counting') / 'sums.py'))
order, units, way, phi, prime = ONE['order'], ONE['units'], ONE['way'], TWO['phi'], TWO['prime']

DIALS = {p: order(2, p) for p in (13, 17, 19, 23, 31)}
STONES = way(2, 13)
SQUARES = sorted({a * a % 13 for a in units(13)})


def deal(cards):
    """The upper half goes to the left tray, the lower half to the right one, then one card from each in turn."""
    h = len(cards) // 2
    return [c for two in zip(cards[:h], cards[h:], strict=True) for c in two]


def deals(n):
    """How many deals until the cards are in the first order again."""
    start = list(range(n))
    row, k = deal(start), 1
    while row != start:
        row, k = deal(row), k + 1
    return k


CARDS = {n: deals(n) for n in (8, 10, 16, 52, 54, 64)}


def thread(step, m=12):
    """The notches of one thread that starts at 0, without the last 0."""
    return [k * step % m for k in range(m // gcd(step, m))]


if __name__ == '__main__':
    assert DIALS == {13: 12, 17: 8, 19: 18, 23: 11, 31: 5}
    assert way(2, 31) == [1, 2, 4, 8, 16] and way(2, 17) == [1, 2, 4, 8, 16, 15, 13, 9]
    assert 2 ** 11 == 2048 == 89 * 23 + 1 and 30 // 5 == 6
    # cards
    assert deal([*'A2345678']) == [*'A5263748'] and deal([*'A5263748']) == [*'A3572468']
    assert CARDS == {8: 3, 10: 6, 16: 4, 52: 8, 54: 52, 64: 6} and all(deals(n) == order(2, n - 1) for n in range(4, 201, 2))
    assert all(deal(range(52)).index(k) == 2 * k % 51 for k in range(51)) and 256 == 5 * 51 + 1
    # thread
    for step in range(1, 12):
        ring = thread(step)
        assert len(ring) * gcd(step, 12) == 12 and [STONES[k] for k in ring] == way(STONES[step], 13)
    assert [s for s in range(1, 12) if len(thread(s)) == 12] == [1, 5, 7, 11]
    assert thread(3) == [0, 3, 6, 9] and thread(8) == [0, 8, 4] and thread(5) == [0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7]
    assert [STONES[s] for s in (2, 3, 5, 6, 8)] == [4, 8, 6, 12, 9]
    # puzzles
    assert pow(2, 100, 17) == 16 and 100 % 8 == 4
    assert all(order(n - 1, n) == 2 for n in range(3, 200))
    assert deals(14) == 12 and pow(2, 6, 13) == 12
    row = list(range(14))
    for _ in range(6):
        row = deal(row)
    assert row == [0, *range(12, 0, -1), 13]
    assert [order(a, 13) for a in (4, 10, 9, 12)] == [6, 6, 3, 2] and 4 * 10 % 13 == 1 and 9 * 12 % 13 == 4
    assert [x for x in range(13) if x * x % 13 == 10] == [6, 7] and [STONES.index(a) for a in (10, 5, 8, 6, 7)] == [10, 9, 3, 5, 11]
    assert [x for x in range(12) if pow(5, x, 13) == 8] == [3, 7, 11] and [9 * x % 12 for x in (3, 7, 11)] == [3, 3, 3]
    assert pow(5, 2, 23) == 2 and pow(5, 11, 23) == 22 and order(5, 23) == 22 and [pow(5, k, 23) for k in (2, 4, 8)] == [2, 4, 16]
    assert 16 * 2 * 5 == 160 == 6 * 23 + 22
    assert order(10, 7) == 6 and order(10, 49) == 42 and order(10, 11) == 2 and order(10, 77) == 6 == lcm(6, 2) and 10 ** 6 == 49 * 20408 + 8
    assert all(a * a % 24 == 1 for a in units(24)) and len(units(24)) == 8 and 5 * 5 % 48 == 25
    roots = [a for a in units(13) if order(a, 13) == 12]
    assert roots == [2, 6, 7, 11] and 2 * 7 == 14 and 6 * 11 == 5 * 13 + 1
    for p in filter(prime, range(5, 120)):
        assert prod(a for a in units(p) if order(a, p) == p - 1) % p == 1
    # the next door
    assert SQUARES == [1, 3, 4, 9, 10, 12] == sorted(STONES[::2]) and [a * a % 13 for a in units(13)] == [1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1]
    print('ok')
