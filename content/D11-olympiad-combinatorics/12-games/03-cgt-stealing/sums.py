"""The numbers of D11 12.3: a bar of chocolate. A position is the length of each row, from the lowest row upwards. Row 1, column 1 is bitter."""
from functools import lru_cache
from itertools import product

BAR = (4, 4, 4)


def bite(rest, row, col):
    """Eat the piece in this row and column with all pieces above it and to the right of it."""
    return tuple(n if r < row - 1 else min(n, col - 1) for r, n in enumerate(rest))


def pieces(rest):
    return [(r + 1, c + 1) for r, n in enumerate(rest) for c in range(n)]


@lru_cache(None)
def bad(rest):
    """Bad for the person who has to move. Who finds nothing has won, because the other one ate the bitter piece."""
    return bool(sum(rest)) and not any(bad(bite(rest, *p)) for p in pieces(rest))


def winning(rest):
    return [p for p in pieces(rest) if bad(bite(rest, *p))]


OPEN = winning(BAR)[0]                                  # the one winning first bite
AFTER = bite(BAR, *OPEN)                                # what the champion finds
ANSWER = {p: winning(bite(AFTER, *p)) for p in pieces(AFTER) if p != (1, 1)}
SHAPES = [s for s in product(range(5), repeat=3) if s[0] >= s[1] >= s[2]]
BAD = [s for s in SHAPES if bad(s)]


@lru_cache(None)
def crosses(board, me):
    """Noughts and crosses with best play: 1 if the person who has to move wins, 0 for a draw, -1 if this person loses."""
    lines = [board[3 * i:3 * i + 3] for i in range(3)] + [board[i::3] for i in range(3)] + [board[::4], board[2:7:2]]
    if any(line == (3 - me,) * 3 for line in lines):
        return -1
    free = [i for i, v in enumerate(board) if not v]
    return max((-crosses(board[:i] + (me,) + board[i + 1:], 3 - me) for i in free), default=0)


if __name__ == '__main__':
    # all positions of the bar: 34 with the bitter piece, and seven of them are bad
    assert len(SHAPES) == 35 and BAD == [(1, 0, 0), (2, 1, 0), (2, 2, 1), (3, 1, 1), (3, 2, 0), (4, 2, 2), (4, 3, 0)]
    assert winning(BAR) == [(2, 3)] and AFTER == (4, 2, 2)
    assert ANSWER == {(1, 2): [(2, 1)], (1, 3): [(3, 2)], (1, 4): [(2, 2), (3, 1)], (2, 1): [(1, 2)], (2, 2): [(1, 4)], (3, 1): [(1, 4)], (3, 2): [(1, 3)]}
    # Oliver's game: he eats six pieces, and the champion makes the two arms equal
    assert bite(BAR, 2, 2) == (4, 1, 1) and (1, 4) in winning((4, 1, 1)) and bite((4, 1, 1), 1, 4) == (3, 1, 1) and bad((3, 1, 1))
    # the square bar
    assert all(winning((n,) * n) == [(2, 2)] for n in range(2, 8)) and bite((3, 3, 3), 2, 2) == (3, 1, 1)
    # the smallest bite of this bar loses, and the answer is the winning first bite
    assert bite(BAR, 3, 4) == (4, 4, 3) and winning((4, 4, 3)) == [(2, 3)]
    for r, c in pieces(BAR):
        assert bite(bite(BAR, 3, 4), r, c) == bite(BAR, r, c) or (r, c) == (3, 4)
    # bars with three rows, and with two rows
    assert [winning((n,) * 3) for n in range(3, 8)] == [[(2, 2)], [(2, 3)], [(3, 4)], [(2, 4)], [(3, 5)]]
    assert all(winning((n, n)) == [(2, n)] for n in range(1, 30)) and all(bad((a, b)) == (a == b + 1) for a in range(25) for b in range(a + 1))
    assert all(winning((n,)) == [(1, 2)] for n in range(2, 30)) and bad((1,))
    # noughts and crosses: a draw, and 5,478 positions
    assert crosses((0,) * 9, 1) == 0 and crosses.cache_info().currsize == 5478
    print('12.3 ok')
