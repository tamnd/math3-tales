"""The numbers of tale 7.1. The names are for figs.py; run this file to test all of them."""

NIGHT = 12 * 60 // 2          # lamps in a night of twelve hours, two minutes for each
ARM = 3                       # minutes until the arm of a lamp has lit the next one
CAT = 9                       # Euclid sits on the arm of this lamp
START = 3                     # from here on 2^n > 2n


def euler(n):
    return n * n + n + 41


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def burning(lit, broken, size=60):
    """The lamps that burn in the end: lit by hand, or by the arm of the lamp before."""
    on = set()
    for n in range(size):
        if n in lit or (n - 1 in on and n - 1 not in broken):
            on.add(n)
    return on


if __name__ == '__main__':
    assert NIGHT == 360
    assert 5000 * ARM == 15000 and 10 < 15000 / 60 / 24 < 11
    assert [euler(n) for n in (0, 1, 2, 10, 39, 40)] == [41, 43, 47, 151, 1601, 1681] and 1681 == 41 * 41
    assert all(prime(euler(n)) for n in range(40)) and not prime(euler(40)) and len(range(40)) == 40
    everything = set(range(60))
    assert burning(set(), set()) == set()
    assert burning({0}, {CAT}) == set(range(CAT + 1))
    assert burning({0}, set()) == everything
    assert burning({5}, set()) == everything - set(range(5))
    assert [2 ** n for n in range(5)] == [1, 2, 4, 8, 16]
    for n in range(300):
        assert 2 ** n >= n + 1 and 3 ** n >= 2 * n + 1
        assert (2 ** n > 2 * n) == (n == 0 or n >= START)
        assert 2 * (n + 1) == (n + 2) + n and 3 * (2 * n + 1) == (2 * n + 3) + 4 * n
        if n >= 1:
            assert 4 * n >= 2 * (n + 1)
    print('ok')
