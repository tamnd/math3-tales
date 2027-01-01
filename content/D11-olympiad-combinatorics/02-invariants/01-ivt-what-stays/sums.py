"""The numbers of D11 2.1: wipe two numbers, write their difference, until one is left."""
from functools import cache
from math import prod

START = tuple(range(1, 11))


def play(pairs, board=START):
    """All boards of a game. pairs are the numbers that one wipes, move after move."""
    boards = [tuple(board)]
    for a, b in pairs:
        now = list(boards[-1])
        now.remove(a)
        now.remove(b)
        boards.append(tuple(now) + (abs(a - b),))
    return boards


# three games of Oliver: neighbours, numbers that are five apart, and one long chain that takes 1, 2, 3 and so on to 9
TRY1 = [(10, 9), (8, 7), (6, 5), (4, 3), (2, 1), (1, 1), (1, 1), (0, 0), (1, 0)]
TRY2 = [(10, 5), (9, 4), (8, 3), (7, 2), (6, 1), (5, 5), (5, 5), (0, 0), (5, 0)]
TRY3 = [(10, 1), (9, 2), (7, 3), (4, 4), (0, 5), (5, 6), (1, 7), (6, 8), (2, 9)]
SUMS1 = [sum(b) for b in play(TRY1)]
KINDS = [(10, 4), (9, 5), (8, 3)]  # both even, both odd, one of each


def recipe(t):
    """The way to an odd last number t: keep 1 and t + 1, and make a couple of each two neighbours among the other eight."""
    rest = [n for n in range(2, 11) if n != t + 1]
    return [(rest[i + 1], rest[i]) for i in range(0, 8, 2)]


@cache
def ends(board):
    """All numbers that can be the last one."""
    if len(board) == 1:
        return frozenset(board)
    out = set()
    for i in range(len(board)):
        for j in range(i):
            if (i and board[i] == board[i - 1] and i - 1 != j) or (j and board[j] == board[j - 1]):
                continue
            rest = board[:j] + board[j + 1:i] + board[i + 1:]
            out |= ends(tuple(sorted(rest + (board[i] - board[j],))))
    return frozenset(out)


if __name__ == '__main__':
    assert sum(START) == 55
    for game, last in ((TRY1, 1), (TRY2, 5), (TRY3, 7)):
        boards = play(game)
        assert len(game) == 9 and boards[-1] == (last,)
        assert all(sum(b) % 2 == 1 for b in boards)
    assert SUMS1 == [55, 37, 23, 13, 7, 5, 3, 1, 1, 1]
    assert [(a + b, a - b, 2 * b) for a, b in KINDS] == [(14, 6, 8), (14, 4, 10), (11, 5, 6)]
    for a in range(60):
        for b in range(a + 1):
            assert a + b - (a - b) == 2 * b
    # the number of games: choose two out of ten, two out of nine and so on
    games = prod(k * (k - 1) // 2 for k in range(2, 11))
    assert games == 2571912000 and 4880 < games / (60 * 24 * 365.25) < 4900
    # the other half: each odd number comes, and by this one recipe
    for t in (1, 3, 5, 7, 9):
        pairs = recipe(t)
        assert all(a - b == 1 for a, b in pairs)
        assert play(pairs + [(1, 1), (1, 1), (0, 0), (t + 1, 1), (0, t)])[-1] == (t,)
    assert recipe(9) == [(3, 2), (5, 4), (7, 6), (9, 8)]
    # all games, for all boards from 1 to n
    for n in range(1, 11):
        want = {t for t in range(n + 1) if t % 2 == n * (n + 1) // 2 % 2}
        got = set(ends(tuple(range(1, n + 1))))
        if n in (8, 10):
            print(n, sorted(got))
        assert got <= want
    assert ends(START) == {1, 3, 5, 7, 9} and ends(tuple(range(1, 9))) == {0, 2, 4, 6, 8}
    assert ends((1, 2, 3)) == {0, 2} and ends((1, 2, 3, 4)) == {0, 2, 4} and ends((2, 5, 9)) == {2, 6}
    print('ok')
