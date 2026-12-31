"""The numbers of F1 11.4: tickets (coins, children), the cross products, the sums and the ticket in the middle."""


def same(p, q):
    return p[0] * q[1] == p[1] * q[0]


def cheaper(p, q):
    return p[0] * q[1] < p[1] * q[0]


def plus(p, q):
    return p[0] * q[1] + p[1] * q[0], p[1] * q[1]


def times(p, q):
    return p[0] * q[0], p[1] * q[1]


def mix(p, q):
    """The way of Oliver."""
    return p[0] + q[0], p[1] + q[1]


if __name__ == '__main__':
    half, third = (1, 2), (1, 3)
    assert all(same(half, (k, 2 * k)) for k in range(1, 6)) and cheaper((2, 5), half) and 2 * 2 == 4 < 1 * 5
    assert all(same((0, 0), p) for p in (half, third, (5, 1))) and not same(half, third)
    assert plus((5, 0), (5, 0)) == (0, 0) and not any(same((5, 0), (a, b)) for a in range(9) for b in range(1, 9))
    assert mix(half, third) == (2, 5) and mix((2, 4), third) == (3, 7) and not same((2, 5), (3, 7)) and (2 * 7, 5 * 3) == (14, 15)
    assert cheaper((2, 5), half) and cheaper((3, 7), half)
    assert plus(half, third) == (5, 6) and plus((2, 4), third) == (10, 12) and same((5, 6), (10, 12))
    assert times((2, 3), half) == (2, 6) and times(half, (2, 1)) == (2, 2) and same((2, 2), (1, 1))
    assert same((6, 12), half) and same((8, 12), (2, 3)) and cheaper(half, (7, 12)) and cheaper((7, 12), (2, 3))
    assert same((12, 24), half) and same((14, 24), (7, 12)) and cheaper(half, (13, 24)) and cheaper((13, 24), (7, 12))
    tickets = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if b]
    assert all(same(plus(p, q), plus(r, q)) and same(times(p, q), times(r, q)) for p in tickets for r in tickets if same(p, r) for q in tickets)
    assert cheaper((3, 7), (4, 9)) and (3 * 9, 4 * 7) == (27, 28)
    assert plus(half, (1, 4)) == (6, 8) and plus((2, 4), (1, 4)) == (12, 16) and same((6, 8), (12, 16)) and same((6, 8), (3, 4))
    assert same((28, 70), (2, 5)) and same((30, 70), (3, 7)) and cheaper((2, 5), (5, 12)) and cheaper((5, 12), (3, 7))
    assert same((2, 5), plus(third, (1, 15)))
    print('ok')
