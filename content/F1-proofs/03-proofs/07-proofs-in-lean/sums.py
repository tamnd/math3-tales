"""The numbers of F1 3.7: which numbers are twice an integer, or twice an integer and one more, and the remainders by 2."""
from fractions import Fraction


def even(x):
    return Fraction(x, 2).denominator == 1


def odd(x):
    return Fraction(x-1, 2).denominator == 1


if __name__ == '__main__':
    half = Fraction(1, 2)
    assert [(even(x), odd(x)) for x in (6, 7, -5, half)] == [(True, False), (False, True), (False, True), (False, False)]
    assert 6 == 2*3 and 7 == 2*3+1 and -5 == 2*(-3)+1
    assert all(n % 2 in (0, 1) and even(n) != odd(n) for n in range(-1000, 1001))
    assert all((2*k+1)+(2*m+1) == 2*(k+m+1) for k in range(-20, 21) for m in range(-20, 21))
    assert 40**2+40+41 == 1681 == 41*41 and (-3)**2 == 9
    print('ok')
