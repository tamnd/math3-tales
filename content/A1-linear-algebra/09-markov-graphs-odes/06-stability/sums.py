"""The numbers of A1 9.6: a street after a brass band, a door with a damper, and two sums that must come to rest."""
from cmath import exp as cexp
from cmath import sqrt as csqrt
from math import cos, e, exp, hypot, log, sin, sqrt

LAMP, RIPPLE, POT, RUMOUR = complex(-.1, 2), -.5, 0, log(1.2)
DAMP = (0, .4, 2, 5)
CLOSED = {.4: 14, 2: 5, 5: 15}  # from this second on the gap is less than 1/20
TEA, STEP = -.3, 10
SIGN = ((-1, 20), (0, -1))


def eigen(tr, det):
    r = csqrt(tr * tr / 4 - det)
    return tr / 2 + r, tr / 2 - r


def door(c, t):
    """The place of the door from 1 and at rest: x'' + c x' + x = 0."""
    if c == 2:
        return (1 + t) * exp(-t)
    p, q = eigen(-c, 1)
    return ((p * cexp(q * t) - q * cexp(p * t)) / (p - q)).real


def euler(k, h=STEP, start=(80, 20)):
    """The two vessels after k steps of h minutes on Oliver's paper."""
    out = [start]
    for _ in range(k):
        a, b = out[-1]
        move = .15 * h * (a - b)
        out.append((a - move, b + move))
    return out


def awning(t):
    """The awning and the bell from (0, 1): the large one goes up first."""
    return 20 * t * exp(-t), exp(-t)


if __name__ == '__main__':
    assert round(RUMOUR, 4) == .1823 and [round(10 * exp(.1823 * k)) for k in (1, 3, 9, 24)] == [12, 17, 52, 795]
    assert round(abs(cexp(LAMP * 30)), 2) == .05 and round(exp(RIPPLE * 6), 2) == .05
    for c in DAMP:
        h = 1e-4
        x, y, z = (door(c, 1 + k * h) for k in (-1, 0, 1))
        assert abs((z - 2 * y + x) / h ** 2 + c * (z - x) / (2 * h) + y) < 1e-5
    for c, sec in CLOSED.items():
        assert all(abs(door(c, k / 20)) < .05 for k in range(20 * sec, 1200)) and any(abs(door(c, k / 20)) > .05 for k in range(20 * sec - 20, 20 * sec))
    assert [round(v.imag, 2) for v in eigen(-.4, 1)] == [.98, -.98] and [round(v.real, 2) for v in eigen(-5, 1)] == [-.21, -4.79]
    assert [tuple(round(v) for v in p) for p in euler(3)] == [(80, 20), (-10, 110), (170, -70), (-190, 290)]
    assert 1 + STEP * TEA == -2 and round(2 / .3, 2) == 6.67 and 1 + 2 * TEA == .4
    assert [tuple(round(v, 1) for v in p) for p in euler(3, 2)] == [(80, 20), (62, 38), (54.8, 45.2), (51.9, 48.1)]
    assert round(awning(1)[0], 1) == 7.4 == round(20 / e, 1) and awning(8)[0] < .06
    assert abs(abs(cexp(2 * LAMP)) - exp(-.2)) < 1e-12 and hypot(.6, .8) == 1
    assert round(sqrt(.5 ** 2 + (sqrt(3) / 2) ** 2), 9) == 1 and cos(0) + sin(0) == 1
