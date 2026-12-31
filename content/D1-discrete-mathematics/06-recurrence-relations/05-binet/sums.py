"""The numbers of D1 6.5: whole numbers of paths out of the powers of (1 + root of 5) / 2, and paths cut in the middle."""
from decimal import Decimal, getcontext

getcontext().prec = 60
ROOT = Decimal(5).sqrt()
PHI, PSI = (1 + ROOT) / 2, (1 - ROOT) / 2
F = [0, 1]
while len(F) < 110:
    F.append(F[-1] + F[-2])
P = [1] + [F[n + 1] for n in range(1, 105)]      # P[n]: the paths of n metres


def paths(n):
    if n < 0:
        return []
    return [()] if n == 0 else [w + (1,) for w in paths(n - 1)] + [w + (2,) for w in paths(n - 2)]


def times(u, v):
    """The product of a + b*x and c + d*x, where x*x is replaced by x + 1. Whole numbers only."""
    (a, b), (c, d) = u, v
    return a * c + b * d, a * d + b * c + b * d


if __name__ == '__main__':
    assert P[1:11] == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89] and all(len(paths(n)) == P[n] for n in range(1, 13))
    assert all(r * r != r + 1 for r in range(-100, 101)) and 1 + 1 == 2 and 2 * 2 == 4 and 2 + 1 == 3
    assert round(PHI, 5) == Decimal('1.61803') and round(PSI, 5) == Decimal('-0.61803') and abs(PHI - PSI - ROOT) < Decimal(10)**-50
    assert [str(round(PHI**n, 3)) for n in range(1, 6)] == ['1.618', '2.618', '4.236', '6.854', '11.090']
    power = (0, 1)
    for n in range(1, 60):
        assert power == ((F[n - 1], F[n]))
        for x in (PHI, PSI):
            assert abs(x**n - (F[n] * x + F[n - 1])) < Decimal(10)**-30
        assert round((PHI**n - PSI**n) / ROOT) == F[n] == round(PHI**n / ROOT)
        power = times(power, (0, 1))
    assert F[2:7] == [1, 2, 3, 5, 8]
    near = [str(round(PHI**n / ROOT, 3)) for n in range(1, 9)]
    assert near == ['0.724', '1.171', '1.894', '3.065', '4.960', '8.025', '12.985', '21.010']
    assert Decimal('0.447') < 1 / ROOT < Decimal('0.448')
    assert str(round(PSI / ROOT, 3)) == '-0.276' and all(abs(PSI**n / ROOT) < abs(PSI / ROOT) for n in range(2, 60))
    # The rounded number 1.618: good up to 16, wrong at 17.
    rough = [Decimal('1.618')**n / ROOT for n in range(40)]
    assert all(round(rough[n]) == F[n] for n in range(17)) and str(round(rough[17], 2)) == '1596.43' and F[17] == 1597 == P[16]
    # A path cut in the middle.
    for m in range(2, 7):
        for n in range(2, 7):
            whole = paths(m + n)
            joint = [w for w in whole if m in [sum(w[:i]) for i in range(len(w) + 1)]]
            assert len(joint) == P[m] * P[n] and len(whole) - len(joint) == P[m - 1] * P[n - 1]
    assert 8 * 8 + 5 * 5 == 89 and P[11:14] == [144, 233, 377]
    assert P[25] == 233 * 377 + 144 * 233 == 121393 and P[24] == 233**2 + 144**2 == 75025 and P[23] == 144 * 233 + 89 * 144 == 46368
    assert P[50] == P[25]**2 + P[24]**2 == 20365011074 and P[49] == P[24] * P[25] + P[23] * P[24] == 12586269025
    assert P[100] == P[50]**2 + P[49]**2 == 573147844013817084101 and len(str(P[100])) == 21
    # Puzzles: quotients, 1 + root of 2, Lucas numbers.
    q = [P[n + 1] / P[n] for n in range(1, 9)]
    assert all((q[i] > PHI) != (q[i + 1] > PHI) for i in range(7)) and [round(x, 3) for x in q[2:6]] == [1.667, 1.6, 1.625, 1.615]
    lucas = [1, 3]
    while len(lucas) < 12:
        lucas.append(lucas[-1] + lucas[-2])
    assert lucas[:6] == [1, 3, 4, 7, 11, 18] and all(round(PHI**n + PSI**n) == lucas[n - 1] for n in range(1, 13))
    print('6.5: all numbers are right')
