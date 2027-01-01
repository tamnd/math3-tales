"""The numbers of the workshop of S4 Chapter 11: fields of chairs under two rugs, a game with four dice digits, a purse slip and eight puzzles."""

TIN, GUESTS, EACH = 250, 58, 4
FIELDS = [(28, 43), (32, 57), (17, 36), (23, 52), (30, 50)]              # rows and chairs in a row, as in play.js
DICE = (3, 4, 5, 2)
LIST = [17, 46, 32]
BOATS, SEATS, PEOPLE = 8, 45, 380
SLIPS = [(29, 31, 899), (403, 6, 258), (52, 18, 963)]


def down(n):
    return n // 10 * 10


def up(n):
    return (n + 9) // 10 * 10


def near(n):
    """To the nearest ten, and a 5 goes up."""
    return (n + 5) // 10 * 10


def rugs(r, c):
    """The small rug, the big one, the best one and the exact number."""
    return down(r) * down(c), up(r) * up(c), near(r) * near(c), r * c


if __name__ == '__main__':
    assert up(GUESTS) * EACH == 240 < TIN and GUESTS * EACH == 232 and TIN - 232 == 18
    assert [rugs(r, c) for r, c in FIELDS] == [(800, 1500, 1200, 1204), (1500, 2400, 1800, 1824), (300, 800, 800, 612), (1000, 1800, 1000, 1196), (1500,) * 4]
    assert all(down(r) >= 10 and up(r) <= 40 and up(c) <= 60 for r, c in FIELDS)
    # the game
    a, b = 10 * DICE[0] + DICE[1], 10 * DICE[2] + DICE[3]
    assert (a, b, a * b) == (34, 52, 1768) and 1768 - 30 * 50 == 268 and 2000 - 1768 == 232 and 30 * 60 - 1768 == 32
    # the slip for the purse
    assert [up(p) for p in LIST] == [20, 50, 40] and sum(map(up, LIST)) == 110 and sum(LIST) == 95
    # the puzzles
    assert 47 * 21 == 987 and 50 * 20 == 1000 and 3612 / 6 == 602 and 600 * 6 == 3600
    assert 49 * 5 == 245 and 490 * 5 == 2450 and 50 * 5 == 250
    assert (BOATS * down(SEATS), BOATS * up(SEATS), BOATS * SEATS, PEOPLE - BOATS * SEATS) == (320, 400, 360, 20)
    assert 5000 + 3000 == 8000 and 4900 + 3200 == 8100 and 4872 + 3195 == 8067 and 28 + 5 == 33 < 100
    assert [x * y for x, y, z in SLIPS] == [899, 2418, 936] and 43 * 6 == 258 and 50 * 20 == 1000 and 400 * 6 == 2400 and 30 * 30 == 900
