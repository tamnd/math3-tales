"""The numbers of D11 1.5: volumes of 1/n**2 metre on a shelf of two metres, in exact fractions."""
from fractions import Fraction as F

SHELF = 2


def used(n):
    """Metres that the first n volumes of Talbrisk's encyclopedia take."""
    return sum((F(1, k * k) for k in range(1, n + 1)), F(0))


def cheap(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def may(n):
    """Metres that volume n may take, if 1/(n-1) is free before it and 1/n must be free after it."""
    return F(1, n - 1) - F(1, n)


if __name__ == '__main__':
    assert [round(float(used(n)), 3) for n in (1, 2, 3, 4, 5, 10, 100)] == [1, 1.25, 1.361, 1.424, 1.464, 1.55, 1.635]
    assert [round(float(SHELF - used(n)), 3) for n in (1, 2, 3, 4, 5, 10, 100)] == [1, .75, .639, .576, .536, .45, .365]
    assert round(float(cheap(3)), 3) == 1.833 and 0.08 < cheap(4) - 2 < 0.084
    total = F(0)
    for n in range(1, 301):
        total += F(1, n * n)
        assert SHELF - total > F(1, 3)  # the claim with one fixed measure, it is right and does not carry the step
        assert SHELF - total >= F(1, n) and (SHELF - total == F(1, n)) == (n == 1)
        if n > 1:
            assert may(n) == F(1, n * (n - 1)) > F(1, n * n)
            assert F(7, 4) - total >= F(1, n)  # the shelf of 1.75 metres, from the second volume on
    assert F(7, 4) - used(1) < 1 and F(7, 4) - used(2) == F(1, 2)
    assert [round(float(100 * may(n)), 2) for n in (2, 3, 4, 5, 10)] == [50, 16.67, 8.33, 5, 1.11]
    assert [round(100 / n ** 2, 2) for n in (2, 3, 4, 5, 10)] == [25, 11.11, 6.25, 4, 1]
    assert round(float(used(6)), 3) == 1.491 and used(7) > F(3, 2) > used(6) and round(1000 / 49) == 20 and round(1000 * float(F(3, 2) - used(6))) == 9
    half = F(0)
    for n in range(1, 60):  # the third encyclopedia: as much is free as the last volume is thick
        half += F(1, 2 ** n)
        assert 1 - half == F(1, 2 ** n)
    assert 1.6449 < 3.14159265 ** 2 / 6 < 1.645 and round(100 * (2 - 1.645)) in (35, 36)
    assert 1000 / 100 ** 2 == .1  # volume 100 in millimetres
    print('ok')
