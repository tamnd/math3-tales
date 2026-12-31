"""The lists of F1 5.1: which list gives each coat exactly one hook, and which rule gives each number exactly one value."""
from math import isqrt

COATS = ['red', 'grey', 'fur', 'green', 'brown']
HOOKS = [1, 2, 3, 4, 5, 6]
FIRST = {('red', 1), ('grey', 1), ('fur', 3), ('fur', 4), ('brown', 6)}   # the first list, as pairs (coat, hook)
LAST = {('red', 1), ('grey', 1), ('fur', 3), ('green', 5), ('brown', 6)}   # the repaired list
MONTHS = 12


def answers(pairs, inputs=COATS):
    """How many hooks the list names for each coat."""
    return [sum(a == x for a, _ in pairs) for x in inputs]


def is_function(pairs, inputs=COATS, outputs=HOOKS):
    return answers(pairs, inputs) == [1] * len(inputs) and all(b in outputs for _, b in pairs)


def spread(pairs):
    """The range: the hooks that are used."""
    return sorted({b for _, b in pairs})


if __name__ == '__main__':
    assert answers(FIRST) == [1, 1, 2, 0, 1] and not is_function(FIRST)
    assert answers(LAST) == [1, 1, 1, 1, 1] and is_function(LAST)
    assert spread(LAST) == [1, 3, 5, 6] and sorted(set(HOOKS) - set(spread(LAST))) == [2, 4]
    # three rules that fail, each at one input
    assert 2 - 5 == -3 and all(n - 5 >= 0 for n in range(5, 1000)) and all(n - 5 < 0 for n in range(5))
    assert [y for y in range(-10, 11) if y * y == 4] == [-2, 2]
    assert all(len({n * n}) == 1 and n * n >= 0 for n in range(1000))
    # two recipes, one function
    assert [(n + 1) ** 2 for n in range(4)] == [n * n + 2 * n + 1 for n in range(4)] == [1, 4, 9, 16]
    assert all((n + 1) ** 2 == n * n + 2 * n + 1 for n in range(-1000, 1000))
    # a rule that agrees three times and then does not
    assert [n * (n - 1) * (n - 2) for n in range(4)] == [0, 0, 0, 6]
    # the circle and the vertical line
    assert 3 ** 2 + 4 ** 2 == 3 ** 2 + (-4) ** 2 == 25 and isqrt(25 - 9) == 4
    # think about it: months and days, in a year that is not a leap year
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    assert len(days) == MONTHS and set(days) == {28, 30, 31} and sum(d == 28 for d in days) == 1
    print('F1 5.1: the sums are right')
