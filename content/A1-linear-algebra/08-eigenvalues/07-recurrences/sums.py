"""Every number of A1 8.7 that a reader can check."""
from fractions import Fraction as F
from itertools import product
from math import sqrt

PHI, PSI = (1 + sqrt(5)) / 2, (1 - sqrt(5)) / 2


def months(grown, small, n, new=1):
    """The herd in n months: each grown pair brings `new` small pairs, and each small pair grows up."""
    out = [(grown, small)]
    for _ in range(n - 1):
        g, s = out[-1]
        out.append((g + s, new * g))
    return out


def rule(p, q, a, b, n):
    out = [a, b]
    while len(out) < n:
        out.append(p * out[-1] + q * out[-2])
    return out


# the herd of Edmund in twelve months, and one year later
herd = months(0, 1, 24)
total = [g + s for g, s in herd]
assert herd[:6] == [(0, 1), (1, 0), (1, 1), (2, 1), (3, 2), (5, 3)]
assert total[:12] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144] and herd[11] == (89, 55)
assert total[23] == 46368 == 144 * 322 and round(PHI ** 12) == 322

# the quotients
assert [round(total[k + 1] / total[k], 3) for k in range(8)] == [1, 2, 1.5, 1.667, 1.6, 1.625, 1.615, 1.619]
assert round(144 / 89, 3) == 1.618

# the form of Edmund: 3 crates in the fourth month, and then 1.5 times as many each month
crates = [3 * F(3, 2) ** k for k in range(9)]
assert crates[0] == total[3] and round(crates[8]) == 77
assert all(c < t for c, t in zip(crates[1:], total[4:12], strict=True))
assert total[2] * 2 ** 9 == 1024

# the two numbers of the machine
assert round(PHI, 3) == 1.618 and round(PSI, 3) == -.618
assert abs(PHI * PSI + 1) < 1e-12 and abs(PHI + PSI - 1) < 1e-12 and round(1 / PHI, 3) == .618

# the grown pairs beside the road: each number is -0.618 times the last one
beside = [g - PHI * s for g, s in herd]
assert [round(x, 3) for x in beside[:7]] == [-1.618, 1, -.618, .382, -.236, .146, -.09]
assert all(abs(beside[k + 1] - PSI * beside[k]) < 1e-9 for k in range(12))
assert 0 < beside[11] < .01 and round(beside[3], 1) == .4

# the formula, and the nearest whole number
assert all(abs((PHI ** n - PSI ** n) / sqrt(5) - total[n - 1]) < 1e-6 for n in range(1, 25))
assert all(round(PHI ** n / sqrt(5)) == total[n - 1] for n in range(1, 25))
assert round(PHI ** 12 / sqrt(5), 3) == 144.001

# the play: which numbers of the form are right to one part in a hundred in each of twelve months
good = [t for t in range(1400, 1801) if all(abs(144 * (t / 1000) ** n / total[11 + n] - 1) < .01 for n in range(1, 13))]
assert good == [1617, 1618, 1619]

# thirty ships, and seven of them with children
assert 2 * 30 + 7 == 67 and 144 - 67 == 77
assert round(100 / PHI) == 62 and round(77 * PHI / PHI) == 77

# puzzle 1
cousin = [g + s for g, s in months(1, 3, 6)]
assert cousin == [4, 5, 9, 14, 23, 37] and round(37 / 23, 2) == 1.61
# puzzle 2
marsh = [g + s for g, s in months(0, 1, 6, new=2)]
assert marsh == [1, 1, 3, 5, 11, 21] == [(2 ** k - (-1) ** k) // 3 for k in range(1, 7)]
# puzzle 3
ways = [sum(1 for n in range(k + 1) for w in product((1, 2), repeat=n) if sum(w) == k) for k in range(11)]
assert ways[1:6] == [1, 2, 3, 5, 8] and ways[10] == 89 and ways[6] == 13
# puzzle 4
assert rule(4, -4, 0, 1, 6) == [0, 1, 4, 12, 32, 80] == [k * 2 ** k // 2 for k in range(6)]

# the red boat on Saturday
x, y = F(6), F(0)
for _ in range(5):
    x, y = (5 * x + 2 * y) / 6, (x + 4 * y) / 6
assert (x, y) == (4 + F(1, 16), 1 + F(15, 16))
