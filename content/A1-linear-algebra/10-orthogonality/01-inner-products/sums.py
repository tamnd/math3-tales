"""The numbers of A1 10.1: arrows, tones, two rules, and the chord that Eleanor takes apart."""
from math import acos, cos, degrees, hypot, pi, sin, sqrt

U, V = (3, 1), (1, 2)              # two arrows with an angle of 45 degrees
S, T = (2, 1), (-1, 2)             # two arrows at a right angle
LOW = [sin(k * pi / 4) for k in range(8)]   # eight readings of the low fork in one swing
HIGH = [sin(2 * k * pi / 4) for k in range(8)]  # and of the high fork
CHORD = (3, 5)                     # 3 of the low tone and 5 of the high one


def dot(u, v, weights=None):
    return sum(a * b * w for a, b, w in zip(u, v, weights or [1] * len(u), strict=True))


def angle(u, v):
    return degrees(acos(dot(u, v) / sqrt(dot(u, u) * dot(v, v))))


def area(f, g, n=4096):
    """The integral of f times g from 0 to 2 pi, with n strips."""
    h = 2 * pi / n
    return h * sum(f((k + .5) * h) * g((k + .5) * h) for k in range(n))


def low(t):
    return sin(t)


def high(t):
    return sin(2 * t)


def chord(t):
    return CHORD[0] * low(t) + CHORD[1] * high(t)


def tone_angle(f, g):
    return degrees(acos(max(-1, min(1, area(f, g) / sqrt(area(f, f) * area(g, g))))))


if __name__ == '__main__':
    def near(a, b):
        return abs(a - b) < 1e-9

    # arrows
    assert dot(U, V) == 5 and dot(U, U) == 10 and dot(V, V) == 5 and near(angle(U, V), 45)
    assert round(sqrt(10) * sqrt(5), 2) == 7.07 and round(5 / sqrt(50), 3) == .707 == round(cos(pi / 4), 3)
    assert dot(S, T) == 0
    for u, v in ((U, V), (S, T)):
        gap = hypot(u[0] - v[0], u[1] - v[1])
        assert near(gap ** 2, dot(u, u) + dot(v, v) - 2 * dot(u, v))
    # eight readings
    assert [round(x, 2) for x in LOW] == [0, .71, 1, .71, 0, -.71, -1, -.71]
    assert [round(x) for x in HIGH] == [0, 1, 0, -1, 0, 1, 0, -1]
    products = [round(a * b, 2) + 0.0 for a, b in zip(LOW, HIGH, strict=True)]
    assert products == [0, .71, 0, -.71, 0, -.71, 0, .71] and near(dot(LOW, HIGH), 0)
    # all moments
    assert near(area(low, high), 0) and near(area(low, low), pi) and near(area(high, high), pi)
    # the rule of Oliver: only the first beat. The brass band rests for one beat
    band = (0, 5, 5, 5)
    assert band[0] * band[0] == 0 and dot(band, band) > 0
    # the second rule: weights 2 and 3
    a, b, w = (1, 1), (3, -2), (2, 3)
    assert dot(a, b) == 1 and dot(a, b, w) == 0 and dot(a, a, w) == 5
    # the fan of tones
    fan = [low, lambda t: low(t) + high(t), high, lambda t: -low(t)]
    assert [round(tone_angle(low, g), 3) for g in fan] == [0, 45, 90, 180]
    # the squares of two readings a quarter of a swing apart make 1, and the 45 degrees of both forks together
    assert all(near(LOW[k] ** 2 + LOW[(k + 2) % 8] ** 2, 1) for k in range(8))
    assert near(area(low, fan[1]), pi) and near(area(fan[1], fan[1]), 2 * pi) and round(1 / sqrt(2), 3) == .707
    # the signs of the four areas, and a drum on one beat with the weight 0
    quarter = [sum(sin(x) * sin(2 * x) for x in (pi / 2 * (q + (k + .5) / 64) for k in range(64))) for q in range(4)]
    assert [q > 0 for q in quarter] == [True, False, False, True] and dot((0, 1), (0, 1), (2, 0)) == 0
    # the chord
    assert near(area(chord, low) / pi, 3) and near(area(chord, high) / pi, 5)
    # a question with two tones that lean on each other: one part low, one part of both together
    assert near(area(lambda t: low(t) + (low(t) + high(t)), low) / pi, 2)
    # Cauchy and Schwarz: what is left of v after its part along u
    c = dot(U, V) / dot(U, U)
    left = [y - c * x for x, y in zip(U, V, strict=True)]
    assert near(dot(left, U), 0) and near(dot(left, left), dot(V, V) - dot(U, V) ** 2 / dot(U, U))
    # think about it
    later = [cos(k * pi / 4) for k in range(8)]
    assert near(dot(LOW, later), 0) and near(area(sin, cos), 0)
    assert 1 * 1 - 1 * 1 == 0
    other = [4 * x - 2 * y for x, y in zip(LOW, HIGH, strict=True)]
    assert near(dot(other, LOW) / dot(LOW, LOW), 4) and near(dot(other, HIGH) / dot(HIGH, HIGH), -2)
    print('ok')
