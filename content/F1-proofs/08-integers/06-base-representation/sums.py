"""Every number and every claim of F1 8.6 that a reader can check."""

LEFT, RIGHT, ROWS = 14, 11, 8
ROW = LEFT+RIGHT
STONES = ROW*ROWS
NOTCHES = [1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1]
DOTS = 8          # the teacher marked the places 1, 2, 4 and 8 with dots
ORDERS = [13, 45, 100, 200, 3233]


def digits(n, b):
    """Digits of n in base b, the largest place first: divide, keep the rest, and read from the bottom."""
    d = []
    while n: d.append(n % b); n //= b
    return d[::-1]


def value(d, b):
    """Horner's rule."""
    n = 0
    for x in d: n = n*b+x
    return n


def ladder(d):
    """All values on the way from the left end."""
    return [value(d[:k+1], 2) for k in range(len(d))]


if __name__ == '__main__':
    # the two books
    assert (ROW, STONES) == (25, 200) and digits(LEFT, 12) == [1, 2] and digits(RIGHT, 12) == [11] and digits(ROW, 12) == [2, 1]
    assert digits(STONES, 12) == [1, 4, 8] and 144+4*12+8 == 200 and 148+52 == 200 and digits(47, 12) == [3, 11] and digits(10, 12) == [10]
    assert [divmod(200, 12), divmod(16, 12), divmod(1, 12)] == [(16, 8), (1, 4), (0, 1)] and digits(STONES, 10) == [2, 0, 0]
    # the notches, from both ends
    assert value(NOTCHES, 2) == 3233 and value(NOTCHES[::-1], 2) == 2131 and len(NOTCHES) == 12 and digits(3233, 2) == NOTCHES
    assert ladder(NOTCHES) == [1, 3, 6, 12, 25, 50, 101, 202, 404, 808, 1616, 3233]
    assert [2**(11-k) for k, x in enumerate(NOTCHES) if x] == [2048, 1024, 128, 32, 1] and 2048+1024+128+32+1 == 3233
    # exactly one way for each number, in each base up to 16
    for b in range(2, 17):
        for n in range(1, 3000):
            d = digits(n, b); assert value(d, b) == n and all(0 <= x < b for x in d) and d[0]
        assert len({tuple(digits(n, b)) for n in range(1, 3000)}) == 2999
    # the play
    assert [''.join(map(str, digits(n, 2))) for n in ORDERS] == ['1101', '101101', '1100100', '11001000', '110010100001']
    assert value([1, 0, 1, 1], 2) == 11 and digits(45, 2) == digits(45, 2)[::-1] and digits(200, 2) == digits(100, 2)+[0]
    # at home and in the puzzles
    assert sum(2**k for k in range(5)) == 31 and sum(2**k for k in range(10)) == 1023 and digits(21, 2) == [1, 0, 1, 0, 1]
    assert digits(100, 12) == [8, 4] and value([1, 0, 0], 12) == 144
    assert [r for r in range(2, 12) if 12 % r == 0] == [2, 3, 4, 6] and all((n % r == 0) == (n % 12 % r == 0) for r in (2, 3, 4, 6) for n in range(500))
    assert 2**12-1 == 4095 and 2**19 < 10**6 < 2**20 and 2**20 == 1048576 and 2**19 == 524288
    # the cards and the postcard
    assert digits(4, 3) == [1, 1] and digits(256, 3) == [1, 0, 0, 1, 1, 1] and [k for k in range(4374) if 2 not in digits(2**k, 3)] == [0, 2, 8]
    x, t = 1, []
    for _ in range(12): x *= 2; t.append(x//10); x %= 10
    assert t == [0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1]
