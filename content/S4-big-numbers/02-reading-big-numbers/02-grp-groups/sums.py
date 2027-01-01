"""The numbers of tale S4 2.2: where the folds lie when one counts from the left and from the right."""
RICE, SECOND, THIRD, HOME = '3040500', '64012', '900800', '2405016'
STRIPS = (HOME, '38125', '506200', '7250018', '14060009', '812040')     # for the grown-up to write


def from_left(digits):
    return [digits[i:i + 3] for i in range(0, len(digits), 3)]


def from_right(digits):
    first = len(digits) % 3
    return ([digits[:first]] if first else []) + [digits[i:i + 3] for i in range(first, len(digits), 3)]


if __name__ == '__main__':
    assert from_left(RICE) == ['304', '050', '0']
    assert from_right(RICE) == ['3', '040', '500']
    assert 3 * 1000000 + 40 * 1000 + 500 == int(RICE)
    assert from_right(SECOND) == ['64', '012'] and from_right(THIRD) == ['900', '800']
    assert from_right(HOME) == ['2', '405', '016'] and 2 * 1000000 + 405 * 1000 + 16 == int(HOME)
    assert [len(from_right(n)[0]) for n in STRIPS] == [1, 2, 3, 1, 2, 3]
    assert from_right('81300') == ['81', '300']
    assert len(from_right('9' * 9)) - 1 == 2                                                    # nine digits, two folds
    assert [n for n in range(1, 13) if from_left('1' * n) == from_right('1' * n)] == [1, 2, 3, 6, 9, 12]
    assert [n for n in range(1, 13) if len(from_right('1' * n)) == 2] == [4, 5, 6]
    print('S4 2.2: the numbers are right')
