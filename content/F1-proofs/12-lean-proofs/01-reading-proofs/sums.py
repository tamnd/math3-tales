"""The numbers of F1 12.1: fractions near the square 2, the page with 2 and with 4, and squares of small numbers."""
from fractions import Fraction as F
from math import gcd

NEAR = [F(3, 2), F(7, 5), F(17, 12), F(41, 29)]
SQUARES = [(n, n * n) for n in range(1, 11)]
# What each line of the page lies on. 'fr' is a rule of fractions, 'even' the definition of even, 'gap' the missing reason.
LIES_ON = {3: [1, 2], 4: [3, 'fr'], 5: [4, 'even'], 6: [5, 'gap'], 7: [6, 'even'], 8: [4, 7], 9: [8, 'gap'], 10: [2, 6, 9]}


def line_six(m, limit):
    """The numbers a below the limit for which m divides a*a but does not divide a."""
    return [a for a in range(1, limit) if a * a % m == 0 and a % m]


if __name__ == '__main__':
    assert [q * q for q in NEAR] == [F(9, 4), F(49, 25), F(289, 144), F(1681, 841)]
    assert [round(float(q * q), 4) for q in NEAR] == [2.25, 1.96, 2.0069, 1.9988]
    # with whole numbers: a*a and 2*b*b differ by 1 each time
    assert [(q.numerator ** 2, 2 * q.denominator ** 2) for q in NEAR] == [(9, 8), (49, 50), (289, 288), (1681, 1682)]
    # a test and not a proof: no fraction with a denominator below 300 has the square 2
    assert not any(a * a == 2 * b * b for b in range(1, 300) for a in range(b, 2 * b + 1))
    # the page with 4 in place of 2: the fraction 2/1 has the square 4, line 4 and line 5 hold, line 6 does not
    a, b = 2, 1
    assert gcd(a, b) == 1 and a * a == 4 * b * b and a * a % 4 == 0 and a % 4 != 0
    assert line_six(4, 11) == [2, 6, 10]
    # with 2, 3 and 9: tests up to 1000, and small squares
    assert line_six(2, 1000) == [] and line_six(3, 1000) == [] and line_six(9, 11) == [3, 6]
    assert all((s % 2 == 0) == (n % 2 == 0) for n, s in SQUARES)
    assert [n * n % 3 for n in range(1, 11) if n % 3] == [1] * 7
    # question 2: 1*2*3*4+1 = 25 is not prime, and its prime divisor 5 is larger than 4
    assert 1 * 2 * 3 * 4 + 1 == 25 == 5 * 5 and all(25 % d == 1 for d in (2, 3, 4))
    # each line lies only on earlier lines, and only lines 6 and 9 need the missing reason
    assert all(isinstance(x, str) or x < n for n, under in LIES_ON.items() for x in under)
    assert [n for n, under in LIES_ON.items() if 'gap' in under] == [6, 9]
