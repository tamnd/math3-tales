"""The numbers of D1 16.5: the stamps of the Bureau of Halves, and three products instead of four."""
from math import comb, log, log2


def floors(n, a, b, d):
    """The own work of all jobs on each floor: a jobs of size n/b for each job of size n, and n**d stamps for a job of size n."""
    out, jobs = [], 1
    while n >= 1:
        out.append(jobs * n**d)
        if n == 1:
            return out
        assert n % b == 0
        n, jobs = n // b, jobs * a


RULES = [(2, 2, 0), (2, 2, 1), (2, 2, 2)]  # one stamp, a stamp on each sheet, a table of stamps
N = 64


def three(x, y, base):
    """The three products and the answer: x = a base + b and y = c base + d."""
    (a, b), (c, d) = divmod(x, base), divmod(y, base)
    big, small, both = a * c, b * d, (a + b) * (c + d)
    return big, small, both, big * base**2 + (both - big - small) * base + small


if __name__ == '__main__':
    one, sheet, table = (floors(N, *r) for r in RULES)
    assert one == [1, 2, 4, 8, 16, 32, 64] and sum(one) == 127
    assert sheet == [64] * 7 and sum(sheet) == 448
    assert table == [4096, 2048, 1024, 512, 256, 128, 64] and sum(table) == 8128 < 2 * 4096
    assert [sum(floors(128, *r)) for r in RULES] == [255, 1024, 32640]
    for a in range(1, 10):  # the three cases, on all small a, b, d
        for b in (2, 3):
            for d in (0, 1, 2):
                for k in range(1, 9):
                    row, r = floors(b**k, a, b, d), a / b**d
                    assert row[-1] == a**k and all(abs(v / row[0] / r**j - 1) < 1e-9 for j, v in enumerate(row))
                    if r < 1:
                        assert row[0] <= sum(row) <= row[0] / (1 - r) + 1e-6
                    elif r == 1:
                        assert sum(row) == (k + 1) * row[0]
                    else:
                        assert row[-1] <= sum(row) <= row[-1] / (1 - 1 / r) + 1e-6 * row[-1]
    assert three(47, 63, 10) == (24, 21, 99, 47 * 63) and 47 * 63 == 2961 == 2400 + 540 + 21 and 99 - 24 - 21 == 54 == 12 + 42
    assert 2400 + 120 + 420 + 21 == 2961
    assert all(three(x, y, 10)[3] == x * y for x in range(100) for y in range(100))
    assert three(4738, 6321, 100)[3] == 4738 * 6321
    assert [(4**k, 3**k) for k in (1, 3, 6)] == [(4, 3), (64, 27), (4096, 729)] and 2**6 == 64
    assert 4**10 == 1048576 and 3**10 == 59049 and 2**10 == 1024 and 17 < 4**10 / 3**10 < 18
    assert floors(8, 4, 2, 1) == [8, 16, 32, 64] and floors(8, 3, 2, 1) == [8, 12, 18, 27]
    assert round(log2(3), 3) == 1.585 and round(log2(7), 3) == 2.807 and abs(3**10 - 1024**log2(3)) < 1e-6
    assert abs(log(9, 3) - 2) < 1e-12
    # a house with r = 3/4: each storey takes a quarter of what is missing from four times the top one
    row = floors(8, 3, 2, 2)
    assert row == [64, 48, 36, 27] and [256 - sum(row[:j]) for j in (1, 2)] == [192, 144] and all(4 * row[j] == 256 - sum(row[:j]) for j in range(1, 4))
    assert sum(floors(2**12, 3, 2, 2)) < 4 * 4**12
    # questions
    assert floors(8, 4, 2, 2) == [64] * 4 and floors(8, 8, 2, 2) == [64, 128, 256, 512] and floors(8, 1, 2, 1) == [8, 4, 2, 1]
    assert [2**j * (2**(6 - j)) * (6 - j) for j in range(7)] == [384, 320, 256, 192, 128, 64, 0] and comb(7, 2) * 64 == 1344
    print('16.5: all sums agree')
