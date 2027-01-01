"""The numbers of tale S4 2.3: what one hears and what one writes, with three drawers of three compartments."""
DRAWERS = ('  5', '   ', '207')                         # the cards of the first number, a space is an empty compartment
SECOND = ('  6', ' 7 ', '  9')
FIRST_TRY, SECOND_TRY, RIGHT, NEXT = 5207, 50207, 5000207, 6070009
HOME = {'four million and thirty': 4000030, 'seven million, five thousand': 7005000, 'twenty million, six hundred thousand and one': 20600001}


def written(drawers):
    """An empty compartment gives a 0, but nothing is written in front of the first digit."""
    return int(''.join(drawers).lstrip().replace(' ', '0'))


if __name__ == '__main__':
    assert written(DRAWERS) == RIGHT == 5 * 1000000 + 207 and written(SECOND) == NEXT == 6 * 1000000 + 70 * 1000 + 9
    assert int('5' + '207') == FIRST_TRY and int('5' + '0' + '207') == SECOND_TRY
    assert len(str(RIGHT)) == 1 + 3 + 3
    assert list(HOME.values()) == [4 * 10 ** 6 + 30, 7 * 10 ** 6 + 5 * 10 ** 3, 20 * 10 ** 6 + 600 * 10 ** 3 + 1]
    assert int('05000207') == RIGHT                     # a 0 in front changes nothing
    print('S4 2.3: the numbers are right')
