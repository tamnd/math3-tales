"""The numbers of F1 11.2: plus, the double steps and times, each from its two lines."""


def s(n):
    return n + 1


def plus(m, n):
    return m if n == 0 else s(plus(m, n - 1))


def ring(m, n):
    return m if n == 0 else s(s(ring(m, n - 1)))


def times(m, n):
    return 0 if n == 0 else plus(times(m, n - 1), m)


def star(m, n):
    return 0 if n == 0 else s(star(m, n - 1))


if __name__ == '__main__':
    assert plus(3, 2) == plus(2, 3) == 5 and plus(2, 2) == 4
    assert all(plus(m, n) == m + n == plus(n, m) for m in range(12) for n in range(12))
    assert ring(3, 2) == 3 + 2 + 2 == 7 and ring(2, 3) == 2 + 2 + 2 + 2 == 8
    assert ring(0, 0) == 0 and ring(0, 1) == 2
    assert all(plus(0, n) == n and plus(s(3), n) == s(plus(3, n)) for n in range(12))
    assert [plus(3, n) for n in range(4)] == [3, 4, 5, 6] and [plus(4, n) for n in range(4)] == [4, 5, 6, 7]
    assert plus(2, 97) == plus(97, 2) == 99 and 11 - 2 == 9 and 99 - 11 == 88
    assert plus(4, 3) == s(plus(4, 2)) == s(s(plus(3, 2))) == s(plus(3, 3)) == 7
    assert [times(2, n) for n in range(4)] == [0, 2, 4, 6] and all(times(m, n) == m * n for m in range(9) for n in range(9))
    assert star(3, 2) == 2 and star(2, 3) == 3 and all(times(0, n) == 0 for n in range(9))
    print('ok')
