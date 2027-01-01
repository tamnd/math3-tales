"""4.1 Still Nine Things on the Table: each number of the tale."""

KINDS = (1000, 100, 10, 1)                                   # a crate, a tin, a roll, a single


def pieces(n):
    """A number below 10 000 as crates, tins, rolls and singles."""
    assert 0 <= n < 10000
    return tuple(n // k % 10 for k in KINDS)


def night(things):
    """Each piece becomes the next bigger one. A crate would need a name of its own, so the evening has none."""
    crates, tins, rolls, singles = things
    assert crates == 0
    return tins, rolls, singles, 0


def worth(things):
    return sum(k * n for k, n in zip(KINDS, things, strict=True))


FIRST, SECOND, ALICE = 36, 407, 4700
CARDS = 9                                                    # of each kind, for the whole chapter

if __name__ == '__main__':
    for n in range(1000):                                    # the rule is true for each evening without a crate
        assert worth(night(pieces(n))) == 10 * n and sum(night(pieces(n))) == sum(pieces(n))
    assert pieces(FIRST) == (0, 0, 3, 6) and sum(pieces(FIRST)) == 9
    assert night(pieces(FIRST)) == (0, 3, 6, 0) and worth((0, 3, 6, 0)) == 360 == 3 * 100 + 6 * 10
    assert pieces(SECOND) == (0, 4, 0, 7) and night(pieces(SECOND)) == (4, 0, 7, 0)
    assert SECOND * 10 == 4070 != ALICE and ALICE == worth((4, 7, 0, 0))
    assert worth((0, 7, 0, 0)) == 700 and worth((0, 0, 7, 0)) == 70
    # Now you: the three evenings with cards. The evening and the morning lie there together, and there are 9 cards of a kind (6 are enough today)
    for n, morning in ((23, 230), (204, 2040), (150, 1500)):
        assert n * 10 == morning and max(a + b for a, b in zip(pieces(n), pieces(morning), strict=True)) <= 6 < CARDS
    assert CARDS * len(KINDS) == 36
    # Think about it
    assert pieces(52) == (0, 0, 5, 2) and night(pieces(52)) == (0, 5, 2, 0) and 52 * 10 == 520
    assert pieces(90) == (0, 0, 9, 0) and night(pieces(90)) == (0, 9, 0, 0) and 90 * 10 == 900
    assert [n for n in range(1000) if 10 * n == n] == [0]
    # For the grown-up and the history notes
    assert 36 + 0 == 36
    assert 2 + 7 + 6 == 15 and 276 * 10 == 2760 and sum(pieces(2760)) == 15
    print('4.1 holds')
