"""The numbers of D1 1.5: a table of baskets and tools, teams of four, and the nails in all handfuls."""
from itertools import chain, combinations

# baskets 1 to 4 in the rows; hammer, saw, file, pliers, drill in the columns
TABLE = [[1, 1, 1, 0, 0], [1, 0, 1, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 1]]
ASLEEP = (2, 1)                 # the mark that the tall clerk did not see: the saw in basket 3
MISSED = (0, 2)                 # in the picture of two mistakes the broad clerk misses this one: the file in basket 1
WORKERS, CREW, EACH = 10, 4, 6


def rows(t):
    return [sum(r) for r in t]


def columns(t):
    return [sum(c) for c in zip(*t, strict=True)]


def without(t, mark):
    return [[v if (i, j) != mark else 0 for j, v in enumerate(r)] for i, r in enumerate(t)]


def plan():
    """Fifteen different teams of four, with each of the ten workers in six of them."""
    turn = lambda base, k: tuple(sorted((b + k) % WORKERS for b in base))
    return [turn((0, 1, 3, 6), k) for k in range(10)] + [turn((0, 2, 5, 7), k) for k in range(5)]


def handfuls(n):
    return list(chain.from_iterable(combinations(range(1, n + 1), k) for k in range(n + 1)))


if __name__ == '__main__':
    assert rows(TABLE) == [3, 2, 4, 2] and columns(TABLE) == [4, 2, 3, 1, 1] and sum(rows(TABLE)) == sum(columns(TABLE)) == 11
    assert columns(without(TABLE, ASLEEP)) == [4, 1, 3, 1, 1] and sum(columns(without(TABLE, ASLEEP))) == 10
    assert rows(without(TABLE, MISSED)) == [2, 2, 4, 2] and sum(rows(without(TABLE, MISSED))) == 10
    teams = plan()
    assert len(set(teams)) == 15 == WORKERS * EACH / CREW and all(len(set(t)) == CREW for t in teams)
    assert all(sum(w in t for t in teams) == EACH for w in range(WORKERS))
    # the rows of the table with 2, 4 and 6 teams for each worker can be done, 3 and 5 cannot
    assert all(sum(w in t for t in teams[:10]) == 4 for w in range(10)) and all(sum(w in t for t in teams[10:]) == 2 for w in range(10))
    assert [10 * k % 4 for k in (2, 3, 4, 5, 6)] == [0, 2, 0, 2, 0]
    # nails in all handfuls
    three = handfuls(3)
    assert [len(h) for h in three] == [0, 1, 1, 1, 2, 2, 2, 3] and sum(map(len, three)) == 12 == 3 * 4
    ten = handfuls(10)
    assert all(sum(k in h for h in ten) == 512 for k in range(1, 11)) and sum(map(len, ten)) == 5120 == 10 * 512 and 5120 / 1024 == 5
    # questions
    divisors = [[d for d in range(1, 7) if n % d == 0] for n in range(1, 7)]
    assert [len(d) for d in divisors] == [1, 2, 2, 3, 2, 4] and [sum(d in x for x in divisors) for d in range(1, 7)] == [6, 3, 2, 1, 1, 1]
    assert sum(map(len, divisors)) == 14
    assert 30 * 2 / 12 == 5 and 30 * 3 % 12 == 6
    assert sum(len(h) for h in handfuls(4)) == 32 == 4 * 8 and len(handfuls(4)) == 16
