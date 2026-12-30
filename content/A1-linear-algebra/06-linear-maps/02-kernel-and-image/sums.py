"""The numbers of A1 6.2: a gate that forgets the height, and scales that add two weights."""


def T(v):
    """The flattening gate: it keeps right and forward, and it forgets the height."""
    return (v[0], v[1])


def S(v):
    """The scales: two apples, one number."""
    return v[0] + v[1]


def lay(v):
    """The gate that lays a flat drawing on the floor of a room."""
    return (v[0], v[1], 0)


MOUSE, CAT, LAMP = (3, 1, 0), (3, 1, 5), (3, 1, 2)
APPLES = [(150, 150), (100, 200), (180, 120), (250, 50)]


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def slope(p):
    """The slope of the polynomial with the coefficients p (constant first)."""
    return [k * c for k, c in enumerate(p)][1:]


if __name__ == '__main__':
    assert T(MOUSE) == T(CAT) == T(LAMP) == (3, 1)
    assert minus(CAT, MOUSE) == (0, 0, 5) and T((0, 0, 5)) == (0, 0)
    assert T((2, 0, 0)) == (2, 0) and T((0, 0, 2)) == (0, 0)
    assert all(S(a) == 300 for a in APPLES)
    assert [minus(a, APPLES[0]) for a in APPLES] == [(0, 0), (-50, 50), (30, -30), (100, -100)]
    assert all(S(minus(a, APPLES[0])) == 0 for a in APPLES)
    assert all(S((t, -t)) == 0 for t in range(-5, 6))
    assert S((120, 0)) == 120  # each reading is possible
    assert slope([0, 0, 1]) == slope([3, 0, 1]) == [0, 2]  # x^2 and x^2 + 3
    assert lay((0, 0)) == (0, 0, 0) and lay((2, 5)) == (2, 5, 0)
    # think about it: (x, y) -> (y, 0) has the same line as kernel and as image
    def N(v):
        return (v[1], 0)
    assert N((4, 0)) == (0, 0) and N((7, 4)) == (4, 0) and N(N((7, 4))) == (0, 0)
    # two pointers: x + y and y
    assert (S((180, 120)), 120) == (300, 120)
    print('A1 6.2: all sums are right')
