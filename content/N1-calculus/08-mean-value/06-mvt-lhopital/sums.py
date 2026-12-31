"""The numbers of the tale "Zero against Zero". The program stops at the first false claim."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def oliver(t):
    """Oliver's way in metres, t seconds after the post. He starts at 2 metres a second and gets slower."""
    return 4 * (sqrt(1 + t) - 1)


def oliver_speed(t):
    return 2 / sqrt(1 + t)


def alice(t):
    return 4 * t


def ratio(t):
    """Oliver's way divided by Alice's, in a form that is exact near 0 too."""
    return 1 / (sqrt(1 + t) + 1)


def speed_ratio(t):
    return 1 / (2 * sqrt(1 + t))


def meet(t):
    """The instant c between 0 and t at which the ratio of the speeds is the ratio of the ways up to t."""
    return ((sqrt(1 + t) + 1) / 2) ** 2 - 1


def rise(x, rope=2.0):
    """How many metres the seat of a swing rises at the angle x."""
    return rope * (1 - cos(x))


if __name__ == '__main__':
    for t, a, o, q in ((1, 4, 1.657, .4142), (.1, .4, .1952, .4881), (.01, .04, .01995, .4988)):
        assert isclose(alice(t), a) and abs(oliver(t) - o) < 5e-4 * o + 1e-9 and abs(oliver(t) / alice(t) - q) < 5e-5
        assert isclose(ratio(t), oliver(t) / alice(t), rel_tol=1e-9)
    assert [round(meet(t), 4) for t in (1, .1, .01)] == [.4571, .0494, .005]
    for k in range(1, 5000):
        t = k / 500
        assert 0 < meet(t) < t and isclose(speed_ratio(meet(t)), ratio(t))
        e = 1e-5
        assert abs((oliver(t + e) - oliver(t - e)) / (2 * e) - oliver_speed(t)) < 1e-6
        assert isclose(oliver_speed(t) / 4, speed_ratio(t))
    assert 0 < .5 - speed_ratio(.04) < .01 and 0 < .5 - ratio(.04) < .01       # the bet: within 0.01 from 0.04 seconds on
    for x in (F(101, 100), F(99, 100)):
        assert abs((x ** 5 - 1) / (x ** 3 - 1) - F(5, 3)) < F(2, 100)
    assert round(float((F(101, 100) ** 5 - 1) / (F(101, 100) ** 3 - 1)), 3) == 1.683
    # the swing
    assert abs(rise(.1) - .01) < 1e-5 and abs(rise(.2) - .04) < 2e-4
    for x in (.1, .01, .001):
        assert abs((1 - cos(x)) / x ** 2 - .5) < x * x and abs(sin(x) / (2 * x) - .5) < x * x
    assert .1 * 180 / pi < 6 and .1 * 180 / pi > 5.7
    # half of t is too much, and by how much
    for t in (.1, .01, .001):
        assert abs((sqrt(1 + t) - 1 - t / 2) / t ** 2 + 1 / 8) < t / 8
    for t in (0, .1, .5):                                                     # the slope of the slope of the root
        e = 1e-4
        assert abs((sqrt(1 + t + e) - 2 * sqrt(1 + t) + sqrt(1 + t - e)) / e ** 2 + 1 / (4 * (1 + t) * sqrt(1 + t))) < 1e-6
    assert round(1 + .05 - .00125, 5) == 1.04875 and round(sqrt(1.1), 5) == 1.04881
    # breakfast
    assert (1 + 1) / (1 + 1) == 1 and 2 * 1 / 1 == 2
    for n in (20, 200):
        assert abs(sin(n * pi) / (n * pi)) < 1e-9
    # far out
    assert isclose(ratio(99), 1 / 11) and isclose(ratio(9999), 1 / 101) and isclose(speed_ratio(9999), .005)
    # the questions
    for h in (1e-3, 1e-5):
        assert abs(((1 + h) ** (1 / 3) - 1) / h - 1 / 3) < h
        x = 2 + h
        assert abs((x ** 4 - 16) / (x ** 3 - 8) - 8 / 3) < 2 * h
    assert (0 + 3) / (0 + 1) == 3
    print('ok')
