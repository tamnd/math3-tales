"""The numbers of the tale "Up and Back Again". The program stops at the first false claim."""
from fractions import Fraction as F
from math import sqrt


def pancake(t):
    """Metres above the pan, t seconds after it has left the pan."""
    return 5 * t - 5 * t * t


def pancake_speed(t):
    return 5 - 10 * t


def cat(t):
    """Metres above the floor of the cat in the curtain."""
    return 1 + t * (t - 2.6) * (t - 4) / 5


def cat_speed(t):
    return (3 * t * t - 13.2 * t + 10.4) / 5


TURNS = [(13.2 - sqrt(13.2 ** 2 - 12 * 10.4)) / 6, (13.2 + sqrt(13.2 ** 2 - 12 * 10.4)) / 6]
HIT, CAUGHT = .2, .4


def ball(t):
    """Thrown down at 4 metres a second from 1 metre, it bounces and is caught at 1 metre."""
    return 1 - 4 * t - 5 * t * t if t <= HIT else 6 * (t - HIT) - 5 * (t - HIT) ** 2


def fifth(x):
    return x ** 5 + x - 1


def root():
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if fifth(m) < 0 else (a, m)
    return a


ROOT = root()

if __name__ == '__main__':
    times = [F(k, 10) for k in (0, 2, 4, 5, 6, 8, 10)]
    assert [pancake(t) for t in times] == [0, F(4, 5), F(6, 5), F(5, 4), F(6, 5), F(4, 5), 0]
    assert [pancake_speed(t) for t in times] == [5, 3, 1, 0, -1, -3, -5]
    assert pancake(F(1, 2)) - pancake(F(4, 10)) == F(5, 100)                  # five centimetres in a tenth of a second
    assert pancake(F(1, 2)) - pancake(F(49, 100)) == F(5, 10000)              # half a millimetre in a hundredth
    assert [round(cat(t), 2) for t in range(5)] == [1, 1.96, 1.48, .76, 1]
    assert [round(c, 2) for c in TURNS] == [1.03, 3.37] and all(abs(cat_speed(c)) < 1e-12 for c in TURNS)
    assert [round(cat(c), 2) for c in TURNS] == [1.96, .67]
    h = 1e-6
    for k in range(41):
        assert abs((cat(k / 10 + h) - cat(k / 10 - h)) / (2 * h) - cat_speed(k / 10)) < 1e-6
    assert max(cat(k / 1000) for k in range(4001)) <= cat(TURNS[0]) and min(cat(k / 1000) for k in range(4001)) >= cat(TURNS[1])
    # the rubber ball
    assert ball(0) == 1 and abs(ball(HIT)) < 1e-12 and abs(ball(CAUGHT) - 1) < 1e-12
    assert -4 - 10 * HIT == -6 and 6 - 10 * HIT == 4                          # its speed is never between -4 and 4
    # one root
    assert fifth(0) == -1 and fifth(1) == 1 and round(ROOT, 4) == .7549 and abs(fifth(.7549)) < 1e-3
    assert all(5 * (k / 100) ** 4 + 1 >= 1 for k in range(-300, 301))
    r = sqrt(3)
    assert all(abs(x ** 3 - 3 * x) < 1e-12 for x in (-r, 0, r)) and 3 * 1 - 3 == 0
    assert 2 ** 3 - 3 * 2 == 2                                                # flat at 1 although the ends are at 0 and 2
    # the questions
    assert (3 - 1) * (3 - 5) == (3 - 1) * (3 - 5) and 2 * 3 - 6 == 0          # x^2 - 6x + 5 on [1, 5]
    assert all((x - 1) * (x - 5) == x * x - 6 * x + 5 for x in range(-5, 9))
    assert (-1) ** 3 + 2 * (-1) + 3 == 0 and all(3 * (k / 10) ** 2 + 2 > 0 for k in range(-50, 51))
    print('ok')
