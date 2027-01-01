"""The numbers of The Hasty Machine. figs.py asserts what each machine shows after each key."""

if __name__ == '__main__':
    assert 2 + 3 * 4 == 14 and (2 + 3) * 4 == 20
    assert 5 + 3 * 4 == 17 == 3 * 4 + 5 and (5 + 3) * 4 == 32
    assert sum((14, 20, 17, 12, 24, 16, 17)) == 120
    assert 4 + 2 * 5 == 14 == 2 * 5 + 4 and (4 + 2) * 5 == 30
    assert 20 - 3 * 4 == 20 - 12 == 8
    assert (6 + 4) * 5 == 50 and 6 + 4 * 5 == 26 == 4 * 5 + 6 and 10 * 2 - 3 == 17
