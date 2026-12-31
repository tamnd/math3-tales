"""The numbers of 5.6: a thousand letters, five faults, and what the unfinished sum is worth."""
from fractions import Fraction
from itertools import accumulate
from math import comb, factorial, prod

BY_NUMBER = [610, 240, 100, 35, 12, 3]  # letters with 0, 1, 2, 3, 4, 5 faults
S = [sum(n * comb(m, j) for m, n in enumerate(BY_NUMBER)) for j in range(1, 6)]
PARTIAL = list(accumulate((-1) ** j * v for j, v in enumerate(S)))
DAMAGED = sum(BY_NUMBER[1:])


def counted(m, t):
    """How often a letter with m faults is counted after t steps."""
    return sum((-1) ** (j + 1) * comb(m, j) for j in range(1, t + 1))


def unlucky(n, m, steps):
    """The sums after each step if n letters have m faults each."""
    return [n * counted(m, t) for t in range(1, steps + 1)]


if __name__ == '__main__':
    assert sum(BY_NUMBER) == 1000 and DAMAGED == 390
    assert S == [608, 307, 113, 27, 3] and PARTIAL == [608, 301, 414, 387, 390]
    assert [comb(5, j) for j in range(1, 6)] == [5, 10, 10, 5, 1] and 5 + 10 + 10 == 25 and 25 + 5 + 1 == 31
    # the clock: one question a minute from half past five
    assert 30 + 5 == 35 and 35 + 10 == 45 and 45 + 10 == 55 and 30 + 31 == 61
    # one letter: too often or too seldom by a number of the row above, and the side is known
    for m in range(1, 30):
        for t in range(1, 30):
            assert counted(m, t) - 1 == (-1) ** (t + 1) * comb(m - 1, t)
    table = [[counted(m, t) for t in range(1, 6)] for m in range(1, 6)]
    assert table == [[1, 1, 1, 1, 1], [2, 1, 1, 1, 1], [3, 0, 1, 1, 1], [4, -2, 2, 1, 1], [5, -5, 5, 0, 1]]
    assert [comb(4, j) for j in range(5)] == [1, 4, 6, 4, 1] and [comb(3, j) for j in range(4)] == [1, 3, 3, 1]
    assert [1, 1 - 4, 1 - 4 + 6, 1 - 4 + 6 - 4, 1 - 4 + 6 - 4 + 1] == [1, -3, 3, -1, 0]
    # the errors, from the letters themselves
    assert [p - DAMAGED for p in PARTIAL] == [218, -89, 24, -3, 0]
    assert [sum(n * comb(m - 1, t) for m, n in enumerate(BY_NUMBER) if m) for t in range(1, 6)] == [218, 89, 24, 3, 0]
    assert 12 * 1 + 3 * 4 == 24 and 35 * 1 + 12 * 3 + 3 * 6 == 89
    assert 500 >= 414 > 400 and 301 > 300 and 500 - 390 == 110 and 600 < 608 < 700 and 414 - 27 == 387
    assert sum(BY_NUMBER[4:]) == 15 and comb(3, 2) == 3 == 1 - counted(4, 2) and [counted(4, t) - 1 for t in range(1, 5)] == [3, -3, 1, 0]
    # ten letters with five faults each: nearer is not promised
    assert unlucky(10, 5, 5) == [50, -50, 50, 0, 10]
    # the share of 5.3, first with two and three parts, then with four and five
    share = [sum(Fraction((-1) ** j, factorial(j)) for j in range(t + 1)) for t in range(7)]
    assert share[2] == Fraction(1, 2) and share[3] == Fraction(1, 3) and share[4] == Fraction(3, 8) and share[5] == Fraction(11, 30)
    assert float(share[4]) == .375 and f'{float(share[5]):.4f}' == '0.3667'
    # twenty-three birthdays
    same = 1 - prod(Fraction(365 - i, 365) for i in range(23))
    assert comb(23, 2) == 253 and f'{253 / 365:.2f}' == '0.69' and f'{float(same):.2f}' == '0.51'
    # the second question
    assert 100 - 45 + 8 == 63
    print('ok')
