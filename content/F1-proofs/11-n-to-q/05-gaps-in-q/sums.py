"""The numbers of F1 11.5: the rolling b -> middle of b and 2/b, the length of the stretch, the bounds of a heap."""
from fractions import Fraction as F

METRES = 5   # the rail from 0 to 1


def roll(b, square=2):
    return (b + F(square) / b) / 2


def rolls(n, b=F(2)):
    out = [b]
    for _ in range(n):
        out.append(roll(out[-1]))
    return out


if __name__ == '__main__':
    run = rolls(4)
    assert run[:4] == [2, F(3, 2), F(17, 12), F(577, 408)]
    assert [2 / b for b in run[:4]] == [1, F(4, 3), F(24, 17), F(816, 577)]
    length = [METRES * (b - 2 / b) for b in run]
    assert length[0] == 5 and round(float(length[1] * 100)) == 83 and round(float(length[2] * 100), 1) == 2.5 and round(float(length[3] * 1000), 2) == .02
    assert all(b.numerator**2 - 2 * b.denominator**2 == 1 for b in run[1:]) and 577**2 == 332929 and 408**2 == 166464 and 2 * 166464 == 332928
    assert F(3, 2) - F(17, 12) == F(17, 12) - F(4, 3) == F(1, 12) and F(17, 12)**2 - F(1, 12)**2 == 2 == F(3, 2) * F(4, 3)
    small = {F(a, b) for b in range(1, 25) for a in range(1, 60)}
    assert not any(q * q == 2 for q in small)
    for q in small:   # a test, not a proof
        assert roll(q)**2 - 2 == ((q * q - 2) / (2 * q))**2 and q - roll(q) == (q * q - 2) / (2 * q)
        if q * q > 2:
            assert roll(q) < q and roll(q)**2 > 2
        else:
            c = 2 / roll(2 / q)
            assert c > q and c * c < 2
    assert 2 / roll(2 / F(4, 3)) == F(24, 17) > F(4, 3) and F(3, 2) - F(4, 3) == 2 * F(1, 12) and F(17, 12) * F(4, 3) + F(1, 12) * F(4, 3) == 2
    assert roll(F(1)) == F(3, 2) and F(3, 2)**2 == F(9, 4) > 2
    three = [F(2), roll(F(2), 3), roll(roll(F(2), 3), 3)]
    assert three[1:] == [F(7, 4), F(97, 56)] and three[2]**2 == F(9409, 3136) and three[2]**2 - 3 == F(1, 3136)
    yale = 1 + F(24, 60) + F(51, 3600) + F(10, 216000)
    assert round(float(yale), 8) == 1.41421296 and round(2**.5, 8) == 1.41421356
    assert yale * 30 == 42 + F(25, 60) + F(35, 3600)
