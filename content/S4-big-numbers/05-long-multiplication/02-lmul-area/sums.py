"""Each number of S4 5.2."""


def parts(a, b):
    """The partial products of two numbers, each one cut into its places."""
    places = lambda n: [int(d) * 10 ** i for i, d in reversed(list(enumerate(reversed(str(n))))) if d != '0']     # noqa: E731
    return [x * y for y in places(b) for x in places(a)]


if __name__ == '__main__':
    assert parts(24, 15) == [200, 40, 100, 20] and sum(parts(24, 15)) == 360 == 24 * 15
    assert 200 + 40 == 240 and 240 + 100 == 340 and 340 + 20 == 360
    assert 20 * 10 + 4 * 5 == 220 and 40 + 100 == 140 == 360 - 220
    assert (20 + 10) + (4 + 5) == 24 + 15 == 39                                    # why Alice trusts her way: it is right for adding
    assert parts(13, 12) == [100, 30, 20, 6] and sum(parts(13, 12)) == 156 == 13 * 12
    pieces = [x * y for y in (10, 5) for x in (10, 10, 4)]                          # question 2
    assert len(pieces) == 6 and sum(pieces) == 360 and pieces == [100, 100, 40, 50, 50, 20]
    assert parts(20, 15) == [200, 100] and 20 * 15 == 300                          # question 3
