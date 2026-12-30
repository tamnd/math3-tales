"""The numbers of the workshop A1 3.9: the five wishes, the leaning window and the scissors, the biscuit with a bite, the puzzles."""
from fractions import Fraction as F

HOUSE = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
MIRROR, SLEEP, WIND = ((-1, 0), (0, 1)), ((0, -1), (1, 0)), ((1, 1), (0, 2))
NEXT = tuple((x + 2, y) for x, y in HOUSE)  # wish 4: two steps to the right
ROOF = ((0, 0), (2, 0), (2, 1), (1, 3), (0, 1))  # wish 5: only the tip of the roof is higher
WINDOW = ((6, 3), (2, 4))  # the machine of the scissors: its columns are (6, 2) and (3, 4)
I, TURN, OVER = ((1, 0), (0, 1)), ((0, -1), (1, 0)), ((-1, 0), (0, 1))
SCALES = ((1, 2, 5), (4, 3, 2))  # kilograms and coins, from tale 3.1


def mul(a, b):
    assert len(a[0]) == len(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def go(m, p):
    return tuple(sum(a * b for a, b in zip(row, p, strict=True)) for row in m)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def area(corners):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(corners, corners[1:] + corners[:1], strict=True))) / F(2)


def positions():
    """Each position of the biscuit with one shortest list of moves: T is a quarter turn to the left, F turns it over."""
    found, queue = {I: ''}, [I]
    for m in queue:
        for name, step in (('T', TURN), ('F', OVER)):
            n = mul(step, m)  # the new move is done last, so it stands on the left
            if n not in found:
                found[n] = found[m] + name
                queue.append(n)
    return found


if __name__ == '__main__':
    assert [go(MIRROR, p) for p in HOUSE] == [(0, 0), (-2, 0), (-2, 1), (-1, 2), (0, 1)]
    assert [go(SLEEP, p) for p in HOUSE] == [(0, 0), (0, 2), (-1, 2), (-2, 1), (-1, 0)]
    assert [go(WIND, p) for p in HOUSE] == [(0, 0), (2, 0), (3, 2), (3, 4), (1, 2)]
    assert NEXT == ((2, 0), (4, 0), (4, 1), (3, 2), (2, 1)) and (0, 0) not in NEXT
    # in wish 5 the ground and the left wall fix both columns, and then the tip must be (1, 2)
    assert go(I, (1, 2)) == (1, 2) != ROOF[3]
    assert (abs(det(MIRROR)), abs(det(SLEEP)), det(WIND)) == (1, 1, 2)
    # the scissors
    corners = ((0, 0), (6, 2), (9, 6), (3, 4))
    assert area(corners) == 18 == det(WINDOW) == 6 * 4 - 3 * 2
    after1 = ((3, 1), (9, 3), (9, 6), (3, 4))  # the triangle (0,0), (3,1), (3,4) moved by (6, 2)
    assert [(x + 6, y + 2) for x, y in ((0, 0), (3, 1), (3, 4))] == [(6, 2), (9, 3), (9, 6)]
    after2 = ((3, 3), (9, 3), (9, 6), (3, 6))  # the triangle (3,1), (9,3), (3,3) moved up by 3
    assert [(x, y + 3) for x, y in ((3, 1), (9, 3), (3, 3))] == [(3, 4), (9, 6), (3, 6)]
    assert area(after1) == area(after2) == 18 == 6 * 3
    step1 = mul(WINDOW, ((1, F(-1, 2)), (0, 1)))  # column 2 take away half of column 1
    assert step1 == ((6, 0), (2, 3))
    assert mul(step1, ((1, 0), (F(-2, 3), 1))) == ((6, 0), (0, 3))
    a, b, c, d = 6, 3, 2, 4
    assert a * (d - F(b * c, a)) == a * d - b * c
    # the biscuit: the bite starts at the upper right corner (1, 1)
    bite = (1, 1)
    assert go(TURN, bite) == go(OVER, bite) == (-1, 1) and det(OVER) == -1  # the same corner, but the other side is up
    turn_over, over_turn = mul(OVER, TURN), mul(TURN, OVER)
    assert turn_over == ((0, 1), (1, 0)) and go(turn_over, bite) == (1, 1)
    assert over_turn == ((0, -1), (-1, 0)) and go(over_turn, bite) == (-1, -1)
    p = positions()
    assert len(p) == 8 and max(map(len, p.values())) == 3 and len({(go(m, bite), det(m)) for m in p}) == 8
    back = mul(OVER, mul(TURN, OVER))
    assert mul(back, TURN) == I == mul(TURN, back) and go(back, bite) == (1, -1)
    assert mul(TURN, mul(TURN, TURN)) == back and mul(OVER, OVER) == I
    # puzzle 2: machines that undo themselves
    for m in (OVER, ((0, 1), (1, 0)), ((-1, 0), (0, -1)), ((1, 1), (0, -1))):
        assert mul(m, m) == I
    # puzzle 5: the card and the rest
    low, up = ((1, 0), (3, 1)), ((2, 1), (0, 4))
    assert go(low, (5, 4)) == (5, 19) and go(up, (2, 1)) == (5, 4) and mul(low, up) == ((2, 1), (6, 7))
    assert go(((2, 1), (6, 7)), (2, 1)) == (5, 19)
    # puzzle 7: five places with three roads each
    assert 5 * 3 % 2 == 1
    # puzzle 8: home after six runs
    m, x, way = ((0, -1), (1, 1)), (1, 0), []
    for _ in range(6):
        x = go(m, x)
        way.append(x)
    assert way == [(0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1), (1, 0)]
    # puzzle 9: two orders with one weight and one price
    assert go(SCALES, (0, 18, 0)) == go(SCALES, (11, 0, 5)) == (36, 54)
    print('all sums agree')
