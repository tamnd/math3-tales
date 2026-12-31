"""Every number of N1 16.4 that a reader can check: the race of x^100 against the first tap, and the same race in the mirror."""
from decimal import Decimal, getcontext
from math import e, exp, factorial, log, log10

MINUTES = (2, 10, 100, 500, 720, 1000)


def digits(x):
    """How many digits stand before the decimal point: in x^100 and in e^x."""
    return int(100 * log10(x) + 1e-9) + 1, int(x * log10(e)) + 1


def meet(a, b, f):
    """The place between a and b where f changes its sign."""
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if (f(a) < 0) == (f(m) < 0) else (a, m)
    return a


FIRST = meet(1, 2, lambda x: x - 100 * log(x))
LAST = meet(200, 2000, lambda x: x - 100 * log(x))
CUBE = meet(1, 3, lambda x: x - 3 * log(x)), meet(3, 9, lambda x: x - 3 * log(x))

if __name__ == '__main__':
    getcontext().prec = 500
    assert [digits(x) for x in MINUTES] == [(31, 1), (101, 5), (201, 44), (270, 218), (286, 313), (301, 435)]
    assert all(digits(x) == (len(str(x**100)), len(str(int(Decimal(x).exp())))) for x in MINUTES)
    print('they meet at', FIRST, LAST, CUBE)
    assert round(FIRST, 4) == 1.0102 and round(LAST, 2) == 647.28 and divmod(20 * 60 + 647, 60) == (30, 47)            # 6.47 in the morning
    assert digits(647) == (282, 281) and 720 == 12 * 60
    # the logarithms of both: the lead is largest at minute 100
    assert round(100 * log(100) - 100, 1) == 360.5 and all(100 * log(x) - x <= 100 * log(100) - 100 + 1e-9 for x in range(1, 2000))
    assert round(100 * log(100), 1) == 460.5
    assert log(1000) * 100 < 1000 and round(100 * log(1000)) == 691
    # the small runner x^3 and the pipe with number 4
    assert (round(CUBE[0], 2), round(CUBE[1], 2)) == (1.86, 4.54) and factorial(4) == 24
    assert all(x**3 / exp(x) < 24 / x for x in range(1, 200)) and all(100 * log(x) - x < sum(log(k) for k in range(1, 102)) - log(x) for x in range(1, 3000))
    assert len(str(factorial(101))) == 160
    # steps of a computer
    assert 100**2 == 10_000 and round(2**100 / 1e30, 2) == 1.27 and 2**20 > 10**6
    assert 2**100 / 1e9 / 3600 / 24 / 365 > 4e13
    # the mirror: ln x against x^0.01 at x = 10^k
    for k, ln, root in ((1, 2.3, 1.02), (100, 230.3, 10), (281, 647, 645.7), (300, 690.8, 1000)):
        assert round(k * log(10), 1) == ln and round(10**(k / 100), 2 if k == 1 else 1) == root
    assert round(LAST / log(10), 1) == 281.1
    assert 10**2.81 < 281 * log(10)            # at 281 zeros the root is still behind
    assert round(log(10), 1) == 2.3 and round(100 / 2.3) == 43 and round(100 * log10(e)) == 43            # what one more digit is worth
    assert 0.5 < (FIRST - 1) * 60 < 0.75
    # near zero
    for x, product, power in ((.1, -.230, .794), (.01, -.046, .955), (.001, -.007, .993)):
        assert round(x * log(x), 3) == product and round(x**x, 3) == power
    assert all(abs(x**(1 / log(x)) - e) < 1e-12 for x in (.5, .1, .01, .001))
    assert round(1 / log(.01), 3) == -.217 and round(log(.01), 3) == -4.605 and round(1 / log(.0001), 3) == -.109
    # the questions and the box
    assert round(.99**100, 6) == .366032 and round(1 / e, 6) == .367879 and round(1.01**100, 4) == 2.7048
    slow = meet(1e4, 1e6, lambda x: x * log(1.01) - 100 * log(x))
    print('1.01^x passes x^100 at', slow)
    assert round(slow) == 117308 and round(slow / 60 / 24) == 81
