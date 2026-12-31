"""The numbers of D1 4.6: the promises for 10 to a million, the last pigeons, the digits of pi, and who sees the sunrise."""
from fractions import Fraction
from math import ceil

LAST = (40, 7, 500, 1, 88, 312, 9, 61, 230)     # the last pigeon of each hole, if each hole had one
THREE = {'turn': lambda n: (n - 1) % 9 + 1, 'odd': lambda n: 2 if n % 2 else 5, 'nine': lambda n: min(n, 9)}


def pi_digits(n):
    """The first n decimal places of pi, by the formula of Machin with whole numbers."""
    one = 10 ** (n + 10)

    def arc(x):
        term = total = one // x
        k, sign = 3, -1
        while term:
            term //= x * x
            total += sign * (term // k)
            k, sign = k + 2, -sign
        return total
    return str(4 * (4 * arc(5) - arc(239)) // 10 ** 10)[1:]


DIGITS = pi_digits(1000)
COUNT = [DIGITS.count(str(d)) for d in range(10)]


def sunrise(row):
    """The places in a finite row of those with nobody taller behind them."""
    return [k for k, x in enumerate(row) if all(y <= x for y in row[k + 1:])]


if __name__ == '__main__':
    assert [ceil(Fraction(n, 9)) for n in (10, 100, 1000, 10 ** 6)] == [2, 12, 112, 111112]
    assert max(LAST) == 500 and LAST.index(500) == 2 and len(LAST) == 9
    assert {THREE['turn'](n) for n in range(100, 109)} == set(range(1, 10)) and {THREE['odd'](n) for n in range(1, 99)} == {2, 5}
    assert [THREE['nine'](n) for n in range(1, 12)] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9]
    assert DIGITS.startswith('14159265358979') and DIGITS.endswith('01989') and sum(COUNT) == 1000
    assert COUNT[7] == 95 and COUNT == [93, 116, 103, 102, 93, 97, 94, 95, 101, 106]
    assert Fraction(12, 100) + Fraction(7, 900) == Fraction(23, 180)
    row = [9, 7, 5, *(Fraction(k, k + 1) for k in range(1, 60))]
    assert sunrise(row) == [0, 1, 2, len(row) - 1]      # the end of a finite row always sees it; in the endless one nobody after 5 does
    assert sunrise([2, 1] * 20)[:-1] == list(range(0, 40, 2))
    turn = [(-1) ** n * Fraction(1, n) for n in range(1, 40)]
    assert [n + 1 for n in sunrise(turn)][:4] == [2, 4, 6, 8]
    print('ok', COUNT)
