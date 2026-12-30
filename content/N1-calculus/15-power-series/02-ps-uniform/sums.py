"""The numbers of N1 15.2: how many wicks bring the height to within a hair, at one mark and behind a rope."""
from fractions import Fraction as F
from math import factorial

HAIR = F(1, 1000)


def rest(x, wicks):
    """What is still missing at mark x after so many wicks, if each label is 1."""
    return F(x) ** wicks / (1 - F(x))


def need(x, hair=HAIR):
    """The smallest number of wicks for which no more than a hair is missing."""
    k, r, x = 0, 1 / (1 - float(x)), float(x)
    while r > hair:
        k, r = k + 1, r * x
    return k


def e_rest(wicks):
    """A bound for the labels 1/n! behind a rope at 1: the next share, divided by 1 - ratio."""
    return F(1, factorial(wicks)) / (1 - F(1, wicks + 1))


NEED = {x: need(x) for x in (.5, .9, .95, .99, .999)}

if __name__ == '__main__':
    assert NEED == {.5: 11, .9: 88, .95: 194, .99: 1146, .999: 13809}
    for x in (F(1, 2), F(9, 10), F(99, 100)):
        k = need(x)
        assert rest(x, k) <= HAIR < rest(x, k - 1)
        assert sum(x ** n for n in range(30)) + rest(x, 30) == 1 / (1 - x)
    assert 2 * F(1, 2 ** 11) == F(1, 1024) and rest(F(1, 2), 10) == F(1, 512)
    # Oliver's answer to 88 wicks: he stands at 88/89
    x = F(88, 89)
    assert 1 / (1 - x) == 89 and 88 < 89 and round(float(89 - rest(x, 88)), 1) == 56.1 and round(88 / 89, 3) == .989
    assert all(1 / (1 - F(k, k + 1)) == k + 1 and rest(F(k, k + 1), k) >= 1 for k in range(1, 60))
    # behind the rope at 0.9 the rope is the worst mark, on the left too
    marks = [F(j, 100) for j in range(-90, 91)]
    assert all(abs(x) ** 88 / (1 - x) <= rest(F(9, 10), 88) for x in marks)
    # the lamp 1/n! with a rope at 1, for six digits
    assert f'{float(e_rest(10)):.2g}' == '3e-07' and f'{float(e_rest(9)):.2g}' == '3.1e-06'
    assert [k for k in range(2, 14) if e_rest(k) <= F(1, 10 ** 6)][0] == 10
    assert need(.9, 1e-6) == 153 and need(.5, 1e-6) == 21
    # the lamp 1/n^2 may have its rope at the edge: the rest after wick k is less than 1/k
    assert all(sum(F(1, n * n) for n in range(k + 1, 4 * k)) < F(1, k) for k in (1, 5, 40))
    # the answers
    assert 7 == need(.5, .02) and rest(F(1, 2), 7) == F(1, 64) and rest(F(1, 2), 6) == F(1, 32)
    assert (F(7, 10) + 1) / 2 == F(85, 100)
    print('ok')
