"""The sums of T1 1.6: lifting an answer from p to the powers of p."""


def lift(a, p, k, c):
    """All answers to x^2 = c modulo p^(k+1) that leave a at p^k."""
    return [a + p ** k * t for t in range(p) if ((a + p ** k * t) ** 2 - c) % p ** (k + 1) == 0]


def chain(a, p, steps, c):
    out = [a]
    for k in range(1, steps):
        (b,) = lift(out[-1], p, k, c)
        out.append(b)
    return out


def digits(x, p, n):
    out = []
    for _ in range(n):
        x, d = divmod(x, p)
        out.append(d)
    return out[::-1]


CANDIDATES = [(3 + 7 * t, (3 + 7 * t) ** 2 % 49) for t in range(7)]
THREE, FOUR = chain(3, 7, 9, 2), chain(4, 7, 4, 2)
LEVELS = {m: [x for x in range(m) if x * x % m == 1] for m in (2, 4, 8, 16)}
CHILDREN = {(m, x): [y for y in range(x, 2 * m, m) if y * y % (2 * m) == 1] for m in (2, 4, 8) for x in LEVELS[m]}

if __name__ == '__main__':
    assert CANDIDATES == [(3, 9), (10, 2), (17, 44), (24, 37), (31, 30), (38, 23), (45, 16)]
    assert THREE[:4] == [3, 10, 108, 2166] and FOUR == [4, 39, 235, 235]
    assert digits(2166, 7, 4) == [6, 2, 1, 3] and digits(235, 7, 4) == [0, 4, 5, 4] and digits(THREE[-1], 7, 9) == [4, 2, 1, 2, 1, 6, 2, 1, 3]
    assert 10 ** 2 - 2 == 2 * 49 and 108 ** 2 - 2 == 34 * 343 and 2166 ** 2 - 2 == 1954 * 2401
    # the straight questions for the wheels
    assert [t for t in range(7) if (1 + 6 * t) % 7 == 0] == [1] and [t for t in range(7) if (2 + 20 * t) % 7 == 0] == [2]
    assert [t for t in range(7) if (34 + 216 * t) % 7 == 0] == [6]
    assert [x for x in range(2401) if (x * x - 2) % 2401 == 0] == [235, 2166] and 235 + 2166 == 2401 == 7 ** 4
    # x^2 = 7 dies, x^2 = 0 has seven children
    assert [x for x in range(7) if (x * x - 7) % 7 == 0] == [0] and lift(0, 7, 1, 7) == [] and lift(0, 7, 1, 0) == [0, 7, 14, 21, 28, 35, 42]
    # x^2 = 1 at the powers of two
    assert LEVELS == {2: [1], 4: [1, 3], 8: [1, 3, 5, 7], 16: [1, 7, 9, 15]}
    assert CHILDREN == {(2, 1): [1, 3], (4, 1): [1, 5], (4, 3): [3, 7], (8, 1): [1, 9], (8, 3): [], (8, 5): [], (8, 7): [7, 15]}
    assert all(len([x for x in range(2 ** k) if x * x % 2 ** k == 1]) == 4 for k in range(3, 12))
    # the bill: the last three digits 041
    assert 108 ** 2 == 11664 and 11662 == 34 * 343 and 34 % 7 == 216 % 7 == 6
    assert (1 + 10 * 4) % 25 == 41 % 25 and 441 - 41 == 16 * 25 and (16 + 42 * 2) % 5 == 0 and -71 % 125 == 54 and 179 ** 2 == 32041
    assert chain(1, 5, 3, 41) == [1, 21, 71] and 71 ** 2 == 5041 and [x for x in range(1000) if x * x % 1000 == 41] == [71, 179, 321, 429, 571, 679, 821, 929]
    # the questions
    assert chain(1, 3, 3, 7) == [1, 4, 13] and 13 ** 2 == 169 == 6 * 27 + 7
    assert [x for x in range(5) if x * x % 5 == 2] == []
    assert [x for x in range(9) if x * x % 9 == 1] == [1, 8] and [x for x in range(27) if x * x % 27 == 1] == [1, 26]
    assert [x for x in range(108) if x * x % 108 == 1] == [1, 53, 55, 107]
    print('ok')
