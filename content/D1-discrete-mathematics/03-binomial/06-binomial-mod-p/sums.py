"""The numbers of tale 3.6."""
from itertools import combinations
from math import comb

STEPS = 32
ODD = [(n, k) for n in range(STEPS) for k in range(n + 1) if comb(n, k) % 2]
PER_STEP = [sum(comb(n, k) % 2 for k in range(n + 1)) for n in range(33)]
THREE = [(n, k, comb(n, k) % 3) for n in range(27) for k in range(n + 1) if comb(n, k) % 3]


def parts(n):
    """The doubling numbers 1, 2, 4, 8, ... whose sum is n, the largest first."""
    return [2 ** j for j in reversed(range(n.bit_length())) if n >> j & 1]


def digits(n, p):
    out = []
    while n:
        n, r = divmod(n, p)
        out.append(r)
    return out


def lucas(n, k, p):
    a, b, out = digits(n, p), digits(k, p), 1
    for i, x in enumerate(a):
        out *= comb(x, b[i] if i < len(b) else 0)
    return out % p


if __name__ == '__main__':
    assert len(ODD) == 243 == 3 ** 5 and sum(n + 1 for n in range(32)) == 528
    assert [sum(PER_STEP[:2 ** j]) for j in range(6)] == [1, 3, 9, 27, 81, 243]
    assert PER_STEP[:8] == [1, 2, 2, 4, 2, 4, 4, 8] and PER_STEP[10] == 4 and PER_STEP[31] == 32 and PER_STEP[32] == 2
    assert parts(10) == [8, 2] and parts(100) == [64, 32, 4] and parts(37) == [32, 4, 1] and parts(36) == [32, 4]
    assert comb(100, 37) % 2 == 0 and comb(100, 36) % 2 == 1 and sum(comb(100, k) % 2 for k in range(101)) == 8
    for n in range(130):
        sums = {sum(c) for r in range(len(parts(n)) + 1) for c in combinations(parts(n), r)}
        assert {k for k in range(n + 1) if comb(n, k) % 2} == sums and len(sums) == 2 ** len(parts(n))
    for m in range(1, 60):
        prime = m > 1 and all(m % d for d in range(2, m))
        assert m == 1 or prime == all(comb(m, k) % m == 0 for k in range(1, m))
        assert all(k * comb(m, k) == m * comb(m - 1, k - 1) for k in range(1, m + 1))
    assert [comb(7, k) // 7 for k in range(1, 7)] == [1, 3, 5, 5, 3, 1] and 3 * 35 == 7 * 15 and 2 * 6 == 4 * 3
    for p in (2, 3, 5, 7):
        assert all(comb(n, k) % p == lucas(n, k, p) for n in range(90) for k in range(n + 1))
    assert digits(10, 3) == [1, 0, 1] and digits(4, 3) == [1, 1] and comb(10, 4) == 210 == 3 * 70
    assert digits(47, 5) == [2, 4, 1] and digits(12, 5) == [2, 2] and comb(47, 12) == 52251400851 and lucas(47, 12, 5) == 1
    assert len(str(comb(100, 37))) == 28 and len(str(comb(31, 15))) == 9
    assert len(THREE) == 6 ** 3 == 216 and 3 ** 10 == 59049 and 1024 * 1025 // 2 == 524800
    assert parts(11) == [8, 2, 1] and [k for k in range(12) if comb(11, k) % 2] == [0, 1, 2, 3, 8, 9, 10, 11]
    three = [[comb(n, k) % 3 for k in range(n + 1)] for n in range(9)]
    assert three[3] == [1, 0, 0, 1] and three[5] == [1, 2, 1, 1, 2, 1] and three[6] == [1, 0, 0, 2, 0, 0, 1] and sum(map(bool, sum(three, []))) == 36
    print('ok')
