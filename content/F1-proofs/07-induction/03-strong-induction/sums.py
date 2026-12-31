"""The numbers of tale 7.3. The names are for figs.py; run this file to test all of them."""


def pay(n):
    """All ways (fours, fives) to pay n with stamps of four and of five."""
    return [(a, (n - 4 * a) // 5) for a in range(n // 4 + 1) if (n - 4 * a) % 5 == 0]


NEVER = [n for n in range(1, 100) if not pay(n)]
START = 12


def burn(lit, reach, last):
    """The lamps that burn if those in lit are lit by hand and each arm lights the lamp `reach` steps on."""
    on = set(lit)
    for n in range(last + 1):
        if n - reach in on:
            on.add(n)
    return sorted(x for x in on if x <= last)


def prime(n):
    return n > 1 and all(n % d for d in range(2, n))


def swap(a, b):
    """Oliver's step from k to k + 1."""
    return (a - 1, b + 1) if a else (a + 4, b - 3)


if __name__ == '__main__':
    assert NEVER == [1, 2, 3, 6, 7, 11]
    assert pay(23) == [(2, 3)] and pay(12) == [(3, 0)] and pay(13) == [(2, 1)] and pay(14) == [(1, 2)]
    assert pay(15) == [(0, 3)] and pay(16) == [(4, 0)] and pay(17) == [(3, 1)]
    assert pay(4) == [(1, 0)] and pay(5) == [(0, 1)] and pay(8) == [(2, 0)] and pay(9) == [(1, 1)] and pay(10) == [(0, 2)]
    assert pay(18) == [(2, 2)] and pay(19) == [(1, 3)] and pay(20) == [(0, 4), (5, 0)]
    assert burn([12], 4, 30) == [12, 16, 20, 24, 28] and burn([12, 13, 14, 15], 4, 30) == list(range(12, 31))
    assert burn([8, 9, 10], 4, 15) == [8, 9, 10, 12, 13, 14]
    k = (3, 0)
    for n in range(12, 1000):
        assert 4 * k[0] + 5 * k[1] == n and min(k) >= 0
        assert k[0] or k[1] >= 3
        k = swap(*k)
    x = 12
    way = [(3, 0)]
    for _ in range(4):
        way.append(swap(*way[-1]))
    assert way == [(3, 0), (2, 1), (1, 2), (0, 3), (4, 0)]
    assert 90 == 9 * 10 == 6 * 15 == 3 * 3 * 2 * 5 and prime(89) and 91 == 7 * 13 and all(prime(p) for p in (2, 3, 5, 7, 13))
    # the largest amount that one cannot pay is ab - a - b in the two cases of the text
    assert max(n for n in range(1, 400) if all((n - 5 * a) < 0 or (n - 5 * a) % 17 for a in range(n // 5 + 1))) == 63 == 5 * 17 - 5 - 17
    assert 4 * 5 - 4 - 5 == 11
    # sums of different powers of two
    assert 13 == 8 + 4 + 1 and 22 == 16 + 4 + 2 and 100 == 64 + 32 + 4
    # stamps of 3 and 7, question 1
    can = [n for n in range(1, 60) if any((n - 3 * a) >= 0 and (n - 3 * a) % 7 == 0 for a in range(n // 3 + 1))]
    assert [n for n in range(1, 60) if n not in can] == [1, 2, 4, 5, 8, 11] and 12 == 3 * 4 and 13 == 3 * 2 + 7 and 14 == 2 * 7
    print('ok')
