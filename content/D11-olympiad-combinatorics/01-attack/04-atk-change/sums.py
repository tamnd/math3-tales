"""The numbers of D11 1.4: the game of counting to fifty, and the rows of five lamps."""
from itertools import product

GOAL, MOST = 50, 6
FIRST = [4, 8, 14, 15, 20, 22, 23, 29, 35, 36, 37, 43, 49, 50]  # the first game: Alice says 4, 14, 20, ..., Talbrisk says 8, 15, ...
SECOND = [1, 4, 8, 13, 15, 21, 22, 24, 29, 30, 36, 40, 43, 48, 50]  # the second game: Alice says 1, 8, 15, ...


def good_to_say(goal=GOAL, most=MOST):
    """The numbers that one wants to say: from there the other one cannot win. Found from the end, number by number."""
    good = set()
    for said in range(goal, -1, -1):
        if said == goal or not any(x in good for x in range(said + 1, min(said + most, goal) + 1)):
            good.add(said)
    return sorted(good)


ROWS = list(product((0, 1), repeat=5))  # five lamps, 1 is lit


def touch(row):
    return any(a and b for a, b in zip(row, row[1:], strict=False))


QUIET = [r for r in ROWS if not touch(r)]


def quiet(n):
    return sum(not touch(r) for r in product((0, 1), repeat=n))


if __name__ == '__main__':
    assert good_to_say() == [1, 8, 15, 22, 29, 36, 43, 50]
    for game in (FIRST, SECOND):
        assert all(1 <= b - a <= MOST for a, b in zip([0] + game, game, strict=False)) and game[-1] == 50
    assert FIRST[1::2] == good_to_say()[1:] and SECOND[0::2] == good_to_say() and len(FIRST) == 14
    assert 6 ** 10 == 60_466_176 and [6 ** k for k in (1, 2, 3, 4)] == [6, 36, 216, 1296] and 8 * 6 < 50 <= 9 * 6
    assert len(ROWS) == 32 and len(QUIET) == 13 and sum(map(touch, ROWS)) == 19
    pairs = [sum(r[k] and r[k + 1] for r in ROWS) for k in range(4)]
    assert pairs == [8, 8, 8, 8]  # the sum is 32, which is wrong: many rows are counted more than once
    assert [quiet(n) for n in range(1, 11)] == [2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
    for goal in range(1, 61):  # for each goal and each largest step up to 10
        for most in range(1, 11):
            good = good_to_say(goal, most)
            assert good == [x for x in range(goal + 1) if (goal - x) % (most + 1) == 0]
            assert (0 in good) == (goal % (most + 1) == 0)
    print('ok')
