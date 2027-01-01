"""4.6 The workshop of Ten in a Roll: the play, the game, the puzzles and the next door."""

KINDS = (1000, 100, 10, 1)                                   # a crate, a tin, a roll, a single
CARDS = (6, 60, 600, 6000, 35, 350, 3500, 35000, 45, 450, 54, 540, 405, 4050, 504, 5040)
FAMILIES = ((6, 60, 600, 6000), (35, 350, 3500, 35000), (45, 450), (54, 540), (405, 4050), (504, 5040))
EVENINGS, MORNING = (210, 21, 201), 2010                     # puzzle 1
SLIPS = ((20, 40, 800), (60, 300, 18000), (50, 60, 300))     # puzzle 3
RIBBONS = (300, 250, 30)                                     # puzzle 5, in centimetres: 3 m, 250 cm, 30 cm
NEXT = 24


def pieces(n):
    assert 0 <= n < 10000
    return tuple(n // k % 10 for k in KINDS)


def same(a, b):
    """Two numbers belong together if the hatch makes one of them from the other."""
    a, b = sorted((a, b))
    return any(a * k == b for k in (10, 100, 1000))


if __name__ == '__main__':
    # the play and its table
    assert (36 * 10, 405 * 10, 270 // 10) == (360, 4050, 27) and divmod(405, 10) == (40, 5)
    assert 405 * 10 // 10 == 405 and 405 // 10 * 10 == 400 and 270 * 10 // 10 == 270 == 270 // 10 * 10
    # the game: each card has a partner, and only its own family
    assert len(set(CARDS)) == 16 and sorted(CARDS) == sorted(n for f in FAMILIES for n in f) and all(len(f) % 2 == 0 for f in FAMILIES)
    for a in CARDS:
        for b in CARDS:
            if a != b:
                assert same(a, b) == any(a in f and b in f for f in FAMILIES)
    assert not same(450, 4050) and 35 * 1000 == 35000
    # the cards
    assert pieces(2304) == (2, 3, 0, 4) and pieces(230) == (0, 2, 3, 0) and 2304 // 10 == 230 and 4 * 9 == 36
    # puzzles
    assert [10 * e for e in EVENINGS] == [2100, 210, 2010] and 10 * EVENINGS[2] == MORNING
    assert 10 * 300 == 3 * 1000 == 3000
    assert [a * b == c for a, b, c in SLIPS] == [True, True, False] and 50 * 60 == 3000
    assert 5 * 10 * 10 * 10 == 5000 and 700 // 10 // 10 == 7
    assert sorted(RIBBONS) == [30, 250, 300]
    assert 100 * 20 == 2000 == 2 * 1000 and 2000 // 100 == 20
    assert 500 - 3 * 100 == 200 == 20 * 10
    assert NEXT == 2 * 10 + 4
    print('4.6 holds')
