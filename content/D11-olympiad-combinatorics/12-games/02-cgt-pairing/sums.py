"""The numbers of D11 12.2: equal coins on a round table. A coin has the radius 1, and a place is the middle of a coin."""
from functools import lru_cache
from math import cos, hypot, pi, sin

SAUCER = 3.0                                   # the saucer is as wide as three coins
TABLE = 5.4                                    # the table of the large picture
FOOT = 1.3                                     # the foot of the candlestick


def ring(n, far, turn=90):
    return [(far * cos(2 * pi * k / n + turn * pi / 180), far * sin(2 * pi * k / n + turn * pi / 180)) for k in range(n)]


SEVEN = [(0, 0)] + ring(6, 2, 0)
FOUR = ring(4, 1.75, 45)
THREE = ring(3, 1.5)


def gap(a, b):
    return hypot(a[0] - b[0], a[1] - b[1])


def legal(coins, size, foot=0):
    """All coins lie on the table, do not overlap each other and do not overlap the foot in the middle."""
    eps = 1e-9
    return (all(hypot(*c) <= size - 1 + eps for c in coins) and all(gap(a, b) >= 2 - eps for i, a in enumerate(coins) for b in coins[:i])
            and (not foot or all(hypot(*c) >= 1 + foot - eps for c in coins)))


def worst(coins, size, steps=240, foot=0):
    """The largest distance from a possible place to the nearest coin, on a fine net. Below 2 there is no room for one more coin."""
    far = size - 1
    rings = [far * i / steps for i in range(steps + 1) if not foot or far * i / steps >= 1 + foot]
    return max(min(gap((r * cos(2 * pi * k / 720), r * sin(2 * pi * k / 720)), c) for c in coins) for r in rings for k in range(720))


def opposite(c):
    return (-c[0], -c[1])


# the game of the large picture: the coins of the second player. The first player has the middle and each place opposite
GUEST = [(2.1, -3.2), (-2.0, 1.1), (-1.6, -1.5), (-4.1, 0.6), (0.3, 4.3), (3.5, 2.6), (0.3, -2.3)]
CANDLE = [(2.7, 3.0), (-2.9, 0.1), (1.5, -2.5), (0.6, 4.2), (3.7, -2.2), (4.1, 1.5), (-0.8, -2.2)]


def whole(moves, first=((0, 0),)):
    coins = list(first)
    for c in moves:
        coins += [c, opposite(c)]
    return coins


@lru_cache(None)
def loses(rows, cols, free):
    """Dominoes on a board: does the person who has to move lose? free is a number whose bits are the free squares."""
    return not any(loses(rows, cols, free & ~d) for d in dominoes(rows, cols) if free & d == d)


@lru_cache(None)
def dominoes(rows, cols):
    bit = lambda r, c: 1 << (r * cols + c)
    lying = tuple(bit(r, c) | bit(r, c + 1) for r in range(rows) for c in range(cols - 1))
    return lying + tuple(bit(r, c) | bit(r + 1, c) for r in range(rows - 1) for c in range(cols))


def board(rows, cols):
    return (1 << rows * cols) - 1


def turned(rows, cols, d):
    return sum(1 << (rows * cols - 1 - k) for k in range(rows * cols) if d >> k & 1)


def copying_works(rows, cols, free, seen=None):
    """From a board that looks the same after half a turn: is the answer opposite free after every move?"""
    seen = set() if seen is None else seen
    if free in seen:
        return True
    seen.add(free)
    for d in dominoes(rows, cols):
        if free & d == d:
            e = turned(rows, cols, d)
            if d & e or free & e != e or not copying_works(rows, cols, free & ~(d | e), seen):
                return False
    return True


MIDDLE = 1 << 7 | 1 << 12                      # the two middle squares of a board with 4 rows and 5 columns

if __name__ == '__main__':
    # three full saucers with 7, 4 and 3 coins
    for coins, n in ((SEVEN, 7), (FOUR, 4), (THREE, 3)):
        assert len(coins) == n and legal(coins, SAUCER) and worst(coins, SAUCER) < 1.9999
    # two opposite coins never fill it: at the edge, in the middle between them, there is room
    assert all(hypot(2, d / 10) >= 2 for d in range(10, 21))
    # the large picture and the picture with the candle: both tables are full at the end
    assert legal(whole(GUEST), TABLE) and len(whole(GUEST)) == 15 and worst(whole(GUEST), TABLE) < 1.9
    assert legal(whole(CANDLE, ()), TABLE, FOOT) and len(whole(CANDLE, ())) == 14 and worst(whole(CANDLE, ()), TABLE, foot=FOOT) < 1.9
    # two coins that lie opposite overlap exactly if each of them covers the middle
    for k in range(1, 400):
        c = (k / 100, 0)
        assert (gap(c, opposite(c)) < 2) == (hypot(*c) < 1)
    # a table twenty coins wide has 400 times the area of a coin
    assert 20 ** 2 == 400
    # dominoes: every game on small boards, then the plan of copying on larger ones
    for rows, cols in ((2, 2), (2, 4), (4, 4), (2, 6)):
        assert loses(rows, cols, board(rows, cols)) and copying_works(rows, cols, board(rows, cols))
    for rows, cols in ((2, 3), (1, 4), (2, 5), (3, 4)):
        assert not loses(rows, cols, board(rows, cols))
    assert MIDDLE in dominoes(4, 5) and turned(4, 5, MIDDLE) == MIDDLE and copying_works(4, 5, board(4, 5) & ~MIDDLE)
    # two odd sides: copying says nothing, and the winner changes from board to board
    assert loses(3, 3, board(3, 3)) and not loses(3, 5, board(3, 5)) and loses(1, 5, board(1, 5)) and not loses(1, 7, board(1, 7))
    print('12.2 ok')
