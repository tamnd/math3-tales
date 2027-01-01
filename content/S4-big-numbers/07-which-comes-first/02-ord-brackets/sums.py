"""The numbers of Two Hands on a Note."""


def work(parts):
    """The value of a line without brackets: first each times, then each plus."""
    parts = list(parts)
    for sign in '×+':
        while sign in parts:
            i = parts.index(sign)
            a, b = parts[i - 1], parts[i + 1]
            parts[i - 1:i + 2] = [a * b if sign == '×' else a + b]
    return parts[0]


def line(a, b):
    """The value of 2 + 3 × 4 + 1 with hands before the number a and after the number b."""
    parts = [2, '+', 3, '×', 4, '+', 1]
    return work([*parts[:2 * a], work(parts[2 * a:2 * b + 1]), *parts[2 * b + 1:]])


if __name__ == '__main__':
    assert 2 * 6 + 4 == 12 + 4 == 16 and 2 * (6 + 4) == 2 * 10 == 20
    found = {(a, b): line(a, b) for a in range(4) for b in range(a, 4)}
    assert set(found.values()) == {15, 17, 21} and 2 + 3 * 4 + 1 == 15
    assert [p for p, v in found.items() if v == 21] == [(0, 1)] and [p for p, v in found.items() if v == 17] == [(2, 3)]
    assert 3 * 2 + 4 == 10 and 3 * (2 + 4) == 18
    assert 3 * 5 + 2 == 17 and 3 * (5 + 2) == 21 and 21 - 17 == 2 * 2
