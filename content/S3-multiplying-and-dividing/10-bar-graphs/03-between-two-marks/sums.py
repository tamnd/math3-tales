"""Each number of S3 10.3."""
from fractions import Fraction


def halfway(mark, step):
    """The number in the middle between a mark of the scale and the next one."""
    return mark + Fraction(step, 2)


if __name__ == '__main__':
    assert halfway(30, 10) == 35 and halfway(6, 2) == 7 and halfway(50, 10) == 55 and halfway(10, 10) == 15
    alice = [30 + n for n in range(1, 3)]
    assert alice == [31, 32] and 30 + 2 * 5 == 40                 # two of her steps reach the 40, and she calls it 32
    assert 3 * 10 + 5 == 35 and 35 - 31 == 4
    assert halfway(30, 10) - 30 == 5 and halfway(6, 2) - 6 == 1   # the same place, and not the same number of eggs
    assert 6 + 5 == 11 and 11 > 8                                 # with 5 more the geese would be higher than their own bar
    assert halfway(10, 5).denominator == 2                        # steps of five: the middle is no whole number, so no count of eggs
