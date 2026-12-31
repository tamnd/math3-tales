"""The numbers of D1 2.1: signals with three of six flags, the times in the table, and the next line of the book."""
from itertools import permutations, product
from math import factorial, perm

FLAGS = (1, 2, 3, 4, 5, 6)  # red, blue, yellow, white, black, striped
MAYOR, COW = (1, 2, 3), (3, 2, 1)
SIGNALS = list(permutations(FLAGS, 3))  # already in dictionary order
SMALL = list(permutations((1, 2, 3, 4)))
FALLING = [perm(6, k) for k in range(8)]  # k = 0 to 7
MINUTES = {n: factorial(n) for n in (3, 6, 8, 10)}  # one signal each minute
START = (2, 4, 3, 1)


def next_line(line):
    """The next line in dictionary order, or None after the last one. It returns the steps too: place, partner, swapped, new line."""
    a = list(line)
    i = next((i for i in range(len(a) - 2, -1, -1) if a[i] < a[i + 1]), None)
    if i is None:
        return None
    j = max(j for j in range(i + 1, len(a)) if a[j] > a[i])
    a[i], a[j] = a[j], a[i]
    swapped = tuple(a)
    return i, j, swapped, tuple(a[:i + 1] + a[:i:-1])


def book(first):
    lines = [first]
    while step := next_line(lines[-1]):
        lines.append(step[3])
    return lines


if __name__ == '__main__':
    assert len(SIGNALS) == 6 * 5 * 4 == 120
    assert len(list(product(FLAGS, repeat=3))) == 6 ** 3 == 216 and 216 - 120 == 96
    assert len(set(permutations((1, 2, 3)))) == 6
    assert FALLING == [1, 6, 30, 120, 360, 720, 720, 0]
    assert all(len(list(permutations(FLAGS, k))) == FALLING[k] for k in range(8))
    assert all(perm(n, k) == factorial(n) // factorial(n - k) for n in range(9) for k in range(n + 1))
    assert MINUTES == {3: 6, 6: 720, 8: 40320, 10: 3628800}
    assert 720 / 60 == 12 and 40320 / 60 / 24 == 28 and 3628800 / 60 / 24 == 2520 and 6.9 < 2520 / 365 < 7
    assert SIGNALS == sorted(SIGNALS) and SIGNALS.index(MAYOR) + 1 == 1 and SIGNALS.index(COW) + 1 == 45 == 2 * 20 + 4 + 1
    for n in range(1, 8):  # the rule goes through all lines, in order, and leaves none out
        assert book(tuple(range(1, n + 1))) == sorted(permutations(range(1, n + 1)))
    assert len(book((1, 2, 3, 4))) == 24 and book((1, 2, 3, 4))[-1] == (4, 3, 2, 1)
    assert next_line(START) == (0, 2, (3, 4, 2, 1), (3, 1, 2, 4))
    assert next_line((1, 4, 3, 2))[3] == (2, 1, 3, 4)
    assert next_line((1, 2, 4, 3)) == (1, 3, (1, 3, 4, 2), (1, 3, 2, 4))  # a stop in the middle
    for signal, after in zip(SIGNALS, [*SIGNALS[1:], None], strict=True):  # the big book: the drawer stands behind, falling
        step = next_line(signal + tuple(sorted(set(FLAGS) - set(signal), reverse=True)))
        assert (step and step[3][:3]) == after
    assert next_line((3, 2, 1, 6, 5, 4))[3] == (3, 2, 4, 1, 5, 6) and next_line((6, 5, 4, 3, 2, 1)) is None
    assert perm(10, 3) == 720 and factorial(7) == 5040 and factorial(12) == 479001600
    assert 75 < factorial(12) / 720 / 24 / 365 < 76  # 720 changes in an hour, day and night
    print('ok')
