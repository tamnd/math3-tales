"""The numbers of N2 3.2: the arch of a nail in a wheel of radius 1, ropes on nails, the speed, a curved ramp, and a path of infinite length."""
from math import cos, hypot, isclose, pi, sin, sqrt


def arch(t):
    """The nail when the wheel of radius 1 has turned by the angle t."""
    return t - sin(t), 1 - cos(t)


def speed(t):
    return sqrt(2 - 2 * cos(t))


def rope(path, a, b, n):
    """The n straight pieces between the places at n + 1 evenly spaced times."""
    p = [path(a + (b - a) * k / n) for k in range(n + 1)]
    return [hypot(*(v - u for u, v in zip(p[k], p[k + 1], strict=True))) for k in range(n)]


ROPES = {n: sum(rope(arch, 0, 2 * pi, n)) for n in (1, 2, 4, 8, 16, 32)}


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + k * h) for k in range(1, n, 2)) + 2 * sum(f(a + k * h) for k in range(2, n, 2)))


if __name__ == '__main__':
    assert [round(ROPES[n], 2) for n in (1, 2, 4, 8, 16, 32)] == [6.28, 7.45, 7.82, 7.95, 7.99, 8.0] and ROPES[32] < 8
    assert isclose(ROPES[1], 2 * pi) and isclose(ROPES[2], 2 * hypot(pi, 2))
    assert [round(d, 2) for d in rope(arch, 0, 2 * pi, 4)] == [1.15, 2.76, 2.76, 1.15]
    assert all(isclose(speed(k / 9), 2 * abs(sin(k / 18))) for k in range(57))
    assert isclose(simpson(speed, 0, 2 * pi), 8, rel_tol=1e-9) and isclose(4 * (cos(0) - cos(pi)), 8)
    assert [round(speed(k * pi / 2), 2) for k in range(5)] == [0, 1.41, 2, 1.41, 0]
    # from the start to the time t the nail has gone 4 - 4 cos(t/2)
    assert all(isclose(simpson(speed, 0, t), 4 - 4 * cos(t / 2), abs_tol=1e-9) for t in (1, 2, 3, 5))
    # the ramp y = (2/3) x^(3/2) from 0 to 3 has the speed sqrt(1 + x) and the length 14/3
    ramp = lambda x: (x, 2 / 3 * x**1.5)
    assert isclose(simpson(lambda x: sqrt(1 + x), 0, 3), 14 / 3) and 14 / 3 - .001 < sum(rope(ramp, 0, 3, 200)) < 14 / 3
    assert round(hypot(3, 2 * sqrt(3)), 2) == 4.58 and round(14 / 3, 2) == 4.67
    # the last column of the table, before rounding
    assert [round(ROPES[2 * n] - ROPES[n], 3) for n in (1, 2, 4, 8, 16)] == [1.165, .371, .131, .037, .009]
    # in a piece of the time h with the speed v at its start, the velocity changes by at most e: rope >= vh - eh and integral <= vh + eh
    for n in (8, 32, 128):
        h = 2 * pi / n
        for k, piece in enumerate(rope(arch, 0, 2 * pi, n)):
            a, turn = k * h, [(1 - cos(k * h + j * h / 50), sin(k * h + j * h / 50)) for j in range(51)]
            e = max(hypot(x - turn[0][0], y - turn[0][1]) for x, y in turn)
            part = 4 * cos(a / 2) - 4 * cos((a + h) / 2)
            assert (speed(a) - e) * h < piece <= part + 1e-12 and part < (speed(a) + e) * h
    # one round of the ellipse (2 cos t, sin t)
    oval = lambda t: (2 * cos(t), sin(t))
    assert round(simpson(lambda t: hypot(2 * sin(t), cos(t)), 0, 2 * pi), 3) == 9.688 and 9.687 < sum(rope(oval, 0, 2 * pi, 400)) < 9.689
    # t sin(1/t): the top or valley number k stands at t = 2/((2k + 1) pi) with the height t, and sides are longer than their heights
    peak = lambda k: 2 / ((2 * k + 1) * pi)
    assert all(isclose(abs(peak(k) * sin(1 / peak(k))), peak(k)) for k in range(1, 50))
    assert round(2 / pi, 2) == .64 and peak(1) < .36 and all(hypot(1, 2 * t * sin(1 / t) - cos(1 / t)) < sqrt(10) for t in (k / 997 for k in range(1, 998)))
    total, passed = 0, {}
    for k in range(1, 300000):
        total += peak(k)
        if int(total) not in passed:
            passed[int(total)] = k
    assert passed == {0: 1, 1: 23, 2: 555, 3: 12852, 4: 297408}
    # questions: the line (3t, 4t), and (t^2, t^3) from 0 to 1 has the length (13 sqrt 13 - 8)/27
    assert isclose(simpson(lambda t: t * sqrt(4 + 9 * t * t), 0, 1), (13 * sqrt(13) - 8) / 27) and round((13 * sqrt(13) - 8) / 27, 2) == 1.44
    print('ok')
