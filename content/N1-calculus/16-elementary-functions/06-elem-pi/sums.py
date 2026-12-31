"""The numbers of N1 16.6: the first zero of the cosine, the quarter turns and minute 10 without monsters."""
from math import cos, lgamma, log, pi, sin, sqrt

Z = pi / 2                                                         # the first zero, found below without pi
LOW, HIGH = sqrt(2), sqrt(6 - 2 * sqrt(3))                         # the zeros of the two short sums
STEPS = (1, 2, 1.5, 1.6, 1.57, 1.571, 1.5707, 1.5708)
REST = 10 - 6 * Z


def upto(x, last):
    """The sum of the pipes of tank 3 up to the power last."""
    total = term = 1.0
    for n in range(2, last + 1, 2):
        term *= -x * x / (n * (n - 1))
        total += term
    return total


if __name__ == '__main__':
    # the first zero by halving, from the sum alone
    a, b = 0.0, 2.0
    assert upto(0, 40) == 1 and round(upto(2, 4), 6) == round(-1 / 3, 6) and upto(2, 40) < -1 / 3
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if upto(m, 40) > 0 else (a, m)
    assert abs(a - Z) < 1e-12 and round(2 * a, 5) == 3.14159 and round(a, 6) == 1.570796
    assert LOW < a < HIGH and round(LOW, 4) == 1.4142 and round(HIGH, 4) == 1.5925
    assert abs(upto(LOW, 2)) < 1e-12 and abs(upto(HIGH, 4)) < 1e-12
    for x in STEPS:
        print(x, round(cos(x), 7))
    # tank 4 is above its mark up to minute 2
    assert all(x - x**3 / 6 >= x / 3 for x in [k / 100 for k in range(1, 201)])
    # the quarter turns
    assert all(abs(cos(x + Z) + sin(x)) < 1e-12 and abs(sin(x + Z) - cos(x)) < 1e-12 for x in range(-9, 10))
    print([round(k * Z, 4) for k in range(5)])
    # minute 10: six quarter turns and a rest
    print(6 * Z, REST, REST**3 / 6, REST**5 / 120)
    assert round(REST, 4) == .5752 and round(-(.5752 - .5752**3 / 6 + .5752**5 / 120), 4) == -.544 == round(sin(10), 4)
    assert 432 < (1000 * log(1000) - lgamma(1001)) / log(10) < 433
    assert round(1000 / Z, 1) == 636.6
    # the sums up to pipe 6 and up to pipe 8 for the first estimates of pi
    assert upto(3.139 / 2, 6) > 0 > upto(3.142 / 2, 8) and upto(3.142 / 2, 6) < 0 < upto(3.139 / 2, 8)
    k = round(1000 / Z)
    assert k == 637 and k % 4 == 1 and round(1000 - k * Z, 4) == -.5973 and round(cos(1000 - k * Z), 4) == round(sin(1000), 4) == .8269
    # answers
    assert round(cos(Z / 2), 4) == round(1 / sqrt(2), 4) and 100 / (2 * pi) - 15.9155 < 1e-4 and round(7 * Z, 2) == 11.0
