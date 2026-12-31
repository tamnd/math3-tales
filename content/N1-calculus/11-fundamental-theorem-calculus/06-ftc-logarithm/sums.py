"""The numbers of tale 11.6: the field under 1/x, boards and cloth for the three heirs, products and sums, doublings, the place e."""
import os
import sys
from fractions import Fraction as F
from math import e, log

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import area

HEIRS = ((1, 2), (2, 4), (4, 8))


def sums(a, b, n):
    """Boards and cloth under and over 1/x from a to b with n strips."""
    h = F(b - a, n)
    boards = sum(h / (a + k * h + h) for k in range(n))
    return boards, boards + h * (F(1, a) - F(1, b))


def land(x):
    """The land from 1 to x, by a sum of thin strips."""
    return area(lambda t: 1 / t, 1, x, 20000)


if __name__ == '__main__':
    for n in (1, 10, 100):
        assert sums(1, 2, n) == sums(2, 4, n) == sums(4, 8, n)
    print([[round(float(x), 4) for x in sums(1, 2, n)] for n in (1, 10, 100, 1000)])
    assert sums(1, 2, 1) == (F(1, 2), 1)
    assert [[round(float(x), 3) for x in sums(1, 2, n)] for n in (10, 100)] == [[.669, .719], [.691, .696]]
    assert [round(float(x), 4) for x in sums(1, 2, 1000)] == [.6929, .6934]
    values = {x: round(land(x), 3) for x in (2, 3, 4, 5, 6, 8, 12)}
    print(values)
    assert values == {2: .693, 3: 1.099, 4: 1.386, 5: 1.609, 6: 1.792, 8: 2.079, 12: 2.485}
    assert all(abs(land(x) - log(x)) < 1e-6 for x in values)
    assert round(land(6) - land(2), 3) == values[3] and round(land(.5), 3) == -.693
    # doublings
    assert 2**15 == 32768 and round(14 * log(2), 2) == 9.70 and round(15 * log(2), 2) == 10.40 and round(10 * log(2), 2) == 6.93
    assert 144 * log(2) < 100 < 145 * log(2)
    print(round(70000 / 32768, 1), 'mm, if a step is 70 cm')
    # e: two is too little, three is too much
    assert sums(1, 2, 1)[1] == 1 and round(float(sums(1, 3, 8)[0]), 3) == 1.02 and abs(land(e) - 1) < 1e-6
    # 1/x^2 never reaches 1
    assert abs(area(lambda t: 1 / t**2, 1, 8) - 7 / 8) < 1e-5
    # the questions
    assert round(log(10), 3) == 2.303 and round(log(25), 3) == 3.219 and abs(land(12) - land(3) - land(4)) < 1e-6
    for x in (1.1, 2, 7):
        assert 1 - 1 / x < land(x) < x - 1
    print('ok')
