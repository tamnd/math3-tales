"""The numbers of the workshop of T1 Chapter 1."""
from itertools import product
from math import factorial, gcd, lcm, prod


def loops(a, n):
    """The loops that the strings from k to a*k make on the cups 1 to n - 1 of a prime table."""
    seen, out = set(), []
    for k in range(1, n):
        if k in seen:
            continue
        loop = [k]
        while (m := loop[-1] * a % n) != k:
            loop.append(m)
        seen.update(loop)
        out.append(loop)
    return out


def tin(rows, columns):
    """The raisins 0, 1, 2 and so on in a baking tin: one row down and one column on, until a hole has one already."""
    holes, k = {}, 0
    while (k % rows, k % columns) not in holes:
        holes[k % rows, k % columns] = k
        k += 1
    return holes


def family(tray):
    """All trays that come out of one tray by turning."""
    return [tray[i:] + tray[:i] for i in range(len(set(tray[i:] + tray[:i] for i in range(len(tray)))))]


def families(n, sorts=2):
    return {min(family(t)): len(family(t)) for t in map(''.join, product('abcd'[:sorts], repeat=n))}


def order(a, n):
    k, x = 1, a % n
    while x != 1:
        k, x = k + 1, x * a % n
    return k


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


CUPS = 13
FIVES = loops(5, CUPS)
LENGTHS = {a: len(loops(a, CUPS)[0]) for a in range(1, CUPS)}

if __name__ == '__main__':
    # 1. strings
    assert FIVES == [[1, 5, 12, 8], [2, 10, 11, 3], [4, 7, 9, 6]]
    assert LENGTHS == {1: 1, 2: 12, 3: 3, 4: 6, 5: 4, 6: 12, 7: 12, 8: 4, 9: 3, 10: 6, 11: 12, 12: 2}
    for n in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for a in range(1, n):
            assert {len(w) for w in loops(a, n)} == {order(a, n)} and (n - 1) % order(a, n) == 0
    assert sorted(2 * k % 13 for k in FIVES[0]) == sorted(FIVES[1])
    # 2. tins
    assert len(tin(3, 4)) == 12 and len(tin(4, 6)) == 12 and len(tin(6, 9)) == 18 and len(tin(4, 5)) == 20
    for r in range(1, 13):
        for c in range(1, 13):
            assert len(tin(r, c)) == lcm(r, c) == r * c // gcd(r, c)
    assert all((r + c) % 2 == 0 for r, c in tin(4, 6))
    # 3. beans
    assert len(families(5)) == 8 and sorted(families(5).values()) == [1, 1] + [5] * 6
    assert sorted(families(4).values()) == [1, 1, 2, 4, 4, 4]
    assert [2 ** n - 2 for n in range(2, 8)] == [2, 6, 14, 30, 62, 126]
    assert [(2 ** n - 2) % n for n in range(2, 8)] == [0, 0, 2, 0, 2, 0]
    assert sorted(set(families(5, 3).values())) == [1, 5] and list(families(5, 3).values()).count(1) == 3 and 3 ** 5 - 3 == 240
    # puzzles
    assert 7 ** 2026 % 10 == 9 and 2026 == 506 * 4 + 2 and [7 ** k % 10 for k in range(1, 5)] == [7, 9, 3, 1]
    assert factorial(11) == 39916800 and 3 + 9 + 9 + 1 + 6 == 28 and 36 % 9 == 0
    assert next(x for x in range(1, 1000) if x % 3 == x % 4 == x % 5 == 1 and x % 7 == 0) == 301 == 43 * 7
    assert 61 % 7 == 5 and 60 % 7 == 4 and (5 + 4 * 4) % 7 == 0
    assert [n for n in range(2, 2000) if len(units(n)) == 2] == [3, 4, 6] and len(units(8)) == 4 and len(units(9)) == 6 and len(units(12)) == 4
    assert [x for x in range(11) if x ** 3 % 11 == 2] == [7] and 7 ** 3 == 343 == 31 * 11 + 2 and 2 ** 7 == 128 == 11 * 11 + 7
    assert prod(units(9)) % 9 == 8 and prod(units(12)) % 12 == 1 and [a for a in units(9) if a * a % 9 == 1] == [1, 8] and prod(units(12)) == 385 == 32 * 12 + 1
    assert [x for x in range(1000) if x * x % 1000 == x] == [0, 1, 376, 625] and 376 == 3 * 125 + 1 == 47 * 8 and 625 == 78 * 8 + 1 == 5 * 125
    assert [x % 8 for x in (1, 126, 251, 376)] == [1, 6, 3, 0] and [x % 8 for x in (125, 250, 375, 500, 625)] == [5, 2, 7, 4, 1]
    assert 376 ** 2 == 141376 and 625 ** 2 == 390625
    assert sorted({order(a, 17) for a in range(1, 17)}) == [1, 2, 4, 8, 16]
    assert [a for a in range(1, 17) if order(a, 17) == 2] == [16] and [a for a in range(1, 17) if order(a, 17) == 4] == [4, 13]
    pack = list(range(1, 53))
    now, times = pack, 0
    while True:
        new = [0] * 52
        for place, card in enumerate(now, 1):
            new[2 * place % 53 - 1] = card
        now, times = new, times + 1
        if now == pack:
            break
    assert times == 52 == order(2, 53) and 2 ** 13 % 53 == 30 and 30 * 30 == 900 == 16 * 53 + 52 and 8192 == 154 * 53 + 30 and 2 ** 4 % 53 == 16
    # the next door
    assert loops(2, 13) == [[1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]]
    assert loops(2, 7) == [[1, 2, 4], [3, 6, 5]] and loops(3, 7) == [[1, 3, 2, 6, 4, 5]] and all(a * a % 8 == 1 for a in units(8))
    print('ok')
