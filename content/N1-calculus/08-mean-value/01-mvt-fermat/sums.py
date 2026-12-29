"""The numbers of N1 8.1: the box from one sheet of tin, 30 by 30 centimetres.

Run: python3 sums.py
"""
SIDE = 30
WHOLE = [1, 2, 3, 4, 5, 6, 7, 10]


def box(x, a=SIDE, b=SIDE):
    """The soup in cubic centimetres, when a square with the side x is cut from each corner of a sheet of a by b."""
    return x*(a-2*x)*(b-2*x)


def slope(x, a=SIDE, b=SIDE):
    """How fast the soup grows, in cubic centimetres for each centimetre."""
    return 12*x*x-4*(a+b)*x+a*b


if __name__ == '__main__':
    assert [box(x) for x in WHOLE] == [784, 1352, 1728, 1936, 2000, 1944, 1792, 1000]
    assert box(14) == 56 and box(15) == 0 and box(.1) < 100
    # Alice's test with a millimetre
    assert round(box(3.1)-box(3)) == 28 and round(box(3)-box(2.9)) == 30
    assert abs(box(4.9)-1999.396) < 1e-9 and abs(box(5.1)-1999.404) < 1e-9
    assert box(5.2) < 1998 and box(5.2) > 1997 and box(4.8) > 1997
    # level places: five and fifteen, and no other
    assert slope(5) == slope(15) == 0 and slope(3) == 288 and abs(slope(3)-(30-6)*(30-18)) < 1e-9
    assert all(abs(slope(x)-(30-2*x)*(30-6*x)) < 1e-9 for x in (0, 1, 4.2, 9, 14))
    assert all(box(i/100) <= box(5) for i in range(1501))
    # the short shears: the best is at the edge, and it is not level there
    assert max(box(i/100) for i in range(401)) == box(4) and slope(4) == 132
    # the other sheet of the play and of the puzzle: 48 by 30, best at six
    assert box(6, 48, 30) == 3888 and slope(6, 48, 30) == 0 and max(box(i/10, 48, 30) for i in range(151)) == 3888 and box(5, 48, 30) == 3800
    # puzzles: a rope of 20 metres round three sides of a bed for hens; x^3-3x on [0, 3]
    assert max((20-2*x)*x for x in range(11)) == 50 == (20-2*5)*5
    f = lambda x: x**3-3*x  # noqa: E731
    assert [f(0), f(1), f(3)] == [0, -2, 18]
    # soup: four mouths and one old driver
    assert box(5)+box(10) == 3000
    print('ok')
