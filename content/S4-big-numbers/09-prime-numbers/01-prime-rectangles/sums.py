"""Each number of S4 9.1."""


def blankets(n):
    """The blankets from n patches: two rows or more, two patches or more in each. A turned blanket is the same one."""
    return [(r, n // r) for r in range(2, n) if n % r == 0 and r <= n // r]


if __name__ == '__main__':
    assert blankets(12) == [(2, 6), (3, 4)] and blankets(7) == [] and blankets(4) == [(2, 2)] and blankets(6) == [(2, 3)]
    assert [divmod(7, r) for r in range(2, 7)] == [(3, 1), (2, 1), (1, 3), (1, 2), (1, 1)]   # patches in a row, and the patches that are left over
    assert blankets(2) == blankets(3) == []
    assert [3 - 1, 2 - 1, 1 - 1] == [2, 1, 0]                                      # the seams in three, two and one patches
    assert [n for n in range(2, 13) if not blankets(n)] == [2, 3, 5, 7, 11]
    assert [n for n in range(2, 13) if len(blankets(n)) == 2] == [12]
    assert blankets(9) == [(3, 3)] and blankets(11) == [] and blankets(13) == []
    assert 13 % 2 == 13 % 3 == 1 and all(13 % r for r in (4, 5, 6)) and 13 < 7 * 2
    factors = {n: [k for k in range(1, n + 1) if n % k == 0] for n in range(1, 21)}
    assert factors[7] == [1, 7] and factors[1] == [1] and all((len(factors[n]) == 2) == (not blankets(n)) for n in range(2, 21))
