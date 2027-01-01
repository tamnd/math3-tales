"""The numbers of N2 2.3: the dream of the endless herd, the folded map, the rings picked from it, and five meadows."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt
from random import Random

SHEET = 256  # steps, the side of the map; the middle post is in its middle
BUSY = (42, 54)  # a place at which the goat of the third evening comes by again and again
OTHER = (-44, -34)
SEED = 118


def wander(n=2000):
    """The rings of the third evening. Alice sees no rule; the program needs one."""
    dice, rings = Random(SEED), []
    for k in range(1, n + 1):
        mood = dice.randrange(3)
        if mood == 0:
            far, turn = 42 * dice.random() / (k / 3) ** .25, 2 * pi * dice.random()
            x, y = BUSY[0] + far * cos(turn), BUSY[1] + far * sin(turn)
        elif mood == 1:
            far, turn = 44 * dice.random() / (k / 3 + 1) ** .1, 2 * pi * dice.random()
            x, y = OTHER[0] + far * cos(turn), OTHER[1] + far * sin(turn)
        else:
            far, turn = 97 * sqrt(dice.random()), 2 * pi * dice.random()
            x, y = far * cos(turn), far * sin(turn)
        rings.append((x, y))
    return rings


def squares(place, folds):
    """The squares (left, lower, side) with this place in them, after 0, 1, 2 and more folds."""
    x, y, side = -SHEET // 2, -SHEET // 2, F(SHEET)
    out = [(F(x), F(y), side)]
    for _ in range(folds):
        x, y, side = out[-1]
        side /= 2
        out.append((x + side * (place[0] >= x + side), y + side * (place[1] >= y + side), side))
    return out


def inside(p, square):
    x, y, side = square
    return x <= p[0] <= x + side and y <= p[1] <= y + side


def pick(rings, nest):
    """One ring from each square, always with a larger number than the one before."""
    numbers, k = [], 0
    for square in nest:
        k = next(m for m in range(k + 1, len(rings) + 1) if inside(rings[m - 1], square))
        numbers.append(k)
    return numbers


RINGS = wander()
NEST = squares(BUSY, 6)
PICKED = pick(RINGS, NEST[1:])
COUNTS = {name: sum(a * x > 0 and b * y > 0 for x, y in RINGS[:100]) for name, a, b in (('NE', 1, 1), ('NW', -1, 1), ('SW', -1, -1), ('SE', 1, -1))}


def diagonal(folds):
    return SHEET / 2 ** folds * sqrt(2)


if __name__ == '__main__':
    # the dream: one sheep in each small square at most
    assert 200 * 2 == 400 and 400 * 400 == 160000 and round(hypot(.5, .5), 2) == .71 and .5 ** 2 + .5 ** 2 < 1
    # the map
    assert all(hypot(*p) < 100 for p in RINGS) and sum(COUNTS.values()) == 100
    assert COUNTS == {'NE': 41, 'NW': 9, 'SW': 42, 'SE': 8} and PICKED == [5, 7, 11, 16, 67, 114]
    assert [float(F(SHEET, 2 ** j)) for j in (1, 2, 3, 8, 12)] == [128, 64, 32, 1, .0625]
    assert [round(diagonal(j), 2) for j in (1, 2, 3, 8, 12)] == [181.02, 90.51, 45.25, 1.41, .09]
    # the picked rings: from number j on they are in square j, so they are no farther apart than its diagonal
    for j, _ in enumerate(PICKED):
        late = [RINGS[k - 1] for k in PICKED[j:]]
        assert all(hypot(p[0] - q[0], p[1] - q[1]) <= diagonal(j + 1) for p in late for q in late)
    # Oliver's two lists: the goat goes to and fro between (40, 30) and (-40, -30)
    assert hypot(40 - 40, 30 + 30) == 60 and hypot(40 + 40, -30 + 30) == 80
    # the meadows from which a bell can get away
    assert all(hypot(k + 1 - k, 0) == 1 for k in range(1, 9)) and all(F(k) * F(100, k) == 100 for k in range(1, 50))
    assert hypot(60, 80) == 100
    # finitely many of the discs with the radii 100 (1 - 1/k) miss a place of the open meadow
    for n in (2, 10, 1000):
        largest = 100 * (1 - F(1, n))
        assert largest < (largest + 100) / 2 < 100
    assert 100 * (1 - F(1, 2)) == 50 and 100 * (1 - F(1, 4)) == 75 and 100 * (1 - F(1, 10)) == 90
    # the questions
    assert [round(cos(pi * k)) for k in (1, 2, 3, 4)] == [-1, 1, -1, 1]
    print('ok')
