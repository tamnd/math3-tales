"""The numbers of N1 7.4: the dough that grows, its thickness, the third power, the gears and the two snail wheels."""
from fractions import Fraction as F


def wide(t):
    return 40 + t


def long(t):
    return 30 + 2 * t


def area(t):
    return wide(t) * long(t)


VOLUME = 2400


def thick(t):
    return F(VOLUME) / area(t)


def snail(x):
    return x * x


def second(y):
    return y ** 3


STEPS = [F(1), F(1, 10), F(1, 100)]

if __name__ == '__main__':
    assert area(0) == 1200 and [area(h) - 1200 for h in STEPS] == [112, F(1102, 100), F(11002, 10000)]
    assert [(area(h) - 1200) / h for h in STEPS] == [112, F(1102, 10), F(11002, 100)]
    for h in STEPS:
        strips = (30 * h, 40 * 2 * h, h * 2 * h)
        assert sum(strips) == area(h) - 1200 and strips[2] / h == 2 * h
    assert (wide(60), long(60)) == (100, 150) and thick(60) == F(16, 100)
    # the thickness: 2 cm, and it falls by 2400 * 110 / 1200^2 cm a second
    assert thick(0) == 2 and F(VOLUME * 110, 1200 ** 2) == F(11, 60) and round(11 / 60, 3) == .183
    assert [round(float((thick(h) - 2) / h), 3) for h in STEPS] == [-.171, -.182, -.183]
    # powers by the product rule: one more factor
    for x in (F(1, 2), F(3), F(-2)):
        for n in range(1, 9):
            assert n * x ** (n - 1) * x + x ** n == (n + 1) * x ** n
    # x^3 - 5x^2 + 7x
    p = lambda x: x ** 3 - 5 * x * x + 7 * x
    for x in (F(1), F(4)):
        assert abs((p(x + F(1, 10 ** 6)) - p(x)) * 10 ** 6 - (3 * x * x - 10 * x + 7)) < F(1, 10 ** 4)
    assert F(48, 12) == 4 and F(36, 12) == 3 and 4 * 3 == 12
    # a bicycle: 44 to 11 teeth, 2.1 metres for a turn of the wheel
    assert F(44, 11) * F(21, 10) == F(84, 10)
    # the snail wheels at 1
    assert snail(F(101, 100)) == F(10201, 10000) and round(float(second(snail(F(101, 100)))), 6) == 1.06152 and round(1.001 ** 6, 6) == 1.006015
    assert [round(float((second(snail(1 + h)) - 1) / h), 3) for h in (F(1, 10), F(1, 100), F(1, 1000))] == [7.716, 6.152, 6.015]
    # at 2: 4 * 48 = 192, not 4 * 12
    assert 2 * 2 == 4 and 3 * snail(2) ** 2 == 48 and 3 * 2 ** 2 == 12 and 6 * 2 ** 5 == 4 * 48 == 192
    assert round(((2.001) ** 6 - 64) / .001) == 192
    # (1 + x^2)^10 at 1
    f = lambda x: (1 + x * x) ** 10
    assert 20 * 2 ** 9 == 10240 and abs((f(1 + F(1, 10 ** 7)) - f(1)) * 10 ** 7 - 10240) < 1
    # questions
    q = lambda x: x * x / (x + 1)
    dq = lambda x: (x * x + 2 * x) / (x + 1) ** 2
    assert dq(F(1)) == F(3, 4) and abs((q(1 + F(1, 10 ** 6)) - q(F(1))) * 10 ** 6 - F(3, 4)) < F(1, 10 ** 5)
    assert 5 * 3 ** 4 * 2 == 810
    print('ok')
