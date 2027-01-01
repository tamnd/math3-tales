"""The numbers of D11 3.1: a board of nine flaps, six bells and the total of the whole board."""
from itertools import product
from random import Random

START = (2, 3, -1, -1, 6, -6, 5, 2, -6)
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]  # rows 1 to 3, then columns 1 to 3
PULLS = [1, 4, 0, 2, 3]  # Oliver: row 2, column 2, row 1, row 3, column 1
OTHER = [1, 5, 4]        # the way to the other silent board: row 2, column 3, column 2


def line_sum(board, i):
    return sum(board[j] for j in LINES[i])


def ringing(board):
    return [i for i in range(6) if line_sum(board, i) < 0]


def pull(board, i):
    return tuple(-v if j in LINES[i] else v for j, v in enumerate(board))


def run(board, pulls):
    boards = [board]
    for i in pulls:
        boards.append(pull(boards[-1], i))
    return boards


RUN = run(START, PULLS)
TOTALS = [sum(b) for b in RUN]
BELLS = [len(ringing(b)) for b in RUN]
MINUS = [sum(v < 0 for v in b) for b in RUN]
CEILING = sum(map(abs, START))


def ends(board):
    """All silent boards that one can reach, with the numbers of pulls that lead there."""
    found, todo = {}, [(board, 0)]
    while todo:
        b, n = todo.pop()
        loud = ringing(b)
        if not loud:
            found.setdefault(b, set()).add(n)
        todo += [(pull(b, i), n + 1) for i in loud]
    return found


if __name__ == '__main__':
    assert [line_sum(START, i) for i in range(6)] == [4, -1, 1, 6, 11, -13]
    for b, i in zip(RUN, PULLS, strict=False):
        assert i in ringing(b)
        assert sum(pull(b, i)) == sum(b) + 2 * -line_sum(b, i)
    assert [line_sum(b, i) for b, i in zip(RUN, PULLS, strict=False)] == [-1, -1, -2, -3, -6]
    assert TOTALS == [4, 6, 8, 12, 18, 30] and BELLS == [2, 2, 3, 1, 1, 0] and MINUS == [4, 3, 4, 3, 2, 1]
    assert RUN[1] == (2, 3, -1, 1, -6, 6, 5, 2, -6) and [line_sum(RUN[1], i) for i in (3, 4, 5)] == [8, -1, -1]
    assert RUN[-1] == (2, 3, 1, -1, 6, 6, 5, 2, 6) and not ringing(RUN[-1])
    assert [line_sum(RUN[-1], i) for i in range(6)] == [6, 11, 13, 6, 11, 13]
    assert CEILING == 32 and (CEILING - TOTALS[0]) // 2 == 14
    # one pull would have been enough, and another way ends on another board
    assert pull(START, 5) == RUN[-1]
    last = run(START, OTHER)
    assert all(i in ringing(b) for b, i in zip(last, OTHER, strict=False))
    assert last[-1] == (2, -3, 1, 1, 6, -6, 5, -2, 6) and sum(last[-1]) == 10
    assert [line_sum(last[-1], i) for i in range(6)] == [0, 1, 9, 8, 1, 1]
    assert ends(START) == {RUN[-1]: {1, 3, 5}, last[-1]: {3}}
    # the levers without a lock: the total goes down and up again
    assert sum(pull(RUN[-1], 0)) == 18 and pull(pull(RUN[-1], 0), 0) == RUN[-1]
    # puzzle 1: a board of two rows and two columns
    small = (-1, 2, 3, -5)
    assert sum(small) == -1 and sum(small[2:]) == -2 and small[1] + small[3] == -3
    # each choice of signs of this board, and boards with random numbers: each way ends within the bound
    assert 2 ** 9 == 512
    for signs in product((1, -1), repeat=9):
        b = tuple(s * abs(v) for s, v in zip(signs, START, strict=True))
        for silent, ways in ends(b).items():
            assert not ringing(silent) and max(ways) <= (CEILING - sum(b)) // 2
    rnd = Random(1)
    for _ in range(3000):
        b, n = tuple(rnd.randint(-9, 9) for _ in range(9)), 0
        room = (sum(map(abs, b)) - sum(b)) // 2
        while loud := ringing(b):
            c = pull(b, rnd.choice(loud))
            assert sum(c) >= sum(b) + 2
            b, n = c, n + 1
        assert n <= room
