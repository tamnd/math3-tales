"""The numbers of tale 9.6: the floor e^(-1/x^2), whose numbers in the middle are all zero. The drawings import them."""
from fractions import Fraction as F
from math import exp, factorial


def floor(x):
    """Height in metres; one unit of x is 10 metres from the middle of the hall."""
    return exp(-1 / (x * x)) if x else 0.


def horn_copy(n, x):
    return sum(x**k / factorial(k) for k in range(n + 1))


def seam(x):
    """Level to the left of 0, then the floor."""
    return floor(x) if x > 0 else 0.


def island(x):
    """Zero outside -1 < x < 1, and 1 in the middle."""
    return exp(1 - 1 / (1 - x * x)) if abs(x) < 1 else 0.


def next_piece(p):
    """Derivative k is p(1/x) e^(-1/x^2). From the coefficients of p to those of the next one: 2u^3 p - u^2 p'."""
    out = [0] * (len(p) + 3)
    for i, c in enumerate(p):
        out[i + 3] += 2 * c
        if i:
            out[i + 1] -= i * c
    return out


def cap(n):
    """No cap on the derivative n+1 between the middle and x = 1 can be smaller than this."""
    return floor(1) * factorial(n + 1)


if __name__ == '__main__':
    # heights
    assert round(floor(2), 2) == .78 and round(floor(1), 3) == .368 and round(1000 * floor(.5)) == 18
    assert round(1000 * floor(.3), 3) == .015 and f'{floor(.2):.1e}' == '1.4e-11' and f'{floor(.1):.0e}' == '4e-44'
    # one divided by e^25 at two metres
    assert len(str(int(exp(25)))) == 11 and abs(floor(.2) * exp(25) - 1) < 1e-9
    # shares of the powers
    share = lambda x, n: floor(x) / x**n
    print([[f'{share(x, n):.2g}' for n in (2, 4, 10)] for x in (.5, .3, .2, .1)])
    assert [f'{share(.5, n):.2g}' for n in (2, 4, 10)] == ['0.073', '0.29', '19']
    assert [f'{share(.3, n):.1g}' for n in (2, 4, 10)] == ['0.0002', '0.002', '3']
    assert [f'{share(.2, n):.1g}' for n in (2, 4, 10)] == ['3e-10', '9e-09', '0.0001']
    # the reason: e^t > t^m/m!, so the floor is below m! x^(2m)
    for m in range(9):
        for i in range(1, 300):
            x = i / 100
            assert floor(x) < factorial(m) * x**(2 * m)
    assert factorial(6) == 720
    # the first derivatives, and against small steps
    one = next_piece([1])
    two = next_piece(one)
    assert one[:4] == [0, 0, 0, 2] and two[:7] == [0, 0, 0, 0, -6, 0, 4]
    x, h = .7, 1e-4
    val = lambda p, x: sum(c * x**-i for i, c in enumerate(p)) * floor(x)
    assert abs(val(one, x) - (floor(x + h) - floor(x - h)) / 2 / h) < 1e-5
    assert abs(val(two, x) - (floor(x + h) - 2 * floor(x) + floor(x - h)) / h**2) < 1e-4
    # the steepest place, in metres of height for 10 metres
    top = max(val(one, i / 100) for i in range(1, 300))
    assert .81 < top < .83
    # caps
    assert [round(cap(n), 1) for n in (1, 3, 5)] == [.7, 8.8, 264.9] and 1.3e6 < cap(9) < 1.35e6
    # horn: mistake at x = 1
    e = exp(1)
    assert [round(e - horn_copy(n, 1), 4) for n in (1, 3, 5)] == [.7183, .0516, .0016] and round(e - horn_copy(9, 1), 7) == 3e-7
    assert round(e + floor(1), 3) == 3.086 and round(e, 3) == 2.718
    # seam and island
    assert seam(-1) == 0 and seam(1) == floor(1) and island(0) == 1 and island(1) == 0 and round(island(.5), 2) == .72
    assert F(1, 2) == .5
    print('ok')
