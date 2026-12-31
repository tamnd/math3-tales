"""The numbers of D1 12.1: five people, five jobs, four guards, a ring of five and the dancers."""
from itertools import combinations
from math import factorial

KNOWS = {'baker': ['lamps', 'soup'], 'smith': ['lamps', 'flags'], 'fiddler': ['soup', 'chairs', 'gate'], 'gardener': ['lamps'], 'sailor': ['lamps', 'flags']}
PEOPLE, JOBS = list(KNOWS), ['lamps', 'soup', 'flags', 'chairs', 'gate']
LINES = [(p, j) for p in PEOPLE for j in KNOWS[p]]
ALICE = [('baker', 'soup'), ('smith', 'flags'), ('fiddler', 'chairs'), ('gardener', 'lamps')]
GUARDS = ['baker', 'fiddler', 'lamps', 'flags']
CHAIN = [('gardener', 'lamps'), ('baker', 'lamps'), ('baker', 'soup')]
RING = [(i, (i + 1) % 5) for i in range(5)]


def is_matching(lines):
    ends = [e for line in lines for e in line]
    return len(ends) == len(set(ends))


def matchings(lines):
    return [m for k in range(len(lines) + 1) for m in combinations(lines, k) if is_matching(m)]


def pairs(lines):
    return max(len(m) for m in matchings(lines))


def guards(lines):
    dots = sorted({e for line in lines for e in line}, key=str)
    return next(k for k in range(len(dots) + 1) if any(all(set(c) & set(line) for line in lines) for c in combinations(dots, k)))


def greedy(lines):
    """Take each line in its order, if both ends are free."""
    m = []
    for line in lines:
        if is_matching([*m, line]):
            m.append(line)
    return m


def stuck(lines):
    """The sizes of all matchings to which no line can be added."""
    return {len(m) for m in matchings(lines) if not any(is_matching([*m, line]) for line in lines if line not in m)}


def perfect(n):
    """The number of ways to put n dancers into pairs, if everybody dances with everybody."""
    lines = list(combinations(range(n), 2))
    return sum(is_matching(m) for m in combinations(lines, n // 2))


OLIVER = greedy(LINES)

if __name__ == '__main__':
    assert len(LINES) == 10
    assert OLIVER == [('baker', 'lamps'), ('smith', 'flags'), ('fiddler', 'soup')] and len(OLIVER) == 3
    assert all({'lamps', 'flags'} >= set(KNOWS[p]) for p in ('gardener', 'sailor'))  # the two who find each hand taken
    assert is_matching(ALICE) and set(ALICE) <= set(LINES) and len(ALICE) == 4
    assert pairs(LINES) == 4 == guards(LINES) == len(GUARDS)
    assert all(set(GUARDS) & set(line) for line in LINES)
    assert all(len(set(GUARDS) & set(line)) == 1 for line in ALICE)  # each pair has one guard of its own
    assert stuck(LINES) == {3, 4} and min(stuck(LINES)) * 2 >= pairs(LINES)
    assert stuck(CHAIN) == {1, 2}
    assert (6 * 1 + 1, 6 * 2 + 1) == (7, 13) and 2 * 6 < 13  # question 3: six chains and one line beside them
    assert (pairs(RING), guards(RING)) == (2, 3)
    assert factorial(5) == 120 and factorial(10) == 3628800
    assert [perfect(n) for n in (2, 4, 6)] == [1, 3, 15] == [1, 3 * 1, 5 * 3 * 1] and 7 * 5 * 3 == 105
    # pairs are never more than guards: all graphs on five dots
    every = list(combinations(range(5), 2))
    for k in range(1, 7):
        for lines in combinations(every, k):
            assert pairs(lines) <= guards(lines) <= 2 * pairs(lines)
    print('ok')
