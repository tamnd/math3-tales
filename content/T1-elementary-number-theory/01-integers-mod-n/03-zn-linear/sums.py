"""The sums of T1 1.3: the drum with 35 notches and the congruences of the tale."""
from math import gcd


def answers(a, b, n):
    """All x from 0 to n - 1 with a x = b at n, by trying all."""
    return [x for x in range(n) if (a * x - b) % n == 0]


SEEN = [14 * x % 35 for x in range(35)]
LEFT = [(x, y) for x in range(11) for y in range(11) if (x + 2 * y - 5) % 11 == 0]
RIGHT = [(x, y) for x in range(11) for y in range(11) if (3 * x + 4 * y - 1) % 11 == 0]

if __name__ == '__main__':
    assert SEEN[:6] == [0, 14, 28, 7, 21, 0] and set(SEEN) == {0, 7, 14, 21, 28}
    assert answers(14, 20, 35) == [] and answers(14, 21, 35) == [4, 9, 14, 19, 24, 29, 34]
    assert answers(14, 0, 35) == [0, 5, 10, 15, 20, 25, 30]
    assert answers(2, 3, 5) == [4] and 2 * 3 % 5 == 1 and answers(2, 3, 35) == [19]
    for n in range(1, 60):
        for a in range(n):
            d = gcd(a, n)
            for b in range(n):
                xs = answers(a, b, n)
                assert len(xs) == (d if b % d == 0 else 0)
                assert all(v - u == n // d for u, v in zip(xs, xs[1:], strict=False))
    # the small bell
    assert 133 == 91 + 42 and 91 == 2 * 42 + 7 and 42 == 6 * 7 and gcd(91, 133) == 7
    assert answers(13, 5, 19) == [15] and 13 * 3 == 2 * 19 + 1
    assert answers(91, 35, 133) == [15, 34, 53, 72, 91, 110, 129]
    # the shop
    assert 4 * 14 - 35 == 21 and 9 * 14 - 3 * 35 == 21
    # two drums
    assert set(LEFT) & set(RIGHT) == {(2, 7)} and (1 - 10) % 11 == 2 and 2 * 6 % 11 == 1 and 3 * 6 % 11 == 7
    assert answers(4, 8, 12) == [2, 5, 8, 11] and answers(1, 2, 12) == [2]
    # the three questions
    assert answers(12, 18, 30) == [4, 9, 14, 19, 24, 29] and answers(12, 20, 30) == []
    assert answers(10, 6, 24) == [3, 15] and answers(10, 7, 24) == []
    assert answers(9, 5, 14) == [13]
    print('ok')
