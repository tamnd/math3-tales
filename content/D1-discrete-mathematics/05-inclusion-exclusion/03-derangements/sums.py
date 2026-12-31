"""The numbers of 5.3: orders in which nothing is in its own place."""
from fractions import Fraction
from itertools import permutations
from math import comb, e, factorial


def none_right(n):
    """The number of orders of n things without a thing in its own place, by the rule of 5.2."""
    return sum((-1) ** j * comb(n, j) * factorial(n - j) for j in range(n + 1))


def share(n):
    """1 - 1/1! + 1/2! - ... up to the term with n."""
    return sum(Fraction((-1) ** j, factorial(j)) for j in range(n + 1))


ORDERS = list(permutations(range(1, 5)))
WRONG = [p for p in ORDERS if all(v != i for i, v in enumerate(p, 1))]


def right(p):
    return sum(v == i for i, v in enumerate(p, 1))


if __name__ == '__main__':
    for n in range(1, 9):
        assert none_right(n) == sum(right(p) == 0 for p in permutations(range(1, n + 1)))
    assert [none_right(n) for n in range(1, 11)] == [0, 1, 2, 9, 44, 265, 1854, 14833, 133496, 1334961]
    assert factorial(10) == 3628800 and all(share(n) * factorial(n) == none_right(n) for n in range(1, 40))
    assert len(ORDERS) == 24 and len(WRONG) == 9 and 24 - 24 + 12 - 4 + 1 == 9
    assert [comb(4, j) * factorial(4 - j) for j in range(5)] == [24, 24, 12, 4, 1]
    assert [sum(right(p) == k for p in ORDERS) for k in range(5)] == [9, 8, 6, 0, 1]
    assert [comb(4, k) * none_right(4 - k) for k in range(5)] == [9, 8, 6, 0, 1] and none_right(0) == 1
    # the shares as they are printed
    assert [f'{float(share(n)):.4f}' for n in range(1, 8)] == ['0.0000', '0.5000', '0.3333', '0.3750', '0.3667', '0.3681', '0.3679']
    assert f'{float(share(10)):.4f}' == '0.3679' and f'{float(share(10)):.8f}' == '0.36787946' and f'{1 / e:.8f}' == '0.36787944'
    assert [f'{float(share(n)):.8f}' for n in (4, 6, 8)] == ['0.37500000', '0.36805556', '0.36788194']
    assert factorial(11) == 39916800
    big = share(200)  # ten thousand letters differ from this by less than 1/201!
    assert 0 < share(10) - big < Fraction(1, factorial(11))
    # after three letters every share lies between the last two
    assert all(min(share(n - 2), share(n - 1)) < share(m) < max(share(n - 2), share(n - 1)) for n in range(4, 12) for m in range(n, 20))
    assert f'{e:.5f}' == '2.71828'
    # the ladder from nine letters to ten
    assert all(none_right(n) == n * none_right(n - 1) + (-1) ** n for n in range(1, 30)) and 10 * 133496 + 1 == 1334961
    # the nearest whole number to n!/e, and exactly one letter right out of five
    assert all(round(factorial(n) / e) == none_right(n) for n in range(1, 16)) and f'{120 / e:.2f}' == '44.15'
    assert comb(5, 1) * none_right(4) == 45 == sum(right(p) == 1 for p in permutations(range(1, 6)))
    assert none_right(5) == 5 * 9 - 1 and none_right(6) == 6 * 44 + 1
    print('ok')
