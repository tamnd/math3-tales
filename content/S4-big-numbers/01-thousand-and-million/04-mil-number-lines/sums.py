"""Each number of S4 1.4."""

if __name__ == '__main__':
    spaces, half = 10, 2                                                            # the peg is at three spaces and a half, that is seven halves
    table = [(top, top // spaces, 7 * (top // spaces) // half) for top in (100, 1000, 10000, 100000, 1000000)]
    assert table == [(100, 10, 35), (1000, 100, 350), (10000, 1000, 3500), (100000, 10000, 35000), (1000000, 100000, 350000)]
    assert 9400 + 1000 == 10400 and 9400 + 100 == 9500 and 10400 > 10000
    assert 10000 < 10400 < 11000 and 100000 // spaces == 10000                       # with the card 100 000 the peg is just above the first knot
    assert (10000 - 9400) / 1000 == .6                         # a little more than half a space up to the last knot
    assert 700 // 100 == 7 and 250 / 100 == 2.5 and 2.5 * 10000 == 25000             # at home
    assert 6 * 10000 == 60000
    assert [7400 + 1000 * k for k in range(1, 5)] == [8400, 9400, 10400, 11400]
    assert 1000 // 5 == 200 and 2 * 200 == 400
    assert 5 * 100 + 8 * 10 + 6 == 586                                              # the quipu
