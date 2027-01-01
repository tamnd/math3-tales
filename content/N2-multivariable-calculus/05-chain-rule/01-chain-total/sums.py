"""The numbers of N2 5.1: a cabin that moves, a cold that stays, and a spring where two slopes do not know the way between them."""
from fractions import Fraction as F


def place(t):
    """Where cabin 1 is after t minutes, in hundreds of metres to the east and to the north of the lower station."""
    return 2 * t, 3 * t * t


def warmth(x, y):
    return 12 - F(1, 10) * x * y


def slopes(x, y):
    """Degrees for each hundred metres to the east and to the north."""
    return F(-1, 10) * y, F(-1, 10) * x


def velocity(t):
    return 2, 6 * t


def spring(x, y):
    return 12 - (F(x) ** 2 * y / (F(x) ** 2 + F(y) ** 2) if (x, y) != (0, 0) else 0)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


HERE, GRAD, MOVE = place(1), slopes(*place(1)), velocity(1)
RATE = dot(GRAD, MOVE)
TIMES = [F(0), F(1, 2), F(1), F(3, 2)]
STEPS = []  # step in minutes, true change, predicted change, mistake
for h in (F(1, 2), F(1, 10), F(1, 100)):
    true = warmth(*place(1 + h)) - warmth(*HERE)
    STEPS.append((h, true, RATE * h, true - RATE * h))

if __name__ == '__main__':
    assert [place(t) for t in TIMES] == [(0, 0), (1, F(3, 4)), (2, 3), (3, F(27, 4))]
    assert [warmth(*place(t)) for t in TIMES] == [12, F('11.925'), F('11.4'), F('9.975')]
    assert GRAD == (F('-0.3'), F('-0.2')) and MOVE == (2, 6)
    assert GRAD[0] * MOVE[0] == F('-0.6') and GRAD[1] * MOVE[1] == F('-1.2') and RATE == F('-1.8')
    # the second way: the formula 12 - 0.6 t^3 of the cabin, and a small step to both sides
    assert all(warmth(*place(t)) == 12 - F('0.6') * t ** 3 for t in TIMES)
    d = F(1, 1000)
    assert abs((warmth(*place(1 + d)) - warmth(*place(1 - d))) / (2 * d) - RATE) < F(1, 10 ** 5)
    assert STEPS[0][1:] == (F('-1.425'), F('-0.9'), F('-0.525'))
    assert STEPS[1][1:] == (F('-0.1986'), F('-0.18'), F('-0.0186'))
    assert STEPS[2][1:] == (F('-0.0181806'), F('-0.018'), F('-0.0001806'))
    assert [-m / h for h, _, _, m in STEPS] == [F('1.05'), F('0.186'), F('0.01806')]
    # Oliver: both slopes added, times the whole speed
    speed = (MOVE[0] ** 2 + MOVE[1] ** 2) ** .5
    assert round(speed, 1) == 6.3 and round(.5 * speed, 1) == 3.2
    # cabin 2 in the same place with the velocity (2, -3)
    assert dot(GRAD, (2, -3)) == 0
    # the two sources of the mistake of one hundredth of a minute
    x, y = place(F(101, 100))
    dx, dy = x - 2, y - 3
    assert (dx, dy) == (F('0.02'), F('0.0603'))
    first, second = F('-0.2') * (dy - F('0.06')), -dx * dy / 10
    assert first == F('-0.00006') and second == F('-0.0001206') and first + second == STEPS[2][3]
    assert warmth(x, y) - warmth(*HERE) == dot(GRAD, (dx, dy)) + second
    # the two mistakes beside the move and the step
    move = float(dx * dx + dy * dy) ** .5
    assert round(move, 3) == .064 and round(move / .01, 1) == 6.4 and round(float(-second) / move, 4) == .0019
    # the spring
    assert all(spring(F(k, 10), 0) == spring(0, F(k, 10)) == 12 for k in range(6))
    assert [spring(F(1, n), F(1, n)) for n in (1, 10, 100)] == [F('11.5'), F('11.95'), F('11.995')]
    assert all(12 - spring(t, t) == t / 2 for t in (F(1), F(1, 10), F(1, 7)))
    # the product rule on x y
    assert HERE[1] * MOVE[0] + HERE[0] * MOVE[1] == 18 == 6 * 3
    # think about it: back with the same speed, and a cabin that stands
    assert dot(GRAD, (-2, -6)) == F('1.8') and dot(GRAD, (0, 0)) == 0
    assert dot(slopes(1, F(3, 4)), velocity(F(1, 2))) == F('-0.45') == F('-1.8') / 4
    print('ok')
