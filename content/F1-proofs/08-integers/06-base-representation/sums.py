"""The numbers of F1 8.6. A test of many cases is not a proof. The proof stands in the tale."""
STONES, ROWS, EACH = 200, 8, 25


def digits(n, base):
    """The digits of n from the left, found by dividing again and again."""
    out = []
    while n:
        n, r = divmod(n, base)
        out.append(r)
    return out[::-1]


def value(signs, base):
    """Horner's way back: from the left, times the base, plus the next digit."""
    n = 0
    for d in signs:
        n = n * base + d
    return n


BASES = [12, 10, 3, 2]
WRONG = value([8, 4, 1], 12)
FENCES = [(200, 16, 8), (16, 1, 4), (1, 0, 1)]  # number, full dozens, rest


def lists(n, base, places):
    """All lists of digits with at most `places` places, a first digit that is not 0, and the value n. Every list is tried."""
    found = []
    todo = [[d] for d in range(1, base)]
    while todo:
        signs = todo.pop()
        if value(signs, base) == n:
            found.append(signs)
        if len(signs) < places:
            todo += [signs + [d] for d in range(base)]
    return found


if __name__ == '__main__':
    assert ROWS * EACH == STONES and STONES - 148 == 52
    assert digits(200, 12) == [1, 4, 8] and 1 * 144 + 4 * 12 + 8 == 200 and all(divmod(n, 12) == (q, r) for n, q, r in FENCES)
    assert digits(200, 10) == [2, 0, 0] and digits(200, 3) == [2, 1, 1, 0, 2] and digits(200, 2) == [1, 1, 0, 0, 1, 0, 0, 0]
    assert 2 * 81 + 27 + 9 + 2 == 200 == 128 + 64 + 8
    assert WRONG == 1201 == 8 * 144 + 4 * 12 + 1 and WRONG - STONES == 1001
    assert 16 * 12 + 8 == 200 and 1 * 12 + 4 == 16
    assert 144 <= 200 < 1728 and 128 <= 200 < 256 and 81 <= 200 < 243 and 12**3 == 1728
    for base in (2, 3, 5, 10, 12):
        for n in range(1, 300):
            signs = digits(n, base)
            assert value(signs, base) == n and signs[0] and all(0 <= d < base for d in signs)
            assert base ** (len(signs) - 1) <= n < base ** len(signs)
            assert n % base == signs[-1]
    assert all(lists(n, 3, 5) == [digits(n, 3)] for n in range(1, 60)) and lists(200, 12, 3) == [[1, 4, 8]]
    assert digits(131, 12) == [10, 11] and digits(12, 12) == [1, 0] and digits(144, 12) == [1, 0, 0]
    assert digits(45, 2) == [1, 0, 1, 1, 0, 1] and digits(45, 5) == [1, 4, 0] and value([7, 7, 7], 8) == 511 == 8**3 - 1
    assert digits(1000, 7) == [2, 6, 2, 6]
    # which numbers the last digit tells about: the divisors of the base
    for base, tell in ((10, {2, 5, 10}), (12, {2, 3, 4, 6, 12})):
        assert {d for d in range(2, 13) if all((n % d == 0) == (n % base % d == 0) for n in range(1, 500))} == tell
    assert 200 % 5 == 0 and 8 % 5 and 200 % 4 == 0 == 8 % 4 and 200 % 3 and 8 % 3
    assert all(199 % d for d in range(2, 199))
    assert 2 * 20 + 6 == 46 and digits(2026, 20) == [5, 1, 6] and 60 + 1 == 61
