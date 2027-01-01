"""4.2 Twice through the Hatch: each number of the tale."""

BOATS, ROLLS, SINGLES = 100, 4, 5
BAG = 10 * ROLLS + SINGLES


def hatch(n, times=1):
    for _ in range(times):
        n *= 10
    return n


if __name__ == '__main__':
    assert BAG == 45 and hatch(BAG) == 450 == 4 * 100 + 5 * 10 and hatch(BAG) // BAG == 10
    assert hatch(BAG, 2) == 4500 == 4 * 1000 + 5 * 100 == BOATS * BAG
    assert 10 + 10 == 20 and 20 * BAG == 900 == 2 * hatch(BAG) and BOATS - 20 == 80   # what Oliver expects
    assert hatch(BAG, 3) == 45000 == 45 * 1000 and 4 * 10 + 5 == 45                    # crates of a third time
    for n in range(1000):
        assert hatch(n, 2) == 100 * n and hatch(n, 3) == 1000 * n
    # Now you
    assert hatch(12) == 120 and hatch(12, 2) == 1200 and hatch(30, 2) == 3000
    assert hatch(4, 3) == 4000
    # Think about it
    assert hatch(27, 2) == 2700 and hatch(40, 2) == 4000 != 400 and 3 * 3 == 9 != 3 + 3
    print('4.2 holds')
