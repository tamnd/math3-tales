"""Every number and every claim of F1 8.1 that a reader can check."""
from fractions import Fraction as Q

A = Q(7, 10)                                                      # the length of the shortest of the short stones in the pictures
COUNT, TOP, LONG = 11306, 60, 61                                  # stones that Jexver has measured, the longest heap, and the stone behind it


def orders(a, n):
    """a, then a times a, then that many times that, and so on."""
    out = [a]
    for _ in range(n): out.append(out[-1]*out[-1])
    return out


if __name__ == '__main__':
    some = [Q(n, d) for d in range(1, 9) for n in range(-12, 13)]
    # the fractions keep the rules 1 to 7
    for a in some[::7]:
        for b in some[::5]:
            assert a+b == b+a and a*b == b*a and not (a > 0 and b > 0 and not (a+b > 0 and a*b > 0))
            assert all((a+b)+c == a+(b+c) and (a*b)*c == a*(b*c) and a*(b+c) == a*b+a*c for c in some[::11])
        assert a+0 == a == 1*a and a+(-a) == 0 and 0*a == 0 and [a > 0, a == 0, -a > 0].count(True) == 1
    # but there is no shortest one between 0 and 1
    assert all(0 < a*a < a < 1 for a in some if 0 < a < 1)
    assert orders(Q(1, 2), 2) == [Q(1, 2), Q(1, 4), Q(1, 16)] and orders(Q(2, 3), 3) == [Q(2, 3), Q(4, 9), Q(16, 81), Q(256, 6561)]
    assert [a for a in some if 0 <= a <= 1 and a*a == a and a.denominator == 1] and {a for a in some if a*a == a} == {0, 1}
    assert not [n for n in range(-1000, 1000) if 0 < n < 1] and not [n for n in range(1000) if 5 < n < 6]
    assert (-4)*(3+(-3)) == 0 == (-4)*3+(-4)*(-3) and (-4)*(-3) == 12
    assert LONG == TOP+1 and COUNT < 30000 and 5+3 == 8
