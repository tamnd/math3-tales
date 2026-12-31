"""The numbers of F1 11.3: pages (has, owes), the cross sums, sums and products."""


def same(p, q):
    return p[0] + q[1] == p[1] + q[0]


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def times(p, q):
    return p[0] * q[0] + p[1] * q[1], p[0] * q[1] + p[1] * q[0]


if __name__ == '__main__':
    cat = [(2, 5), (3, 6), (8, 11), (0, 3), (4, 7)]
    assert all(same(p, q) for p in cat for q in cat) and 2 + 7 == 5 + 4 == 9
    assert plus((2, 5), (7, 7)) == plus((4, 7), (5, 5)) == (9, 12)
    assert plus((2, 5), (9, 9)) == (11, 14) and plus((4, 9), (5, 5)) == (9, 14) and 4 + 5 <= 9 + 2
    assert plus((2, 5), (6, 2)) == (8, 7) and plus((0, 3), (4, 0)) == (4, 3) and same((8, 7), (4, 3))
    assert plus((2, 5), (5, 2)) == (7, 7) and same((7, 7), (0, 0)) and same(plus((0, 3), (5, 0)), (2, 0))
    assert times((0, 2), (0, 3)) == (6, 0) and times((1, 3), (2, 5)) == (17, 11) and same((17, 11), (6, 0))
    assert same((4, 9), (0, 5)) and same(plus((4, 9), (6, 0)), (4, 3)) and 9 - 3 - 3 == 3
    evening = [(0, 3), (4, 3), (6, 2)]
    assert [a - b for a, b in evening] == [-3, 1, 4] and sum(a for a, _ in evening) == 10 and sum(b for _, b in evening) == 8
    assert 2 + 4 + 6 == 12 and 5 + 3 + 2 == 10
    pages = [(a, b) for a in range(5) for b in range(5)]
    for p in pages:
        for q in pages:
            for k in range(3):
                p2 = plus(p, (k, k))
                assert same(plus(p, q), plus(p2, q)) and same(times(p, q), times(p2, q)) and same(times(q, p), times(q, p2))
            x, y = p[0] - p[1], q[0] - q[1]
            assert same(p, q) == (x == y) and (p[0] + q[1] <= p[1] + q[0]) == (x <= y) and times(p, q)[0] - times(p, q)[1] == x * y
    assert same((3, 8), (10, 15)) and same((3, 8), (0, 5)) and not same((3, 8), (8, 3))
    assert times((1, 4), (5, 2)) == (13, 22) and 13 - 22 == -9
    print('ok')
