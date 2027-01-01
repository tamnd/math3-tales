"""The numbers of the tale "The Clock with Five Hours": clocks as fields, inverses, the characteristic, the sign at the end of an ISBN."""
from fractions import Fraction
from math import sqrt

CLOCKS = range(2, 13)
BOOK = (0, 8, 4, 9, 3, 9, 6, 4, 0)   # the first nine digits of 0-8493-9640-9


def turns(hours, gear, count):
    """Where the hand stands after 1, 2, ... turns of the crank."""
    return [gear * k % hours for k in range(1, count + 1)]


def inverse(hours, gear):
    """The least number of turns that brings the hand to 1, or None."""
    return next((k for k in range(1, hours) if gear * k % hours == 1), None)


def is_field(hours):
    return all(inverse(hours, a) for a in range(1, hours))


def witness(hours):
    """Two hours that are not 0 and whose product is 0, or None."""
    return next(((a, b) for a in range(2, hours) for b in range(a, hours) if a * b == hours), None)


def sign(digits, hours=11):
    return sum(k * d for k, d in enumerate(digits, 1)) % hours


if __name__ == '__main__':
    assert turns(5, 2, 6) == [2, 4, 1, 3, 0, 2] and turns(6, 2, 6) == [2, 4, 0, 2, 4, 0]
    assert [2 * x % 5 for x in range(5)] == [0, 2, 4, 1, 3] and [2 * x % 6 for x in range(6)] == [0, 2, 4, 0, 2, 4]
    assert [inverse(5, a) for a in range(1, 5)] == [1, 3, 2, 4]
    assert 3 * 3 % 5 == 4 and 2 * 4 % 5 == 3 and [x for x in range(5) if (2 * x + 1) % 5 == 4] == [4]
    assert [n for n in CLOCKS if is_field(n)] == [2, 3, 5, 7, 11] == [n for n in CLOCKS if all(n % d for d in range(2, n))]
    assert all((witness(n) is None) == is_field(n) for n in CLOCKS)
    assert [witness(n) for n in (4, 6, 8, 9, 10, 12)] == [(2, 2), (2, 3), (2, 4), (3, 3), (2, 5), (2, 6)]
    assert turns(9, 3, 4) == [3, 6, 0, 3] and turns(7, 3, 5) == [3, 6, 2, 5, 1] and -2 % 7 == 5 and 3 * 5 == 2 * 7 + 1
    assert all(sorted(a * k % p for k in range(p)) == list(range(p)) for p in (5, 7, 11, 13) for a in range(1, p))
    assert turns(6, 5, 5) == [5, 4, 3, 2, 1] and [a for a in range(1, 6) if inverse(6, a)] == [1, 5]
    assert sum(k * d for k, d in enumerate(BOOK, 1)) == 207 == 18 * 11 + 9 and sign(BOOK) == 9
    for hours, blind in ((11, 0), (10, 1)):      # how many wrong digits the last sign does not see
        missed = sum(1 for k in range(9) for d in range(10) if d != BOOK[k] and sign(BOOK[:k] + (d,) + BOOK[k + 1:], hours) == sign(BOOK, hours))
        assert (missed > 0) == bool(blind)
    assert abs(1 / (1 + sqrt(2)) - (sqrt(2) - 1)) < 1e-12 and Fraction(2) * Fraction(1, 2) == 1
    for hours, blind in ((11, 0), (10, 1)):      # an exchange changes the sum by the difference of the places times that of the digits
        assert any(d * e % hours == 0 for d in range(1, 10) for e in range(1, 10)) == bool(blind)
    # the questions at the end
    assert 13 == 3 * 4 + 1 and 4 * 10 % 13 == 1 and [x for x in range(13) if 4 * x % 13 == 7] == [5]
    assert [a for a in range(1, 10) if inverse(10, a)] == [1, 3, 7, 9] and 3 * 7 % 10 == 1 and 9 * 9 % 10 == 1
    print('ok')
