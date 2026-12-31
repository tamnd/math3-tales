"""The street, the locked doors, the equations and the sugar of F1 tale 2.1."""
from fractions import Fraction as F

DOORS = list(range(1, 13))
LOCKED = [2, 5, 6, 9, 11]                                  # Monday at noon
SUGAR = [(3, 5), (3, 8), (5, 8)]                           # (who owes, who is owed)


def truth(p, domain):
    """The truth set: the elements of the domain that make a true statement."""
    return [x for x in domain if p(x)]


def locked(x):
    return x in LOCKED


def high(x):
    return x > 8


def owes(x, y):
    return (x, y) in SUGAR


if __name__ == '__main__':
    assert truth(locked, DOORS) == LOCKED and len(DOORS) - len(LOCKED) == 7
    assert truth(high, DOORS) == [9, 10, 11, 12]
    assert truth(lambda x: locked(x) and high(x), DOORS) == [9, 11]
    assert truth(lambda x: locked(x) or high(x), DOORS) == [2, 5, 6, 9, 10, 11, 12]
    assert truth(lambda x: not locked(x), DOORS) == [1, 3, 4, 7, 8, 10, 12]
    assert [(locked(x), high(x)) for x in (1, 2, 9, 10)] == [(False, False), (True, False), (True, True), (False, True)]
    # the two equations on three domains; the proof for the endless ones stands in the tale
    whole = range(-50, 51)
    parts = {F(a, b) for a in range(-60, 61) for b in range(1, 13)}
    assert [truth(lambda x: 2 * x == 1, d) for d in (DOORS, whole, parts)] == [[], [], [F(1, 2)]]
    assert [sorted(truth(lambda x: x * x == 4, d)) for d in (DOORS, whole, parts)] == [[2], [-2, 2], [-2, 2]]
    # two holes
    assert truth(lambda y: owes(8, y), DOORS) == []         # the lady behind door 8 owes nothing to anybody
    assert owes(3, 8) and not owes(8, 3) and not owes(5, 5)
    assert truth(lambda y: owes(3, y), DOORS) == [5, 8] and truth(lambda x: owes(x, 8), DOORS) == [3, 5]
    assert len(DOORS) ** 2 == 144 and 12 + 19 == 31
    print('ok')
