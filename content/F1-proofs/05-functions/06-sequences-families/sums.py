"""The sums of F1 5.6: the rail to the harbour, two rows of signs, lost things by day, and all ways to hang coats."""
from itertools import permutations, product

STEP = 20  # centimetres from hook to hook
LAST, MEANT = 700, 40
LOST = {'Monday': {'glove'}, 'Tuesday': set(), 'Wednesday': {'umbrella', 'key'}, 'Thursday': {'glove'}, 'Friday': {'hat'}}


def place(n):
    """The place of hook n, in centimetres from the wall."""
    return STEP * n


def first(n):
    return 'coat' if n % 2 else 'umbrella'


def second(n):
    return 'umbrella' if n % 2 else 'coat'


def ways(coats, hooks):
    """All ways to hang the coats, each as the list of hooks."""
    return list(product(range(1, hooks + 1), repeat=coats))


def fibonacci(n):
    row = [0, 1]
    while len(row) <= n:
        row.append(row[-1] + row[-2])
    return row[n]


if __name__ == '__main__':
    assert place(LAST) == 14000 and place(MEANT) == 800 and [place(n) for n in range(1, 6)] == [20, 40, 60, 80, 100]
    assert {first(n) for n in range(1, 50)} == {second(n) for n in range(1, 50)} and first(1) != second(1)
    assert [(-1) ** n for n in range(4)] == [1, -1, 1, -1]
    assert set().union(*LOST.values()) == {'glove', 'umbrella', 'key', 'hat'}
    assert [fibonacci(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    for coats, hooks in product(range(5), range(1, 5)):
        assert len(ways(coats, hooks)) == hooks ** coats
    assert len(ways(3, 2)) == 8 and len(ways(2, 3)) == 9 and len(ways(0, 2)) == 1 and len(ways(3, 5)) == 125
    assert sum(len(set(w)) == 3 for w in ways(3, 5)) == len(list(permutations(range(5), 3))) == 60 == 5 * 4 * 3
    assert 10 ** 4 == 10000 and 10 * 9 * 8 * 7 == 5040 and [n * n - n for n in range(5)] == [0, 0, 2, 6, 12]
    assert 639 + 2001 == 2640
    print('F1 5.6: the sums are right')
