"""S4 10.5: every number of the tale, calculated again in the small unit."""


def two(small):
    """So many grams, millilitres or metres as (large unit, small unit)."""
    return divmod(small, 1000)


if __name__ == '__main__':
    assert 600 + 800 == 1400 and 6 + 8 == 14 == 10 + 4 and 2 * 5 * 100 == 1000
    assert two(1600 + 800) == (2, 400)
    assert 4 < 6 <= 4 + 10 and 14 - 6 == 8
    assert two(2400 - 600) == (1, 800) and 1800 + 600 == 2400
    assert two(1800 + 700) == (2, 500) and two(800 + 700) == (1, 500)
    assert two(500 + 750) == (1, 250)
    assert two(2 * 1000 - 650) == (1, 350) and 1000 - 650 == 350
    assert two(850 + 150) == (1, 0)
    assert (60, 60 * 60) == (60, 3600)                                              # shekels in a mina and in a talent
