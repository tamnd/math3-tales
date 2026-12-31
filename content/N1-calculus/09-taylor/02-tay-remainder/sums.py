"""The numbers of tale 9.2: the wave of the swimming bath, the stairs, and the horn at its mouth. The drawings import them."""
from fractions import Fraction as F
from math import e, exp, factorial, log, sin


def wave(n, x):
    """The copy of sin x with powers up to n, nail at 0."""
    return sum((-1) ** (k // 2) * x**k / factorial(k) for k in range(1, n + 1, 2))


def stair(k, s, cap=1):
    """The largest height after s, if the derivative number k is at most cap and all before it start at 0."""
    return cap * s**k / factorial(k)


# copy: (value at 3 metres, promise, true mistake). The copy of the wave with an odd n is also the copy n + 1.
SIGN = {n: (wave(n, 3), stair(n + 2, 3), abs(sin(3) - wave(n, 3))) for n in (3, 5, 7, 9, 11)}
HORN2 = 1 + 1 + F(1, 2)              # the copy T_2 of the horn at the mouth
PLACE = log(6 * (e - 2.5))           # where the third number of the horn makes the remainder exact

if __name__ == '__main__':
    assert [stair(k, F(3)) for k in range(1, 6)] == [3, F(9, 2), F(9, 2), F(27, 8), F(81, 40)]
    assert [round(stair(k, 3), 2) for k in range(6, 12)] == [1.01, .43, .16, .05, .02, 0]
    assert round(stair(5, 1), 4) == .0083
    assert [round(v[0], 4) for v in SIGN.values()] == [-1.5, .525, .0911, .1453, .1409]
    assert [round(v[1], 4) for v in SIGN.values()] == [2.025, .4339, .0542, .0044, .0003]
    assert [round(v[2], 4) for v in SIGN.values()] == [1.6411, .3839, .05, .0042, .0002]
    # the promise is kept at each of many places
    for n in range(1, 14, 2):
        for i in range(-900, 901):
            x = i / 100
            assert abs(sin(x) - wave(n, x)) <= stair(n + 2, abs(x)) + 1e-9 * (1 + abs(x) ** n / factorial(n))
    # who starts at 0 and never climbs faster than s^k/k! stays below s^(k+1)/(k+1)!: the slope of the second is the first
    h = 1e-5
    for k in range(6):
        for s in (.5, 1, 2, 3):
            assert abs((stair(k + 1, s + h) - stair(k + 1, s - h)) / (2 * h) - stair(k, s)) < 1e-6
    # the horn at the mouth: next piece 1.7 cm, true mistake 2.2 cm, largest possible 4.5 cm
    true = e - float(HORN2)
    assert round(10 / 6, 1) == 1.7 and round(10 * true, 1) == 2.2 and round(10 * e / 6, 1) == 4.5
    assert round(6 * true, 2) == 1.31 and round(PLACE, 2) == .27 and abs(exp(PLACE) / 6 - true) < 1e-12
    # near the nail: ten times nearer, about a thousand times smaller
    assert round(exp(.1) / 6 * .1**3 * 1e5, 1) == 18.4 and .45 < e / 6 < .46
    # the slide at 1/2: the cap on derivative n + 1 is (n+1)! 2^(n+2), so the promise is 2 for each n, the true mistake is 1/2^n
    for n in range(8):
        cap = factorial(n + 1) * F(2) ** (n + 2)
        assert stair(n + 1, F(1, 2), cap) == 2 and 2 - sum(F(1, 2) ** k for k in range(n + 1)) == F(1, 2) ** n
    assert 2 * 2**3 == 16 and 6 * 2**4 == 96 and stair(2, F(1, 2), 16) == stair(3, F(1, 2), 96) == 2
    # the Cauchy form for the slide with T_1 at 1/2: at most 16/27, at c = 1/4
    cauchy = [2 / (1 - F(c, 400)) ** 3 * (F(1, 2) - F(c, 400)) / 2 for c in range(201)]
    assert max(cauchy) == F(16, 27) < F(6, 10) and cauchy[0] == F(1, 2)
    # the copy with x^9 ends 4 millimetres above the wave
    assert .004 < wave(9, 3) - sin(3) < .005
    assert stair(101, F(100)) < stair(100, F(100)) and stair(200, F(100)) == stair(199, F(100)) / 2
    # from step 2s on each step of s^k/k! is at most half of the one before
    for s in range(1, 30):
        for k in range(2 * s, 2 * s + 60):
            assert stair(k, F(s)) <= stair(k - 1, F(s)) / 2
    print('ok')
