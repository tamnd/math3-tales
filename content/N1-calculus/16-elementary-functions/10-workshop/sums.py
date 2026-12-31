"""The numbers of the workshop of N1 Chapter 16: the bucket, the slide rule, the necklace and the puzzles."""
from math import atan, cos, cosh, e, exp, factorial, log, pi, sin, sinh

TRUE = {1: exp, 3: cos, 4: sin}
NEAR = .01


def pipes(tap, x, last):
    """What the pipes up to number `last` bring, one by one, as pairs (number, litres)."""
    if tap == 1:
        return [(k, x**k / factorial(k)) for k in range(last + 1)]
    start = 0 if tap == 3 else 1
    return [(k, (-1)**(k // 2) * x**k / factorial(k)) for k in range(start, last + 1, 2)]


def enough(tap, x):
    """The first pipe after which the bucket is right to 0.01 and stays so."""
    good = None
    for k, _ in pipes(tap, x, 80):
        if abs(sum(v for _, v in pipes(tap, x, k)) - TRUE[tap](x)) < NEAR:
            good = k if good is None else good
        else:
            good = None
    return good


CASES = {(tap, x): enough(tap, x) for tap in (1, 3, 4) for x in (1, 2, 5, 10)}
RULE = {n: round(10 * log(n), 1) for n in range(1, 11)}


def hang(half, length):
    """The size a of a chain with this length between two hooks at -half and half."""
    low, high = .1, 1000
    for _ in range(200):
        a = (low + high) / 2
        if a > half / 600 and 2 * a * sinh(half / a) > length:
            low = a
        else:
            high = a
    return a


if __name__ == '__main__':
    assert [CASES[1, x] for x in (1, 2, 5, 10)] == [4, 7, 16, 29]
    assert [CASES[3, x] for x in (1, 2, 5, 10)] == [4, 6, 14, 28]
    assert [CASES[4, x] for x in (1, 2, 5, 10)] == [3, 7, 15, 29]
    for (tap, x), k in CASES.items():
        early = [n for n, _ in pipes(tap, x, k) if abs(sum(v for _, v in pipes(tap, x, n)) - TRUE[tap](x)) < NEAR]
        assert early == [k]
        if tap > 1:
            assert x**(k + 2) / factorial(k + 2) < NEAR <= x**k / factorial(k)
    table = [(1, 1), (-12.5, -11.5), (26.0417, 14.5417), (-21.7014, -7.1597)]
    table += [(9.6881, 2.5284), (-2.6911, -.1627), (.5097, .3469), (-.07, .2769), (.0073, .2842), (-.0006, .2836)]
    total = 0
    for (_, v), row in zip(pipes(3, 5, 18), table, strict=True):
        total += v
        assert (round(v, 4), round(total, 4)) == row
    for x in (1, 2, 5, 10):
        k = CASES[1, x] + 1
        assert x / (k + 1) < 1 / 3 and exp(x) - sum(v for _, v in pipes(1, x, k - 1)) < 1.5 * x**k / factorial(k)
    assert round(exp(10)) == 22026 and round(cos(5), 2) == .28 and round(sin(10), 2) == -.54
    assert list(RULE.values()) == [0, 6.9, 11, 13.9, 16.1, 17.9, 19.5, 20.8, 22, 23]
    assert round(10 * sinh(2), 1) == 36.3 and [round(5 * (cosh(x / 5) - 1), 1) for x in (0, 2.5, 5, 7.5, 10)] == [0, .6, 2.7, 6.8, 13.8]
    assert [round(5 * (cosh(2) - 1) * (x / 10)**2, 1) for x in (0, 2.5, 5, 7.5, 10)] == [0, .9, 3.5, 7.8, 13.8]
    for half, part in ((10, .197), (17, .244)):
        a = hang(half, 10 * sinh(2))
        assert round((cosh(half / 2 / a) - 1) / (cosh(half / a) - 1), 3) == part
    assert round(log(1000) / log(2), 2) == 9.97 and [round(log(n), 3) for n in (2, 3, 4, 6, 8, 9)] == [.693, 1.099, 1.386, 1.792, 2.079, 2.197]
    assert round(2 * 1.099, 3) == 2.198
    assert round(10**3 / 6, 1) == 166.7 and round(10**10 / factorial(10)) == 2756 and round(exp(-10), 6) == .000045
    assert [round(pi / 4 + k * pi, 3) for k in range(4)] == [.785, 3.927, 7.069, 10.21]
    assert int(100 / (2 * pi)) == 15 and round(100 - 30 * pi, 2) == 5.75 and round(cos(100), 3) == .862 and round(sin(100), 3) == -.506
    assert abs(atan(1) + atan(1 / 2) + atan(1 / 3) - pi / 2) < 1e-12 and (round(e**pi, 2), round(pi**e, 2)) == (23.14, 22.46)
    assert [round(20 + 70 * exp(-k / 20), 1) for k in range(3)] == [90, 86.6, 83.3]
