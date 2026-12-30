"""The numbers of T1 6.6: loads that need a fourth floor, and the least number of cubes and of fourth powers."""


def least(limit, k):
    """least[n] is the smallest number of positive k-th powers with the sum n."""
    out = [0] + [None] * limit
    powers = [a ** k for a in range(1, limit + 1) if a ** k <= limit]
    for n in range(1, limit + 1):
        out[n] = 1 + min(out[n - q] for q in powers if q <= n)
    return out


def bad(n):
    """Is n of the form 4**a * (8*b + 7)?"""
    while n % 4 == 0:
        n //= 4
    return n % 8 == 7


def worst(k):
    """The load just below a multiple of 2**k and below 3**k that needs most, and how many it needs."""
    q = 3 ** k // 2 ** k
    return q * 2 ** k - 1, q - 1 + 2 ** k - 1


if __name__ == '__main__':
    squares = least(20000, 2)
    assert max(squares) == 4 and all((squares[n] == 4) == bad(n) for n in range(1, 20001))
    assert [squares[1:101].count(j) for j in (1, 2, 3, 4)] == [10, 33, 42, 15]
    assert [n for n in range(1, 101) if bad(n)] == [7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95]
    assert sum(map(bad, range(1, 1000001))) == 166664
    assert {x * x % 8 for x in range(8)} == {0, 1, 4} and {(a + b + c) % 8 for a in (0, 1, 4) for b in (0, 1, 4) for c in (0, 1, 4)} == set(range(7))
    cubes = least(20000, 3)
    assert [n for n in range(1, 20001) if cubes[n] == 9] == [23, 239] and max(cubes) == 9
    assert sum(c == 8 for c in cubes) == 15 and max(n for n in range(20001) if cubes[n] == 8) == 454
    assert [cubes[n] for n in (7, 8, 15, 22)] == [7, 1, 8, 8]
    fourth = least(20000, 4)
    assert max(fourth) == 19
    assert [worst(k) for k in (2, 3, 4, 5)] == [(7, 4), (23, 9), (79, 19), (223, 37)]
    assert [worst(k)[1] for k in (2, 3, 4)] == [squares[7], cubes[23], fourth[79]] == [4, 9, 19]
    assert {x ** 3 % 9 for x in range(9)} == {0, 1, 8}
    assert [[x ** 3 for x in row] for row in ((3, 6, 9), (1, 4, 7), (2, 5, 8))] == [[27, 216, 729], [1, 64, 343], [8, 125, 512]]
    assert [n for n in range(1, 400) if bad(n) and n % 16 == 0] == [112, 240, 368] and not any(bad(n) for n in (8, 16, 24, 32))
    assert {(a + b + c) % 9 for a in (0, 1, 8) for b in (0, 1, 8) for c in (0, 1, 8)} == {0, 1, 2, 3, 6, 7, 8}
    a, b, c = 8866128975287528, 8778405442862239, 2736111468807040
    assert a ** 3 - b ** 3 - c ** 3 == 33 and 33 % 9 == 6
    print('ok')
