"""The numbers of the workshop of A1 9: sixty beans, five houses in a row, a lamp, and nine puzzles."""
from fractions import Fraction as F
from math import cos, exp, log, pi, sqrt
from random import Random

BEANS, SEED = 60, 14
WIRES = [(0, 1), (1, 2), (2, 3), (3, 4)]
CLOSER = (0, 4)
SPARE = [(0, 2), (1, 3), (0, 3), (0, 4), (1, 4), (2, 4)]  # the last two are the mirror images of 1 to 4 and 1 to 3


def expected(rounds, stay=F(1, 2), start=(BEANS, 0, 0)):
    out = [[F(v) for v in start]]
    for _ in range(rounds):
        x = out[-1]
        out.append([stay * x[i] + (1 - stay) * x[i - 1] for i in range(3)])
    return out


def evening(rounds, beans=BEANS, seed=SEED):
    """Each bean obeys its own coin. Bean 0 is red."""
    coin, place = Random(seed), [0] * beans
    out = [([beans, 0, 0], 0)]
    for _ in range(rounds):
        place = [(p + (coin.random() < .5)) % 3 for p in place]
        out.append(([place.count(k) for k in range(3)], place[0]))
    return out


def houses(rounds, wires=WIRES, share=F(1, 5)):
    out = [[F(100), F(0), F(0), F(0), F(0)]]
    for _ in range(rounds):
        old, new = out[-1], out[-1][:]
        for i, j in wires:
            new[i] -= share * (old[i] - old[j])
            new[j] += share * (old[i] - old[j])
        out.append(new)
    return out


def rounds_until(wires, gap=1):
    x, k = houses(0, wires)[0], 0
    x = [float(v) for v in x]
    while max(x) - min(x) >= gap:
        y = x[:]
        for i, j in wires:
            y[i] -= .2 * (x[i] - x[j])
            y[j] += .2 * (x[i] - x[j])
        x, k = y, k + 1
    return k


def second(wires):
    """The second eigenvalue of L: the power method for 10 I - L on the vectors with the sum 0."""
    v = [2.1, 1., .2, -1.4, -1.9]
    for _ in range(4000):
        w = [10 * a for a in v]
        for i, j in wires:
            w[i] -= v[i] - v[j]
            w[j] += v[i] - v[j]
        m = sum(w) / 5
        w = [a - m for a in w]
        size = sqrt(sum(a * a for a in w))
        v = [a / size for a in w]
    return sum((v[i] - v[j]) ** 2 for i, j in wires)


LAMP = (-.15, 1.5)


def lamp(t, a=LAMP[0], b=LAMP[1]):
    return exp(a * t) * cos(b * t), exp(a * t)


def one(x):
    return [round(float(v), 1) for v in x]


if __name__ == '__main__':
    e = expected(11)
    assert [one(e[k]) for k in (1, 2, 5, 8, 11)] == [[30, 30, 0], [15, 30, 15], [20.6, 18.8, 20.6], [19.9, 20.2, 19.9], [20, 20, 20]]
    assert e[3] == [15, F(45, 2), F(45, 2)]
    late = expected(6, start=(0, 0, BEANS))[6]
    assert max(abs(v - 20) for v in late) < 1
    assert expected(3, stay=F(0))[3] == e[0]  # all go on: one heap that runs round
    assert one(expected(60, stay=F(3, 4))[60]) == [20, 20, 20]  # a bean that likes one side
    night = evening(12)
    table = {0: (60, 0, 0, 1), 1: (29, 31, 0, 2), 2: (13, 31, 16, 3), 3: (16, 21, 23, 1),
             5: (17, 22, 21, 3), 8: (20, 20, 20, 1), 9: (23, 17, 20, 2), 11: (26, 23, 11, 2)}
    assert all((*night[k][0], night[k][1] + 1) == v for k, v in table.items())
    assert 3 < sqrt(BEANS * F(2, 9)) < 4  # the usual distance from 20
    coins = [F(k, 4) for k in range(4)]
    half = [(a, b, c) for a in coins for b in coins for c in coins if 1 / (1 - b) == 1 / (1 - a) + 1 / (1 - c)]
    assert half == [(0, F(1, 2), 0), (F(1, 2), F(3, 4), F(1, 2))]

    h = houses(20)
    assert [one(h[k]) for k in (1, 2, 3)] == [[80, 20, 0, 0, 0], [68, 28, 4, 0, 0], [60, 31.2, 8, .8, 0]]
    assert one(h[4]) == [54.2, 32.3, 11.2, 2.1, .2] and one(h[20]) == [27.4, 24.5, 19.9, 15.4, 12.7]
    assert all(sum(x) == 100 for x in h)
    assert (round(second(WIRES), 2), rounds_until(WIRES)) == (.38, 54)
    pipes = [(round(second(WIRES + [w]), 2), rounds_until(WIRES + [w])) for w in SPARE]
    assert pipes == [(.52, 36), (.7, 31), (.83, 20), (1.38, 14), (.83, 26), (.52, 40)]

    assert round(3 * 2 * pi / 10, 3) == 1.885 and .299 < log(20) / 10 < .3

    # the puzzles
    q = (F(4, 7), F(3, 7))
    assert F(7, 10) * q[0] + F(4, 10) * q[1] == q[0] and 7 * q[0] == 4
    an, binh, chi = F(1, 5), F(2, 5), F(2, 5)
    assert (chi / 2, an + chi / 2, binh) == (an, binh, chi)
    assert (round(exp(-2), 3), round(exp(-5), 3)) == (.135, .007)
    assert round(.612 + .388, 3) == 1
    print('all numbers of the workshop agree')
