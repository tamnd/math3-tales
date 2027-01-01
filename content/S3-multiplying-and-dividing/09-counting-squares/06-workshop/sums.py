"""The sums of the workshop of S3 chapter 9: the four forms, the puzzles, and the game with two dice, played by the program."""
from random import Random


def block(r, c, rows, columns):
    return {(a, b) for a in range(r, r + rows) for b in range(c, c + columns)}


def alone(random):
    """One player fills 10 rows of 10 and stops after three crosses. It returns the number of throws and the covered squares."""
    used, crosses, throws = set(), 0, 0
    while crosses < 3:
        a, b = random.randint(1, 6), random.randint(1, 6)
        throws += 1
        places = [block(r, c, *size) for size in {(a, b), (b, a)} for r in range(1, 12 - size[0]) for c in range(1, 12 - size[1])]
        places = [p for p in places if not p & used]
        if places:
            used |= random.choice(places[:6])          # like a child: somewhere near the top
        else:
            crosses += 1
    return throws, len(used)


if __name__ == '__main__':
    assert (3 * 5, 2 * 9, 5 * 3, 4 * 6) == (15, 18, 15, 24)                         # the four forms of the play
    assert 5 * 3 + 0 == 15 and 2 * 6 + 2 * 3 == 18 and 1 + 2 + 3 + 4 + 5 == 15 and 2 + 3 * 6 + 4 == 24
    games = [alone(Random(k)) for k in range(400)]
    throws = [n for n, _ in games]
    assert 3 <= min(throws) and max(throws) < 60                                    # each game ends
    assert 8 <= sum(throws) / 400 <= 16, sum(throws) / 400                          # "about a dozen throws for each of you"
    assert all(n <= 100 for _, n in games)
    assert 24 + 30 + 6 == 60 and 60 + 3 * 6 == 78                                   # the picture of the game
    assert 2 * 4 == 8                                                               # eight people on the newspaper
    assert 3 * 8 == 24 == 4 * 6 and 5 * 5 == 25                                     # puzzle 1
    assert 7 * 9 == 63                                                              # puzzle 2
    assert 2 * 3 == 6 and 2 * 1 == 2                                                # puzzle 3: a stamp of 2 cm by 3 cm, a door of 2 m by 1 m
    assert 2 * 2 + 2 * 6 + 2 * 2 == 20 == 6 * 6 - 4 * 4                             # puzzle 4
    assert 6 * 2 + 2 * 6 == 24                                                      # the wrong way, with the middle twice
    assert 5 * 7 - 3 * 3 == 26 == 7 + 7 + 3 * 2 + 3 * 2                             # puzzle 5
    boxes = lambda n: [(a, n // a) for a in range(1, n + 1) if n % a == 0 and a <= n // a]
    assert boxes(12) == [(1, 12), (2, 6), (3, 4)] and boxes(7) == [(1, 7)]          # puzzles 6 and 7
    assert 4 * 9 == 36 == 6 * 6                                                     # puzzle 8
