"""The numbers of N1 13.1. A machine with four windows: each number and each result is rounded to four digits. All sums are exact decimals."""
from decimal import ROUND_HALF_EVEN, Context, Decimal

FOUR = Context(prec=4, rounding=ROUND_HALF_EVEN)
D = Decimal


def show(x):
    """The number in the windows: the nearest one with four digits."""
    return FOUR.plus(D(x))


EIGHT, NINE = D(62384), D(62357)   # buckets in the pool at eight and at nine
LEAK = EIGHT - NINE
DEPTH = D('2.3')                   # metres of water in the pit, which then holds DEPTH**3 cubic metres
RATE = 3 * DEPTH**2                # the derivative of x**3 at 2.3
STEPS = [D('0.1'), D('0.01'), D('0.001'), D('0.0001')]


def quotient(h):
    """What the machine shows on the way: the later content, the difference, the difference divided by h."""
    later = show((DEPTH + h)**3)
    gap = show(later - show(DEPTH**3))
    return later, gap, show(gap / h)


def bounds(h):
    """The method error and the largest rounding error for the step h: two contents, each wrong by at most 0.005."""
    h = float(h)
    return 6.9 * h + h * h, 0.01 / h


if __name__ == '__main__':
    assert LEAK == 27 and show(EIGHT) == 62380 and show(NINE) == 62360 and show(show(EIGHT) - show(NINE)) == 20
    assert EIGHT - show(EIGHT) == 4 and show(NINE) - NINE == 3
    # the table of the windows
    assert show('1.23456') == D('1.235') and show('62.384') == D('62.38') and show('0.000712349') == D('0.0007123')
    assert abs(show('1.23456') - D('1.23456')) == D('0.00044') and abs(show('62.384') - D('62.384')) == D('0.004')
    assert abs(show('0.000712349') - D('0.000712349')) == D('0.000000049')
    # at most one part in 2,000: half a step of a number that is at least 1,000 steps long
    for k in range(10000, 100000, 7):
        assert abs(show(k) - k) <= 5 and abs(show(k) - k) * 2000 <= k
    # a hundred threes, one after the other, and all at once
    total = show(EIGHT)
    for _ in range(100):
        total = show(total + 3)
    small = D(0)
    for _ in range(100):
        small = show(small + 3)
    assert total == 62380 and small == 300 and show(show(EIGHT) + small) == 62680
    # the pit
    assert RATE == D('15.87') and DEPTH**3 == D('12.167') and show(DEPTH**3) == D('12.17')
    want = [('13.82', '1.65', '16.5'), ('12.33', '0.16', '16'), ('12.18', '0.01', '10'), ('12.17', '0', '0')]
    for h, row in zip(STEPS, want, strict=False):
        assert quotient(h) == tuple(map(D, row))
        exact = ((DEPTH + h)**3 - DEPTH**3) / h
        assert exact == RATE + D('6.9') * h + h * h
        assert abs(float(quotient(h)[2] - RATE)) <= sum(bounds(h)) + 0.006
    # with the step 0.01 both contents are rounded up, by 0.0036 and 0.003: this goes away in the difference
    ups = show((DEPTH + STEPS[1])**3) - (DEPTH + STEPS[1])**3, show(DEPTH**3) - DEPTH**3
    assert ups[1] == D('0.003') and D('0.0036') < ups[0] < D('0.0037')
    assert (DEPTH + STEPS[0])**3 == D('13.824') and (DEPTH + STEPS[0])**3 - DEPTH**3 == D('1.657')
    # between 1 and 10 the marks are 0.001 apart
    assert show('9.9994') == D('9.999') and show('1.0005001') == D('1.001')
    assert ((DEPTH + STEPS[0])**3 - DEPTH**3) / STEPS[0] == D('16.57')
    assert show(3 * DEPTH**2 + 3 * DEPTH * STEPS[3] + STEPS[3]**2) == D('15.87')
    # one third, three times
    third = show(D(1) / 3)
    assert third == D('0.3333') and show(show(third + third) + third) == D('0.9999')
    # an ordinary computer
    assert 0.1 + 0.2 != 0.3 and abs(0.1 + 0.2 - 0.3) < 1e-16
    # a bucket every two minutes and thirteen seconds
    assert round(3600 / 27) == 133
