"""Each number of S3 10.5. In en.md the number of squares comes first, in vi.md the eggs of one square."""


def squares(eggs, each):
    return eggs / each


if __name__ == '__main__':
    last, this = 80, 45
    assert 8 * 10 == 10 * 8 == last and 9 * 5 == 5 * 9 == this and 16 * 5 == 5 * 16 == last
    assert squares(last, 10) == 8 and squares(this, 10) == 4.5 and 4 * 10 + 5 == this
    assert squares(last, 5) == 16 and squares(this, 5) == 9
    assert 9 * 10 == 10 * 9 == 90 > last > this                   # what Mina reads, and why she is wrong
    assert squares(last, 10) < squares(this, 5) and last > this   # two scales turn the order round
    assert 3 * 5 == 5 * 3 == 15 and 4 * 5 == 5 * 4 == 20 and 2 * 10 == 10 * 2 == 20
    assert 6 * 5 == 5 * 6 == 30
    assert 12 * 5 == 5 * 12 == 60 and 7 * 10 == 10 * 7 == 70 and 60 < 70
    assert squares(last, 80) == 1 and .5 < squares(this, 80) < .6 # one square for 80 eggs: 45 is a bit more than half of it
