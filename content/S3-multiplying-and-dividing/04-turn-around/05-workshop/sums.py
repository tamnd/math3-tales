"""Each number of the workshop of S3 chapter 4."""


def after(tray, clicks):
    """The rows of a tray after so many quarter turns, and the corner of the red dot: 0 top left, 1 top right, 2 bottom right, 3 bottom left."""
    return (tray if clicks % 2 == 0 else tray[::-1]), clicks % 4


if __name__ == '__main__':
    assert after((3, 4), 1) == ((4, 3), 1) and after((3, 4), 2) == ((3, 4), 2) and after((2, 6), 3) == ((6, 2), 3)
    assert after((2, 6), 4) == ((2, 6), 0) and after((4, 4), 1) == ((4, 4), 1)
    assert 3 * 4 == 2 * 6 == 12 and 4 * 4 == 16 and 4 * 6 == 24 and 4 * 7 == 28    # 28 beans are enough for each tray and each card
    cards = '2 × 3, 3 × 2, 2 × 4, 4 × 2, 2 × 5, 5 × 2, 3 × 4, 4 × 3, 3 × 5, 5 × 3, 4 × 5, 5 × 4, 2 × 9, 9 × 2, 4 × 7, 7 × 4'.split(', ')
    pairs = [tuple(map(int, card.split(' × '))) for card in cards]
    assert len(pairs) == len(set(pairs)) == 16 == 4 * 4 and all(p[::-1] in pairs for p in pairs)
    assert all((a * b == c * d) == ({a, b} == {c, d}) for a, b in pairs for c, d in pairs)  # the same number only for twins
    known = {1, 2, 5, 10}
    squares = [(r, c) for r in range(1, 11) for c in range(1, 11)]
    rows = [s for s in squares if s[0] in known]
    yellow = [s for s in squares if known & set(s)]
    assert len(rows) == 40 and len(yellow) == 64 and 64 - 40 == 24 and 100 - 64 == 36 and 20 == 10 * 2
    assert (7, 8) not in yellow and (8, 7) not in yellow                           # the next door
    assert 2 * 6 == 4 * 3 == 12 and 3 * 5 == 15                                    # puzzle 1
    assert 6 * 5 == 5 * 6 and 3 * 8 == 8 * 3 and 2 * 7 == 7 * 2                    # puzzle 3
    assert 6 * 8 == 8 * 6 == 48 and 9 * 4 == 4 * 9 == 36 and 6 * 7 == 42 and 42 + 7 == 7 * 7 == 49
    assert 9 * 2 == 2 * 9 == 18 and 3 * 10 == 30 and 8 * 5 == 5 * 8 == 40 and 5 * 6 == 6 * 5 == 30
    assert 1 * 16 == 2 * 8 == 4 * 4 == 16
