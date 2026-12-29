"""The numbers of A1 8.4: two clerks, three desks, ten passes, and two rooms with a door between them."""
A, P, BACK, D = ((2, 1), (1, 2)), ((1, 1), (1, -1)), ((.5, .5), (.5, -.5)), ((3, 0), (0, 1))
X = (3, 1)
ROOMS = ((.8, .2), (.2, .8))
WARM = (26, 10)


def go(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def mul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def passes(k):
    """The two parts after k passes, and the arrow that they make."""
    a, b = go(BACK, X)
    parts = int(a) * 3 ** k, int(b)
    return parts, go(P, parts)


def rooms(hours):
    v = WARM
    for _ in range(hours):
        v = go(ROOMS, v)
    return v


if __name__ == '__main__':
    assert go(BACK, X) == (2, 1) and go(A, X) == (7, 5) == go(P, (6, 1))
    assert mul(P, BACK) == ((1, 0), (0, 1)) and mul(A, P) == mul(P, D) == ((3, 1), (3, -1)) and mul(mul(P, D), BACK) == A
    # the clerks change seats and the baskets stay
    assert go(P, (2 * 1, 1 * 3)) == (5, -1)
    v = X
    for k in range(11):
        assert passes(k)[1] == v
        v = go(A, v)
    assert [passes(k) for k in (0, 1, 2)] == [((2, 1), (3, 1)), ((6, 1), (7, 5)), ((18, 1), (19, 17))]
    assert [passes(k) for k in (3, 10)] == [((54, 1), (55, 53)), ((118098, 1), (118099, 118097))]
    # two machines that have no inverse, one with and one without enough eigenvectors
    lay = ((0, 1), (0, 0))
    assert mul(lay, lay) == ((0, 0), (0, 0)) and go(((1, 0), (0, 0)), (0, 1)) == (0, 0)
    # the rooms: the mean stays, half the difference is multiplied by 0.6
    assert go(ROOMS, (1, 1)) == (1, 1) and abs(go(ROOMS, (1, -1))[0] - .6) < 1e-12
    assert [round(t, 1) for t in rooms(1)] == [22.8, 13.2] and [round(t, 1) for t in rooms(5)] == [18.6, 17.4]
    assert all(abs(rooms(k)[0] - 18 - 8 * .6 ** k) < 1e-9 for k in range(9)) and round(.6 ** 5, 3) == .078
    # think about it: numbers 2 and 5 with (1, 0) and (1, 1)
    q, qi = ((1, 1), (0, 1)), ((1, -1), (0, 1))
    assert mul(mul(q, ((2, 0), (0, 5))), qi) == ((2, 3), (0, 5)) and go(((2, 3), (0, 5)), (1, 1)) == (5, 5)
    print('ok')
