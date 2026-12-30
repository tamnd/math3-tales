"""The numbers of T1 2.5: the list of dancer 2, products as sums, the handkerchiefs, leaps of ten on 101 stones, and the secret beat."""
import runpy
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
order, units, way = ONE['order'], ONE['units'], ONE['way']


def index(g, n):
    """The list {stone: beat} of a dancer g who visits all units."""
    return {stone: beat for beat, stone in enumerate(way(g, n))}


STONES = way(2, 13)                                  # beat -> stone
BEAT = index(2, 13)                                  # stone -> beat
CUBES = {x: x ** 3 % 13 for x in range(1, 13)}       # where dancer x is at beat 3
BIG = index(2, 101)
SMALL = way(2, 101)[:10]                             # the ten small steps
LEAPS = [3 * 65 ** i % 101 for i in range(7)]        # back in leaps of ten beats


if __name__ == '__main__':
    assert STONES == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
    assert [BEAT[a] for a in range(1, 13)] == [0, 1, 4, 2, 9, 5, 11, 3, 8, 10, 7, 6]
    six = way(6, 13)
    assert six == [1, 6, 10, 8, 9, 2, 12, 7, 3, 5, 4, 11] and index(6, 13)[9] == 4 and six[8] == 3
    for g in (2, 6, 7, 11):
        i = index(g, 13)
        assert all(i[a * b % 13] == (i[a] + i[b]) % 12 for a in i for b in i)
    for a, b, i, j, c in ((3, 4, 4, 2, 12), (2, 5, 1, 9, 10), (3, 3, 4, 4, 9), (2, 6, 1, 5, 12)):
        assert (BEAT[a], BEAT[b], STONES[i + j]) == (i, j, c) and a * b == c
    assert BEAT[7] + BEAT[8] == 14 and 7 * 8 == 56 == 4 * 13 + 4 and STONES[14 - 12] == 4 and STONES[14 - 13] == 2
    # the handkerchiefs
    assert [x for x in CUBES if CUBES[x] == 5] == [7, 8, 11] and [BEAT[x] for x in (8, 11, 7)] == [3, 7, 11]
    assert 2 not in CUBES.values() and set(CUBES.values()) == {1, 5, 8, 12} == {STONES[k] for k in (0, 3, 6, 9)}
    assert [x for x in range(1, 13) if x ** 5 % 13 == 7] == [11] and BEAT[11] == 7 and 5 * 7 == 35 == 24 + 11
    assert 6 ** 9 % 13 == 5 and [x for x in range(12) if pow(6, x, 13) == 5] == [9] and BEAT[6] == 5 and 45 == 36 + 9
    assert 5 ** 4 == 625 == 48 * 13 + 1 and 2 ** 4 == 16 == 13 + 3
    for p in (5, 7, 11, 13, 17, 19, 23):
        for k in range(1, 2 * p):
            d = gcd(k, p - 1)
            for a in range(1, p):
                many = sum(pow(x, k, p) == a for x in range(1, p))
                assert many == (d if pow(a, (p - 1) // d, p) == 1 else 0)
    assert sorted({x * x % 13 for x in range(1, 13)}) == [1, 3, 4, 9, 10, 12]
    # 101 stones
    assert order(2, 101) == 100
    square = [2 ** (2 ** i) % 101 for i in range(7)]
    assert square == [2, 4, 16, 54, 88, 68, 79] and 69 == 64 + 4 + 1 and 79 * 16 * 2 % 101 == 3
    assert SMALL == [1, 2, 4, 8, 16, 32, 64, 27, 54, 7] and 2 ** 10 == 1024 == 10 * 101 + 14 and 14 * 65 == 910 == 9 * 101 + 1
    assert LEAPS == [3, 94, 50, 18, 59, 98, 7] and SMALL[9] == 7 and BIG[3] == 69 == 6 * 10 + 9
    assert [BIG[a] for a in (1, 2, 3, 4, 5, 6)] == [0, 1, 69, 2, 24, 70]
    # the secret beat
    assert order(5, 23) == 22 and 5 ** 6 % 23 == 8 and 5 ** 15 % 23 == 19
    assert 19 ** 6 % 23 == 8 ** 15 % 23 == 5 ** (6 * 15) % 23 == 2 and 8 * 19 == 152 == 6 * 23 + 14 and pow(5, 6 + 15, 23) == 14
    # the questions
    assert BEAT[10] == 10 and BEAT[12] == 6 and (10 + 6) % 12 == 4 and 10 * 12 % 13 == 3 == STONES[4]
    assert [a for a in (2, 5, 8) if a in CUBES.values()] == [5, 8] and 8 ** 4 % 13 == 1 and 2 ** 4 % 13 == 3
    assert 5 ** 3 == 125 == 5 * 23 + 10 and 19 ** 3 % 23 == 5 == 10 ** 15 % 23
    print('ok')
