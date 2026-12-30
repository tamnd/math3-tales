"""The numbers of A1 2.1: two weighings, five guesses, two pictures, and three pairs of lines."""
A, B = ((1, 1), (2, 1)), (10, 16)
SOLUTION = (6, 4)
GUESSES = [(5, 5), (7, 3), (7, 2), (8, 0), (6, 4)]


def weigh(x, y, rows=A):
    """What the scales show if a sack of tea has x kilograms and a sack of cinnamon has y."""
    return tuple(a * x + b * y for a, b in rows)


def solve(rows, right):
    """The only solution of two equations, or None."""
    (a, b), (c, d) = rows
    det = a * d - b * c
    return ((right[0] * d - b * right[1]) / det, (a * right[1] - c * right[0]) / det) if det else None


if __name__ == '__main__':
    # the table of guesses
    assert [weigh(*g) for g in GUESSES] == [(10, 15), (10, 17), (9, 16), (8, 16), (10, 16)]
    assert solve(A, B) == SOLUTION and weigh(*SOLUTION) == B
    # Oliver's line: one step to the right, one step down. Alice's line: one to the right, two down
    assert all(weigh(x, 10 - x)[0] == 10 for x in range(11))
    assert [16 - 2 * x for x in (5, 6, 7, 8)] == [6, 4, 2, 0]
    assert weigh(6.5, 3.5)[0] == 10
    # the walk: one kilogram of tea adds (1, 2), one kilogram of cinnamon adds (1, 1)
    tea, cinnamon = zip(*A, strict=True)
    assert tea == (1, 2) and cinnamon == (1, 1)
    assert tuple(6 * t for t in tea) == (6, 12) and tuple(6 * t + 4 * c for t, c in zip(tea, cinnamon, strict=True)) == B
    # the other second weighings, with two sacks of each kind
    twice = ((1, 1), (2, 2))
    assert solve(twice, (10, 20)) is None
    assert all(weigh(x, 10 - x, twice) == (10, 20) for x in range(11))  # 20: each place on the line fits. 21: no place
    # the curve x y = 24 meets Oliver's line in two points
    assert [x for x in range(1, 10) if x * (10 - x) == 24] == [4, 6]
    # think about it: the notebook says 2 teas and 3 cinnamons; a pair (a, 4) on both lines
    assert weigh(6, 4, ((2, 3),)) == (24,)
    # think about it: the first weighing is 11 and not 10: both lines are needed again
    assert solve(A, (11, 16)) == (5, 6)
    print('ok')
