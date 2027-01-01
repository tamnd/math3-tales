"""The numbers of the workshop of S3 Chapter 1. play.js has the same ROUNDS."""
NIGHT = [1, 2, 9]                                                # the hens on the three perches in the morning
ROUNDS = [[2, 4], [1, 5, 3], [0, 4, 2], [4, 0, 1, 3], [7, 1, 4, 4], [3, 5, 6, 2, 4], [0, 10, 0, 0, 0]]
GAME = ((3, 4), (5, 2))                                          # circles and strokes of Alice and of Oliver
NESTS = [4, 4, 3, 4, 4]
CHOICE = dict(A=[2, 2, 3, 1], B=[2, 2, 2, 2], C=[2, 2, 2, 2, 2])
STEP, WHISPERS = 3, 6
WET = ((3, 3, 9), (3, 3, 6), (1, 5, 6), (1, 5, 5), (4, 0, 4), (4, 0, 0))      # the signs are gone
FEET = 5
BASKETS = [0, 5, 0, 0]


def moves(nests):
    """The fewest eggs that must move until each nest has the same number."""
    each, rest = divmod(sum(nests), len(nests))
    assert rest == 0
    return sum(max(n - each, 0) for n in nests)


if __name__ == '__main__':
    assert sum(NIGHT) == 3 * 4 and moves(NIGHT) == 5
    table = [(len(r), sum(r) // len(r), sum(r), moves(r)) for r in ROUNDS]
    assert table == [(2, 3, 6, 1), (3, 3, 9, 2), (3, 2, 6, 2), (4, 2, 8, 3), (4, 4, 16, 3), (5, 4, 20, 3), (5, 2, 10, 8)]
    for each in ROUNDS:                                          # the three short lines of the play have different values
        n, e = len(each), sum(each) // len(each)
        assert len({n * e, n + e, (n + 1) * e}) == 3
    assert GAME[0][0] * GAME[0][1] == 12 > GAME[1][0] * GAME[1][1] == 10
    assert sum(NESTS) + 1 == 5 * 4 == 20
    assert sum(CHOICE['A']) == sum(CHOICE['B']) == 4 * 2 == 8 and sum(CHOICE['C']) == 10
    assert [STEP * i for i in range(1, WHISPERS + 1)] == [3, 6, 9, 12, 15, 18]
    assert FEET * 2 == 10 and sum(BASKETS) == 5
    assert all((a * b == c) != (a + b == c) for a, b, c in WET)
    assert 3 * 3 == 9 and 3 + 3 == 6 and 1 + 5 == 6 and 1 * 5 == 5 and 4 + 0 == 4 and 4 * 0 == 0
    assert 3 * 2 + 2 * 4 == 14
    # the game for two: both throw two dice, so both have the same chance; how often a round is a draw
    ways = [a * b for a in range(1, 7) for b in range(1, 7)]
    wins, draws = sum(p > q for p in ways for q in ways), sum(p == q for p in ways for q in ways)
    assert 2 * wins + draws == 36 * 36 and draws / 36 ** 2 < .08
    print('S3 1.6: the numbers are right')
