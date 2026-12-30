"""The numbers of A1 9.4: two vessels, a promise about a cake, four saucers and a lamp."""
from math import cos, exp, log, pi, sin, sqrt

K = .15  # in one minute this part of the gap goes out of the warm vessel
VESSELS = ((-K, K), (K, -K))
START = (80, 20)
SHOWN = (0, 1, 2, 5, 10, 20)
SADDLE, NODE, SPIRAL, CENTRE = ((1, 1), (4, 1)), ((-2, 1), (1, -2)), ((-1, -4), (1, -1)), ((0, 1), (-4, 0))
ROOM, LEAK = 10, .05  # a cold room, and what a vessel loses to it


def dot(m, x):
    return tuple(sum(a * b for a, b in zip(row, x, strict=True)) for row in m)


def flow(m, x, t, n=64):
    """The state of x' = m x after the time t: a Taylor series on each of n small steps."""
    h = t / n
    for _ in range(n):
        term, out = tuple(x), list(x)
        for k in range(1, 12):
            term = tuple(h / k * v for v in dot(m, term))
            out = [a + b for a, b in zip(out, term, strict=True)]
        x = tuple(out)
    return x


def tea(t):
    return 50 + 30 * exp(-2 * K * t), 50 - 30 * exp(-2 * K * t)


def cold(t):
    """The same two vessels in a room of 10 degrees."""
    return 10 + 40 * exp(-LEAK * t) + 30 * exp(-(LEAK + 2 * K) * t), 10 + 40 * exp(-LEAK * t) - 30 * exp(-(LEAK + 2 * K) * t)


def lamp(t):
    """Place in cm and speed in cm per second, from 10 cm and at rest."""
    return 10 * cos(2 * t), -20 * sin(2 * t)


def eigen(m):
    (a, b), (c, d) = m
    t, q = a + d, a * d - b * c
    r = t * t / 4 - q
    return (t / 2 + sqrt(r), t / 2 - sqrt(r)) if r >= 0 else (complex(t / 2, sqrt(-r)), complex(t / 2, -sqrt(-r)))


TABLE = [(t, round(tea(t)[0], 1), round(tea(t)[1], 1), round(tea(t)[0] - tea(t)[1], 1), round(K * (tea(t)[0] - tea(t)[1]), 1)) for t in SHOWN]

if __name__ == '__main__':
    assert dot(VESSELS, START) == (-9, 9) and 30 / 9 * 60 == 200
    assert round(tea(10 / 3)[0], 1) == 61 and round(tea(10 / 3)[1], 1) == 39
    assert all(abs(a - b) < 1e-9 for t in SHOWN for a, b in zip(tea(t), flow(VESSELS, START, t), strict=True))
    assert TABLE[:3] == [(0, 80, 20, 60, 9), (1, 72.2, 27.8, 44.4, 6.7), (2, 66.5, 33.5, 32.9, 4.9)]
    assert TABLE[3:] == [(5, 56.7, 43.3, 13.4, 2), (10, 51.5, 48.5, 3, .4), (20, 50.1, 49.9, .1, 0)]
    assert round(K * (tea(20)[0] - tea(20)[1]), 2) == .02
    assert round(log(2) / (2 * K), 2) == 2.31 and 60 * exp(-.3 * 21.3) > .1 > 60 * exp(-.3 * 21.4)
    assert round(.9997 ** 1000, 3) == .741 == round(exp(-.3), 3) and round(30 * .741, 1) == 22.2
    assert max(map(abs, dot(VESSELS, (1, 1)))) == 0 and dot(VESSELS, (1, -1)) == (-.3, .3)
    assert eigen(SADDLE) == (3, -1) and eigen(NODE) == (-1, -3) and eigen(SPIRAL) == (-1 + 2j, -1 - 2j) and eigen(CENTRE) == (2j, -2j)
    assert dot(SADDLE, (1, 2)) == (3, 6) and dot(SADDLE, (1, -2)) == (-1, 2) and dot(NODE, (1, 1)) == (-1, -1) and dot(NODE, (1, -1)) == (-3, 3)
    # the lamp
    assert dot(CENTRE, (10, 0)) == (0, -40) and all(abs(a - b) < 1e-9 for a, b in zip(lamp(1), flow(CENTRE, (10, 0), 1), strict=True))
    assert round(pi, 2) == 3.14 and max(abs(a - b) for a, b in zip(lamp(pi), (10, 0), strict=True)) < 1e-9
    # the cold room: the same matrix, minus the leak, for the temperatures above that of the room
    m = ((-K - LEAK, K), (K, -K - LEAK))
    u = flow(m, (70, 10), 7)
    assert all(abs(a + ROOM - b) < 1e-9 for a, b in zip(u, cold(7), strict=True))
    assert [round(x, 2) for x in eigen(m)] == [-.05, -.35] and [round(x) for x in cold(60)] == [12, 12], cold(60)
    # x' = x^2 from 1 is 1 / (1 - t); from 2 it is 2 / (1 - 2 t)
    assert [1 / (1 - t) for t in (1 / 2, 3 / 4, 7 / 8)] == [2, 4, 8]
    for a in (1, 2):
        x, n = a, 200000
        for _ in range(n):
            x += .4 / n * x * x
        assert abs(x - a / (1 - .4 * a)) < 1e-2
    # questions
    assert flow(VESSELS, (60, 40), 5)[0] < 60 and round(50 + 10 * exp(-1.5), 1) == 52.2
