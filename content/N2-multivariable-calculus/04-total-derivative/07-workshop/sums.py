"""The numbers of the workshop of N2 Chapter 4: the stacks of coins, the three fogs, the three boards, the balloon, and the puzzles."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt

# the fogs: two directions and the two slopes that were measured
FOGS = [(((1, 0), 120), ((0, 1), 160)), (((1, 0), 50), ((-1, 1), 0)), (((1, 0), 0), ((F(3, 5), F(4, 5)), -80))]
FOUND = [(120, 160), (50, 50), (0, -100)]
BOARDS = [(2, 1), (2, -1), (1, -1)]


def snow(x, y):
    """The snow slope of tale 4.3: one unit to the side is 10 metres, and the height is in metres."""
    return x * y


def quotient(a, b, h, k):
    """The gap of the board with the tilts a and b at the stake (-1, 2), divided by the distance."""
    return abs(snow(-1 + h, 2 + k) + 2 - a * h - b * k) / hypot(h, k)


def most(a, b, d):
    """The largest quotient on the circle with the radius d."""
    return max(quotient(a, b, d * cos(pi * i / 360), d * sin(pi * i / 360)) for i in range(720))


def jacobi(f, place):
    """The Jacobian matrix, calculated with small steps."""
    t, rows = 1e-5, []
    for i in range(len(f(*place))):
        row = []
        for j in range(len(place)):
            up, down = ([v + s * t * (j == m) for m, v in enumerate(place)] for s in (1, -1))
            row.append(round((f(*up)[i] - f(*down)[i]) / (2 * t), 5))
        rows.append(row)
    return rows


if __name__ == '__main__':
    # the board on coins: 20 cm long and wide, 2 cm higher in the east and 4 cm higher in the north
    assert F(2, 20) * 20 + F(4, 20) * 20 == 6 and F(4, 20) / F(2, 20) == 2
    # the middle of the board is on the line between the stacks, and the pencil of Figure 1 can roll to the south
    assert (10, 10) == ((20 + 0) / 2, (0 + 20) / 2) and F(1, 10) * 2 + F(2, 10) * -1 == 0
    for (one, two), (p, q) in zip(FOGS, FOUND, strict=True):
        for (u, v), number in (one, two):
            assert p * u + q * v == number
    assert hypot(120, 160) == 200 and round(hypot(50, 50), 1) == 70.7
    # the three boards at (-1, 2)
    for a, b in BOARDS:
        print((a, b), [round(quotient(a, b, t, t), 4) for t in (.1, .01)], [round(most(a, b, d), 3) for d in (1, .1, .01)])
    assert [round(quotient(2, -1, t, t), 3) for t in (.1, .01)] == [.071, .007]
    assert [round(quotient(2, 1, t, t), 2) for t in (.1, .01)] == [1.34, 1.41]
    assert [round(quotient(1, -1, t, t), 2) for t in (.1, .01)] == [.78, .71]
    assert [round(most(2, -1, d), 4) for d in (1, .1, .01)] == [.5, .05, .005] and round(most(0, 0, .01), 2) == 2.24
    # the puzzles
    assert jacobi(lambda x, y: [x * x * y], (3, 2)) == [[12, 9]]
    assert F(3, 5) * 100 + F(4, 5) * 50 == 100 and 3 * 100 + 4 * 50 == 500
    assert jacobi(lambda x, y: [sqrt(9 - x * x - y * y)], (1, 2)) == [[-.5, -1]]
    assert jacobi(lambda x, y, z: [x * y, y * z], (1, 2, 3)) == [[2, 1, 0], [0, 3, 2]]
    m = jacobi(lambda x, y: [x * x - y * y, 2 * x * y], (1, 1))
    assert m == [[2, -2], [2, 2]] and m[0][0] * m[1][1] - m[0][1] * m[1][0] == 8 and round(hypot(2, 2), 2) == 2.83
    assert all(abs(h * k) <= (h * h + k * k) / 2 for h in (-.3, .1, .2) for k in (-.1, .3))
    assert 200 - 200 == 0 and round(hypot(200, 200)) == 283
    assert jacobi(lambda x, y, z: [50 - 3 * (x * x + y * y + z * z)], (1, 2, 2)) == [[-6, -12, -12]] and sqrt(36 + 144 + 144) == 18 and 50 - 3 * 9 == 23
    print('sums 4.7: all right')
