"""The sums of T1 1.7: repeated squaring at the table with 97 chairs, and the inverse by Euclid's algorithm."""
from math import gcd

N = 97


def halves(e):
    """The evenings from 1 up to e: each is twice the one before, or twice and one more."""
    out = [e]
    while out[-1] > 1:
        out.append(out[-1] // 2)
    return out[::-1]


def products(e):
    return e.bit_length() - 1 + e.bit_count() - 1


def euclid(a, n):
    """The remainders of n and a, with the number of times a that gives each of them modulo n."""
    r, c, q = [n, a], [0, 1], []
    while r[-1] != 1:
        k = r[-2] // r[-1]
        q.append(k)
        r.append(r[-2] - k * r[-1])
        c.append(c[-2] - k * c[-1])
    return r, c, q


EVENINGS = [(e, pow(3, e, N)) for e in halves(1000)]
WEIGHTS = [(2 ** k, pow(3, 2 ** k, N)) for k in range(10)]
VISITED = [pow(3, k, N) for k in range(48)]
STRIP = euclid(36, N)

if __name__ == '__main__':
    assert EVENINGS == [(1, 3), (3, 27), (7, 53), (15, 85), (31, 44), (62, 93), (125, 48), (250, 73), (500, 91), (1000, 36)]
    chair = 3
    for (e, _), (g, want) in zip(EVENINGS, EVENINGS[1:], strict=False):
        chair = chair * chair % N * (3 if g == 2 * e + 1 else 1) % N
        assert chair == want
    assert 27 * 27 == 729 == 7 * 97 + 50 and 3 * 50 == 97 + 53
    assert products(1000) == 14 and products(10 ** 6) == 25 and products(10 ** 9) == 41 and products(100) == 8
    assert products(90) == 9 and products(2 ** 16 + 1) == 17
    assert [pow(3, k, N) for k in range(6)] == [1, 3, 9, 27, 81, 49] and pow(3, 412, N) == 16
    assert WEIGHTS == [(1, 3), (2, 9), (4, 81), (8, 62), (16, 61), (32, 35), (64, 61), (128, 35), (256, 61), (512, 35)]
    assert 61 * 35 == 22 * 97 + 1 and 62 * 35 == 22 * 97 + 36 and 512 + 256 + 128 + 64 + 32 + 8 == 1000
    assert len(str(3 ** 1000)) == 478 and 96 * 96 == 9216
    # counting evenings in rounds of 97 is wrong, in rounds of 96 it is right
    assert 1000 == 10 * 97 + 30 and pow(3, 30, N) == 47 and 1000 == 10 * 96 + 40 and pow(3, 40, N) == 36
    assert pow(2, 100, 101) == 1 and pow(2, 90, 91) == 64 and 91 == 7 * 13 and 341 == 11 * 31 and pow(2, 340, 341) == 1
    r, c, q = STRIP
    assert r == [97, 36, 25, 11, 3, 2, 1] and c == [0, 1, -2, 3, -8, 27, -35] and q == [2, 1, 2, 3, 1]
    assert all((36 * b - a) % N == 0 for a, b in zip(r, c, strict=True)) and 36 * 62 % N == 1 and 62 * pow(3, 1000, N) % N == 1
    assert len(set(VISITED)) == 48 and pow(3, 48, N) == 1 and not {5, 7, 10} & set(VISITED) and {2, 8, 9} <= set(VISITED)
    # the questions
    assert halves(45) == [1, 2, 5, 11, 22, 45] and [pow(3, e, 101) for e in halves(45)] == [3, 9, 41, 94, 49, 32] and products(45) == 8
    assert euclid(7, 20)[:2] == ([20, 7, 6, 1], [0, 1, -2, 3]) and gcd(7, 20) == 1
    assert [x for x in range(105) if (x % 3, x % 5, x % 7) == (2, 3, 2)] == [23]
    print('ok')
