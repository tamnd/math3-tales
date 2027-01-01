"""The numbers of tale 12.3: one way, two clocks."""
from math import cos, isclose, pi, sin, sqrt

ROUND = 4 * pi  # Alice needs this many minutes for the half circle
RUN = sqrt(pi)  # Oliver needs this many
PIECES = 6


def wind(x, y):
    return -y, x


def alice(u):
    return cos(u / 4), sin(u / 4)


def alice_speed(u):
    return -sin(u / 4) / 4, cos(u / 4) / 4


def oliver(u):
    return cos(u * u), sin(u * u)


def oliver_speed(u):
    return -2 * u * sin(u * u), 2 * u * cos(u * u)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def oliver_times():
    """The minutes at which Oliver comes to the ends of the six pieces."""
    return [sqrt(k * pi / PIECES) for k in range(PIECES + 1)]


SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


def side(a, b):
    """What the round wind gives on the straight way from a to b."""
    d = (b[0] - a[0], b[1] - a[1])
    return simpson(lambda t: dot(wind(a[0] + t * d[0], a[1] + t * d[1]), d), 0, 1, 10)


if __name__ == '__main__':
    assert round(pi, 2) == 3.14 and round(pi / 6, 2) == 0.52 and round(ROUND, 1) == 12.6 and round(RUN, 2) == 1.77
    for path, speed, end in ((alice, alice_speed, ROUND), (oliver, oliver_speed, RUN)):
        assert isclose(path(end)[0], -1) and abs(path(end)[1]) < 1e-12
        assert isclose(simpson(lambda u, p=path, v=speed: dot(wind(*p(u)), v(u)), 0, end), pi)
    # the same by many straight steps, without any velocity
    for path, end in ((alice, ROUND), (oliver, RUN)):
        n, total = 4000, 0
        for k in range(n):
            a, b = path(k * end / n), path((k + 1) * end / n)
            total += dot(wind((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0] - a[0], b[1] - a[1]))
        assert abs(total - pi) < 1e-5
    assert round(ROUND / 6, 2) == 2.09
    times = oliver_times()
    parts = [round(b - a, 2) for a, b in zip(times, times[1:], strict=False)]
    assert parts == [0.72, 0.30, 0.23, 0.19, 0.17, 0.15], parts
    assert [round(t, 2) for t in times] == [0, 0.72, 1.02, 1.25, 1.45, 1.62, 1.77]
    last = times[6] - times[5]
    assert round(pi / 6 / last, 1) == 3.4 and round(0.154 * 3.4, 2) == 0.52 and round(last, 3) == 0.154
    assert isclose(dot(wind(*oliver(1)), oliver_speed(1)), 2) and isclose(dot(wind(*alice(5)), alice_speed(5)), 0.25)
    assert isclose(0.25 * ROUND, pi) and isclose(RUN * 2 * RUN / 2, pi)
    # back again, and round the square from each corner
    assert isclose(simpson(lambda t: dot(wind(cos(pi - t), sin(pi - t)), (sin(pi - t), -cos(pi - t))), 0, pi), -pi)
    gains = [round(side(SQUARE[k], SQUARE[(k + 1) % 4]), 9) for k in range(4)]
    assert gains == [0, 1, 1, 0] and sum(gains) == 2
    assert isclose(simpson(lambda t: dot(wind(cos(t), sin(t)), (-sin(t), cos(t))), 0, 4 * pi), 4 * pi)
    # the evening wind: full at minute 0, calm from minute 4 on
    evening_oliver = simpson(lambda u: 2 * u * (1 - u / 4), 0, RUN)
    evening_alice = simpson(lambda u: 0.25 * (1 - u / 4), 0, 4)
    assert isclose(evening_oliver, pi - pi ** 1.5 / 6) and round(evening_oliver, 2) == 2.21 and isclose(evening_alice, 0.5)
    print('ok')
