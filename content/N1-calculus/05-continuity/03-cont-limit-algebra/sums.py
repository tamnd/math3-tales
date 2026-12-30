"""The numbers of N1 5.3: two arms of the river and their sum, a gate, three fractions, a narrow channel and a machine with six decimals."""
from fractions import Fraction as F
from math import isqrt, pi, sin, sqrt


def left(t):
    return 140 + 5 * t


def right(t):
    return 96 + 2 * t


def lock_left(t):
    return 140 if t < 0 else 135


def lock_right(t):
    return 96 if t < 0 else 101


def tired(s):
    """The tired wave, s hours before noon."""
    return 240 + 10 * s * sin(pi / s)


def machine_root(y):
    """The square root of the fraction y, rounded to 6 decimals, as the brass machine does it."""
    n = isqrt(int(y * 10 ** 14))
    return F((n + 5) // 10, 10 ** 6)


def machine(x):
    return (machine_root(1 + x) - 1) / x


STEPS = [F(1, 10), F(1, 1000), F(3, 10 ** 6), F(5, 10 ** 7)]


def near(a, d, n=300):
    return [a + s * d * F(k, n) for k in range(1, n) for s in (-1, 1)]


if __name__ == '__main__':
    # Each within 1 is not enough for the sum, each within a half is enough.
    assert F('140.9') + F('96.9') - 236 == F('1.8')
    assert F(1, 2) / 5 * 60 == 6 and F(1, 2) / 2 * 60 == 15
    d = min(F(1, 10), F(1, 4))
    assert all(abs(left(t) - 140) < F(1, 2) and abs(right(t) - 96) < F(1, 2) and abs(left(t) + right(t) - 236) < 1 for t in near(0, d))
    assert all(left(t) + right(t) == 236 + 7 * t for t in near(0, F(1)))
    assert all(lock_left(t) + lock_right(t) == 236 for t in near(0, F(1)))
    # The product: two strips and a corner.
    assert [F(3) * 2, F('3.1') * F('2.1'), F('3.01') * F('2.01'), F('3.001') * F('2.001')] == [6, F('6.51'), F('6.0501'), F('6.005001')]
    assert F('6.51') - 6 == F('0.1') * 2 + 3 * F('0.1') + F('0.1') ** 2
    # The quotient.
    assert [F(12) / g for g in (F(3), F('0.02'), F('0.01'))] == [4, 600, 1200]
    assert round(float(12 / F('3.01')), 2) == 3.99 and round(float(12 / F('2.99')), 2) == 4.01
    for g in near(3, F(3, 2)):
        assert g > F(3, 2) and abs(12 / g - 4) == 4 * abs(3 - g) / g and abs(12 / g - 4) <= F(8, 3) * abs(3 - g)
    # Polynomials and fractions.
    assert 2 * 2 + 3 * 2 == 10 and all((t ** 3 - 8) / (t - 2) == t * t + 2 * t + 4 for t in near(2, F(1))) and 4 + 4 + 4 == 12
    assert [round(float((3 * t * t + t) / F(t * t + 5)), 3) for t in (10, 100, 1000)] == [2.952, 3.008, 3.001]
    # Three fractions with 0/0 at noon.
    assert [(t / t, t * t / t, t / (t * t)) for t in (F(1, 10), F(1, 100))] == [(1, F(1, 10), 10), (1, F(1, 100), 100)]
    # The squeeze.
    assert all(240 - 10 * k / 997 <= tired(k / 997) <= 240 + 10 * k / 997 for k in range(1, 998))
    # The machine and the other form.
    assert [round(float(machine(x)), 3) for x in STEPS] == [0.488, 0.5, 0.333, 0]
    assert [round(1 / (sqrt(1 + x) + 1), 6) for x in STEPS] == [0.488088, 0.499875, 0.5, 0.5]
    assert [float(machine_root(1 + x)) for x in STEPS] == [1.048809, 1.0005, 1.000001, 1.0]
    for x in near(0, F(1)):
        r = sqrt(1 + x)
        assert min(1, 1 + x) <= r <= max(1, 1 + x) and abs((r - 1) / x - 1 / (r + 1)) < 1e-9
    # Think about it: the closeness 0.3 for three pens.
    assert F(3, 10) / 3 == F(1, 10)
