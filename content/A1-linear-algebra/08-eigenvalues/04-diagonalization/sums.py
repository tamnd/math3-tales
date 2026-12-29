"""Every number of A1 8.4 that a reader can check."""
from decimal import Decimal as Dec


def winch(v):
    """One turn: each drum gains a hundredth of the rope on the other drum."""
    return (v[0] + v[1] / 100, v[1] + v[0] / 100)


def close(a, b, e=0.005):
    return all(abs(p - q) <= e for p, q in zip(a, b, strict=True))


# the page of Oliver, exact
v = (Dec(30), Dec(10))
page = [v := winch(v) for _ in range(7)]
assert page[0] == (Dec("30.1"), Dec("10.3")) and page[1] == (Dec("30.203"), Dec("10.601"))
assert page[2] == (Dec("30.30901"), Dec("10.90303"))
assert page[6][0] == Dec("30.7633605212101")
assert 3 * 100 == 5 * 60

# the two roads, and the start of the ropes on them
assert close(winch((20, 20)), (20.2, 20.2), 1e-12) and close(winch((10, -10)), (9.9, -9.9), 1e-12)
assert (20 + 10, 20 - 10) == (30, 10)


# doubling, with six decimals as Oliver does it
def doubled(b):
    t = [b]
    for _ in range(6):
        t.append(round(t[-1] ** 2, 6))
    return t, round(round(t[6] * t[5], 6) * t[2], 6)


up, p = doubled(1.01)
down, q = doubled(0.99)
assert 64 + 32 + 4 == 100
assert [round(x, 4) for x in up] == [1.01, 1.0201, 1.0406, 1.0829, 1.1726, 1.3749, 1.8905]
assert [round(x, 4) for x in down] == [0.99, 0.9801, 0.9606, 0.9227, 0.8515, 0.725, 0.5256]
assert (round(p, 4), round(q, 4)) == (2.7048, 0.366)
assert (round(1.01**100, 4), round(0.99**100, 4)) == (2.7048, 0.366)


def end(a, b):
    s, c = (a + b) / 2 * 1.01**100, (a - b) / 2 * 0.99**100
    return (s + c, s - c)


# the long way gives the same end
v = (30.0, 10.0)
for _ in range(100):
    v = winch(v)
assert close(v, end(30, 10), 1e-9)
assert round(20 * 2.7048, 1) == 54.1 and round(10 * 0.366, 2) == 3.66
assert close(end(30, 10), (57.8, 50.4), 0.05)
assert close(end(30, 12), (60.1, 53.5), 0.05) and close(end(30, 14), (62.4, 56.6), 0.05)
assert close(end(28, 14), (59.4, 54.2), 0.05) and (21 + 7, 21 - 7) == (28, 14)
assert close((21 * 2.7048, 7 * 0.366), (56.8, 2.56))
assert close(end(27, 15), (59.0, 54.6), 0.05)
assert 0 < (end(28, 14)[1] - 54) * 12 < 3

# no start costs fewer than six feet, only one costs six, and the next costs eight
good = sorted((abs(a - 30) + abs(b - 10), a, b) for a in range(61) for b in range(61) if all(54 <= x <= 60 for x in end(a, b)))
assert good[0] == (6, 28, 14) and good[1] == (8, 27, 15)
assert 6 * 15 == 90 and 8 * 15 == 120 and 20 * 15 == 300


# the secret: A = P D P^-1, for the winch and for the machine of Monday
def mul(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(2)) for j in range(2)) for i in range(2))


P, R = ((1, 1), (1, -1)), ((0.5, 0.5), (0.5, -0.5))
assert mul(P, R) == ((1, 0), (0, 1))
W = mul(mul(P, ((1.01, 0), (0, 0.99))), R)
assert all(close(a, b, 1e-12) for a, b in zip(W, ((1, 0.01), (0.01, 1)), strict=True))
assert mul(mul(P, ((3, 0), (0, 1))), R) == ((2, 1), (1, 2)) and len(str(3**100)) == 48

# doubling with the whole box: eight products of eight multiplications
assert 8 * 8 == 64 and 2 * 8 == 16

# the puzzles
x = (2, -1)
for _ in range(5):
    x = (4 * x[0] + x[1], 2 * x[0] + 3 * x[1])
assert x == (3125 + 32, 3125 - 64) == (3157, 3061) and 5**5 == 3125 and 2**5 == 32
assert close(end(20, 20), (54.1, 54.1), 0.05)
wrong = mul(mul(P, ((0.99, 0), (0, 1.01))), R)
assert all(close(a, b, 1e-12) for a, b in zip(wrong, ((1, -0.01), (-0.01, 1)), strict=True))

# the postcard of N1 and the red boat
assert round(1.001**1000, 4) == 2.7169
a, b = 4.5, 1.5
assert ((5 * a + 2 * b) / 6, (a + 4 * b) / 6) == (4.25, 1.75)
