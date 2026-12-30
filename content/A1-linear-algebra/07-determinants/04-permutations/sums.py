"""The numbers of A1 7.4."""
from itertools import permutations, product
from math import factorial, prod

ORDERS = list(permutations((1, 2, 3)))
STORE = [[2, 1, 1], [4, 3, 3], [2, 2, 4]]
FAR = [(1, 2, 3, 4), (2, 1, 3, 4), (2, 3, 1, 4), (2, 3, 4, 1), (2, 4, 3, 1), (4, 2, 3, 1)]
SWAPPED = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def wrong(order):
    """The pairs in which the larger number comes first."""
    return [(a, b) for i, a in enumerate(order) for b in order[i + 1:] if a > b]


def sign(order):
    return (-1) ** len(wrong(order))


def term(m, order):
    return prod(m[i][c - 1] for i, c in enumerate(order))


def leibniz(m):
    return sum(sign(p) * term(m, p) for p in permutations(range(1, len(m) + 1)))


def back(order):
    """The same strings, read from the other end."""
    return tuple(order.index(i) + 1 for i in range(1, len(order) + 1))


def diagonals(m):
    """The rule of the diagonals, used for a matrix of any size."""
    n = range(len(m))
    return sum(prod(m[i][(i + s) % len(m)] for i in n) - prod(m[i][(s - i) % len(m)] for i in n) for s in n)


if __name__ == '__main__':
    assert len(ORDERS) == 6 and [len(wrong(p)) for p in ORDERS] == [0, 1, 1, 2, 2, 3] and [sign(p) for p in ORDERS] == [1, -1, -1, 1, 1, -1]
    assert wrong((3, 1, 2)) == [(3, 1), (3, 2)] and wrong((3, 1, 4, 2)) == [(3, 1), (3, 2), (4, 2)]
    # an exchange of neighbours changes the count by one, and any exchange turns the sign
    for p in permutations(range(1, 6)):
        for i in range(5):
            for j in range(i + 1, 5):
                q = list(p)
                q[i], q[j] = q[j], q[i]
                assert sign(q) == -sign(p) and (j > i + 1 or abs(len(wrong(q)) - len(wrong(p))) == 1)
    assert all(sum(a != b for a, b in zip(p, q, strict=True)) == 2 for p, q in zip(FAR, FAR[1:], strict=False)) and len(FAR) - 1 == 2 * 3 - 1
    lists = list(product((1, 2, 3), repeat=3))
    assert len(lists) == 27 and sum(len(set(x)) == 3 for x in lists) == 6
    assert {p: sign(p) * term(STORE, p) for p in ORDERS} == {(1, 2, 3): 24, (1, 3, 2): -12, (2, 1, 3): -16, (2, 3, 1): 6, (3, 1, 2): 8, (3, 2, 1): -6}
    assert leibniz(STORE) == 4 == diagonals(STORE) == leibniz([list(c) for c in zip(*STORE, strict=True)])
    assert back((2, 3, 1)) == (3, 1, 2) and all(len(wrong(back(p))) == len(wrong(p)) for p in permutations(range(1, 6)))
    assert leibniz(SWAPPED) == -1 and diagonals(SWAPPED) == 0 and factorial(4) == 24
    assert leibniz([[2, 5, 7], [0, 3, 8], [0, 0, 4]]) == 24
    # the questions and the notes
    assert wrong((2, 4, 1, 3)) == [(2, 1), (4, 1), (4, 3)] and factorial(4) // 2 == 12
    assert leibniz([[0, 5, 0], [0, 0, 2], [3, 0, 0]]) == 30 and factorial(8) == 40320 and factorial(100) > 10 ** 157
