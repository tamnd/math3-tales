"""The numbers of tale S4 2.4: 25 with the sign for ten thousand, the crates and the helpers, and one strip folded in two ways."""
WAN, PER_CRATE, PER_HELPER = 10000, 500, 10
FANS, WRONG = 25 * WAN, 25 * 1000
RICE, HOME = '3040500', '1526300'


def crates(fans):
    assert fans % PER_CRATE == 0
    return fans // PER_CRATE


def helpers(fans):
    assert crates(fans) % PER_HELPER == 0
    return crates(fans) // PER_HELPER


def by(digits, size):
    first = len(digits) % size
    return ([digits[:first]] if first else []) + [digits[i:i + size] for i in range(first, len(digits), size)]


if __name__ == '__main__':
    assert FANS == 250000 and crates(FANS) == 500 and helpers(FANS) == 50
    assert WRONG == 25000 and crates(WRONG) == 50 and helpers(WRONG) == 5
    assert FANS - helpers(FANS) == 249950 and by('249950', 4) == ['24', '9950']
    assert by(RICE, 4) == ['304', '0500'] and by(RICE, 3) == ['3', '040', '500']
    assert 304 * WAN + 500 == int(RICE) == 3040500
    assert by(HOME, 3) == ['1', '526', '300'] and by(HOME, 4) == ['152', '6300'] and 152 * WAN + 6300 == int(HOME)
    assert 7 * WAN == 70000 and 100 * WAN == 1000000 and 4 * WAN > 30000
    assert helpers(8 * WAN) == 16 and crates(8 * WAN) == 160
    print('S4 2.4: the numbers are right')
