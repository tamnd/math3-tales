"""N1 17.5: a floating pole with a walker on it. Heights in decimetres, time in seconds."""
from math import atan2, cos, hypot, pi, sin, sqrt

DEEP, FALL = 9.81, 9.81  # metres of the pole under water at rest, and metres per second in each second
HIGH = hypot(3, 4)
TOP = atan2(4, 3)


def pole(t, a=3, b=4):
    """y'' = -y with the height a and the speed b at the start."""
    return a * cos(t) + b * sin(t)


def speed(t, a=3, b=4):
    return b * cos(t) - a * sin(t)


def period(depth):
    """Seconds for one bob of a pole that goes so many metres deep."""
    return 2 * pi * sqrt(depth / FALL)


if __name__ == '__main__':
    quarters = [k * pi / 2 for k in range(5)]
    assert [round(pole(t)) for t in quarters] == [3, 4, -3, -4, 3]
    assert [round(speed(t)) for t in quarters] == [4, -3, -4, 3, 4]
    assert [round(t, 2) for t in quarters] == [0, 1.57, 3.14, 4.71, 6.28]
    assert HIGH == 5 and all(abs(pole(t) ** 2 + speed(t) ** 2 - 25) < 1e-12 for t in quarters)
    h = 1e-4
    for t in (0, .7, 2, 5):
        assert abs((pole(t + h) - 2 * pole(t) + pole(t - h)) / h ** 2 + pole(t)) < 1e-6
        assert abs(pole(t) - 5 * cos(t - TOP)) < 1e-12
    assert round(TOP, 2) == .93 and round(pole(TOP), 9) == 5
    # the middle is passed first when 3 cos t + 4 sin t = 0, with the speed 5
    assert round(TOP + pi / 2, 1) == 2.5 and round(speed(TOP + pi / 2), 9) == -5
    # a pole that goes 9.81 m deep: ten centimetres more height, and the part 0.1/9.81 of the weight is not carried
    assert FALL / DEEP == 1 and round(period(DEEP), 2) == 6.28 and round(period(DEEP / 4), 2) == 3.14
    # the pole: 2 square decimetres thick, so with Lummane it weighs as much as the water it pushes away
    assert round(2 * 98.1) == 196
    # a spring with 50 newtons per metre
    assert abs(2 * pi * sqrt(.5 / 50) - .628) < 1e-3 and abs(2 * pi * sqrt(2 / 50) / (2 * pi * sqrt(.5 / 50)) - 2) < 1e-12
    # the seat in the space station: 600 newtons per metre, 2.3 seconds
    assert round(600 * 2.3 ** 2 / (4 * pi ** 2)) == 80
    # two starts at 3: with the speed 4 and with the speed 0
    assert [round(pole(t, 3, 0)) for t in quarters] == [3, 0, -3, 0, 3]
    # the questions
    assert abs(hypot(2, -1) - sqrt(5)) < 1e-12
    print('ok')
