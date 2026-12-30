"""The numbers of A1 6.6: curves in a cloakroom and their tickets."""
from itertools import product

FIRST, SECOND = (2, 3, 5), (1, 0, 4)  # the tickets of 2 + 3x + 5x^2 and of 1 + 4x^2
BELL = [[1, 3], [2, 1]]  # the gate of tale 6.4
DUMB = [[1, 1], [2, 2]]  # the gate at the window of tale 6.3
KNOTS = [(1, 2, 0), (0, 1, 1), (1, 3, 1)]  # 1 + 2x, x + x^2, 1 + 3x + x^2


def value(ticket, x):
    return sum(c * x ** k for k, c in enumerate(ticket))


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def cubed(ticket):
    """The clever ticket of Oliver: the last number is cubed."""
    return (*ticket[:-1], ticket[-1] ** 3)


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


if __name__ == '__main__':
    total = add(FIRST, SECOND)
    assert total == (3, 3, 9) and all(value(total, x) == value(FIRST, x) + value(SECOND, x) for x in range(-5, 6))
    assert cubed(FIRST) == (2, 3, 125) and cubed(SECOND) == (1, 0, 64) and cubed(total) == (3, 3, 729)
    assert add(cubed(FIRST), cubed(SECOND)) == (3, 3, 189) and 5.7 ** 3 < 189 < 5.8 ** 3
    # short tickets (first and last number only): two curves get the same one
    assert (FIRST[0], FIRST[2]) == (2, 5)
    assert add(KNOTS[0], KNOTS[1]) == KNOTS[2]
    # the leaning plane z = x + y: each arrow is longer than its ticket, unless x + y = 0
    assert all(add((*u, sum(u)), (*v, sum(v))) == (*add(u, v), sum(u) + sum(v)) for u in ((1, 2), (3, -1)) for v in ((0, 4), (-2, 2)))
    assert 1 ** 2 + 2 ** 2 + 3 ** 2 > 1 ** 2 + 2 ** 2
    # the way back of the gate of tale 6.4: (a, b) goes to ((3b - a) / 5, (2a - b) / 5)
    for a, b in product(range(-6, 7), repeat=2):
        x, y = (3 * b - a) / 5, (2 * a - b) / 5
        assert all(abs(p - q) < 1e-9 for p, q in zip(use(BELL, (x, y)), (a, b), strict=True))
    assert use(DUMB, (1, -1)) == (0, 0) and all(v[1] == 2 * v[0] for v in (use(DUMB, w) for w in product(range(-4, 5), repeat=2)))
    # think about it
    assert use([[1, 1], [1, -1]], (3, 2)) == (5, 1)
    print('A1 6.6: all sums are right')
