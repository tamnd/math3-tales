"""The numbers of tale 3.2. Each identity is checked by listing the crews."""
from itertools import combinations
from math import comb

CREWS = list(combinations(range(1, 8), 3))
BY_TOP = {top: [c for c in CREWS if max(c) == top] for top in range(3, 8)}
BY_BANK = {k: [c for c in CREWS if sum(r <= 4 for r in c) == k] for k in range(4)}
LAYERS = [n * (n + 1) // 2 for n in range(1, 7)]

if __name__ == '__main__':
    assert len(CREWS) == 35 == comb(7, 3) == comb(7, 4)
    assert [len(v) for v in BY_TOP.values()] == [1, 3, 6, 10, 15]
    assert [len(v) for v in BY_BANK.values()] == [1, 12, 18, 4] == [comb(4, k) * comb(3, 3 - k) for k in range(4)]
    assert 3 * 35 == 105 == 7 * 15 and comb(6, 2) == 15
    assert LAYERS == [1, 3, 6, 10, 15, 21] and sum(LAYERS) == 56 == comb(8, 3)
    assert 3 + 6 + 10 + 15 == 34 and (2, 3, 7) in BY_TOP[7] and (2, 3, 7) in BY_BANK[2]
    assert 1 + 2 + 3 + 4 == 10 == comb(5, 2) and sum(range(1, 101)) == 5050 == comb(101, 2)
    assert 1 + 16 + 36 + 16 + 1 == 70 == comb(8, 4)
    assert 1 + 4 + 9 + 16 == 30 == comb(5, 3) + comb(6, 3) == 10 + 20
    assert 7 * 6 * 5 / 6 == 35 and 1 + 4 + 10 == 15 == comb(6, 4)
    assert comb(20, 18) == comb(20, 2) == 190
    for n in range(13):
        for k in range(n + 1):
            assert comb(n, k) == comb(n, n - k)
            assert sum(comb(j, k) for j in range(k, n + 1)) == comb(n + 1, k + 1)
            if k:
                assert k * comb(n, k) == n * comb(n - 1, k - 1)
        assert sum(comb(n, k) ** 2 for k in range(n + 1)) == comb(2 * n, n)
        for m in range(8):
            for r in range(n + m + 1):
                assert sum(comb(m, k) * comb(n, r - k) for k in range(r + 1)) == comb(m + n, r)
    print('ok')
