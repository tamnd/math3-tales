"""The numbers of the workshop of F1 Chapter 8. A test of many cases is not a proof. The proofs stand in the tales and in the answers."""
from collections import deque
from math import gcd, isqrt

PAIRS = [(4, 7), (6, 10), (9, 14)]
TUB = 60
SHEET, PAPER = (27, 21), (297, 210)
CUPS = [16, 8, 4, 2, 1]
RODS = range(2, 14)


def squares(long, short):
    """Cut squares off a sheet until nothing is left: (long side, short side, number of squares) for each cut."""
    out = []
    while short:
        out.append((long, short, long // short))
        long, short = short, long % short
    return out


def fewest(a, b, goal, tub=TUB):
    """The smallest number of steps to `goal` litres, or None. Every amount that the tub can reach is visited."""
    seen, todo = {0: 0}, deque([0])
    while todo:
        n = todo.popleft()
        for step in (a, -a, b, -b):
            if 0 <= n + step <= tub and n + step not in seen:
                seen[n + step] = seen[n] + 1
                todo.append(n + step)
    return seen.get(goal)


def cups(n):
    """The five cups for n: 1 stands, 0 is upside down."""
    return [n // c % 2 for c in CUPS]


def parts(n):
    """Into how many equal parts a rod of n fingers can be sawn, if each part has at least 2 fingers."""
    return [k for k in range(2, n) if n % k == 0 and n // k >= 2]


if __name__ == '__main__':
    # the three pairs of jugs
    assert [fewest(a, b, 1) for a, b in PAIRS] == [3, None, 5] and fewest(6, 10, 2) == 3
    assert 4 + 4 - 7 == 1 and 6 + 6 - 10 == 2 and 14 + 14 - 9 - 9 - 9 == 1
    assert [gcd(*p) for p in PAIRS] == [1, 2, 1]
    # the sheets of paper
    assert squares(*SHEET) == [(27, 21, 1), (21, 6, 3), (6, 3, 2)] and (27 // 3) * (21 // 3) == 63
    assert 1 * 21**2 + 3 * 6**2 + 2 * 3**2 == 27 * 21
    assert squares(*PAPER) == [(297, 210, 1), (210, 87, 2), (87, 36, 2), (36, 15, 2), (15, 6, 2), (6, 3, 2)] and gcd(*PAPER) == 3
    # the cups
    turns = [sum(cups(n)[k] != cups(n + 1)[k] for n in range(31)) for k in range(5)]
    assert turns == [1, 3, 7, 15, 31] and sum(turns) == 57 and sum(CUPS) == 31 and 2 * 31 == 62
    assert [n + 1 for n in range(31) if all(a != b for a, b in zip(cups(n), cups(n + 1), strict=True))] == [16]
    assert cups(11) == [0, 1, 0, 1, 1] and cups(12) == [0, 1, 1, 0, 0] and 2**8 - 1 == 255
    # the puzzles
    assert [n for n in range(1, 100) if n % 12 == 0 and n % 18 == 0] == [36, 72]
    assert fewest(9, 15, 6) == 2 and fewest(9, 15, 4) is None and fewest(9, 15, 3) == 3 and 9 + 9 - 15 == 3
    assert all(gcd(n, n + 1) == 1 and gcd(n, n + 2) == (1 if n % 2 else 2) for n in range(1, 500))
    assert divmod(-1000, 7) == (-143, 1) and 143 * 7 == 1001
    assert [b for b in range(5, 200) if 2 * b * b + 4 * b + 2 == 200] == [9] and isqrt(100) == 10
    assert 2 * 64 + 4 * 8 + 2 == 162 and 2 * 81 + 4 * 9 + 2 == 200
    assert 200 - 13 == 187 == 17 * 11 and 144 - 1 == 13 * 11 and 1 + 4 + 8 == 13 and 7215 - 15 == 7200 == 800 * 9
    assert all(n % 9 == sum(map(int, str(n))) % 9 for n in range(10000))
    assert 2 * 14 - 3 * 9 == 1 == 11 * 9 - 7 * 14 and 11 * 9 == 99 and 7 * 14 == 98 and 11 - 14 == -3 and -7 + 9 == 2
    loads = sorted(x + 3 * y + 9 * z for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1))
    assert loads == list(range(-13, 14)) and 9 - 3 - 1 == 5 and 9 - 3 + 1 == 7 and 9 + 3 - 1 == 11 and 1 + 3 + 9 == 13
    r = 2**.5
    assert f'{r:.3f}' == '1.414' and 1 // (r - 1) == 2
    assert abs((1 - 2 * (r - 1)) - (r - 1) ** 2) < 1e-12 and abs((r - 1) * (r + 1) - 1) < 1e-12
    # the next door
    assert [n for n in RODS if not parts(n)] == [2, 3, 5, 7, 11, 13] and parts(12) == [2, 3, 4, 6] and parts(9) == [3]
    whole = [n for n in RODS if not parts(n)]
    assert [b - a for a, b in zip(whole[:-1], whole[1:], strict=True)] == [1, 2, 2, 4, 2] and all(13 % k for k in range(2, 7)) and 13 / 7 < 2
