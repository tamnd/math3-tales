"""Every number of N1 4.5 that a reader can check. The walk of the ram, the brick, the sheet for the years after, and the puzzles."""
from itertools import accumulate
from math import atan, degrees, isclose, log


def walk(step, n):
    """The places after 1, 2, ..., n steps; odd steps go forward and even steps go back."""
    return list(accumulate((-1)**(k+1)*step(k) for k in range(1, n+1)))


A = [0, *walk(lambda k: 1/k, 5000)]                                          # A[n] is the place after n steps
assert [round(100*a) for a in A[1:9]] == [100, 50, 83, 58, 78, 62, 76, 63]
assert round(100*A[9]) == 75 and round(100*A[19]) == 72 and round(100*A[20]) == 67
assert [61-56, 62-56, 65-56, 66-56, 89-56] == [5, 6, 9, 10, 33] and 90-61-1 == 28                       # stone 61 is step 5
assert 100-78 == 2*10+2                                                       # two hands and a finger
assert all(A[n] > A[n+2] and A[n+1] < A[n+3] and A[n+1] < A[n] for n in range(1, 4000, 2))
assert all(min(A[n], A[n+1]) < log(2) < max(A[n], A[n+1]) and abs(A[n]-log(2)) < 1/(n+1) for n in range(1, 4000))
toes = A[9]
assert all(toes-.1-1e-12 <= A[n] <= toes for n in range(9, 5000)) and isclose(A[10], toes-.1)           # the brick of ten centimetres
assert not toes-.1 <= A[8] <= toes and 1/9 > .1 == 1/10
assert 1/17 < 3*.02 < 1/16 and 1/26 < 2*.02 < 1/24                           # fingers of two centimetres
assert 1/31 < .033 and str(log(2))[:6] == '0.6931' and round(100*log(2), 1) == 69.3
H = lambda n, m=1: sum(1/k for k in range(m, n+1))
assert round(H(90, 2), 2) == 4.08 and round(H(90), 2) == 5.08
# the sheet for the years after
assert [round(100/k, 2) for k in (1, 2, 3, 4)] == [100, 50, 33.33, 25] and round(100*log(2)) == 69 and round(50*log(2)) == 35
assert 67 < 69 < 72
# the lamb
lamb = lambda k: 2/(k+1) if k % 2 else 4/k**2
assert [lamb(k) for k in range(1, 7)] == [1, 1, 1/2, 1/4, 1/3, 1/9] and sum(1/k**2 for k in range(1, 10**5)) < 2
L = walk(lamb, 20000)
assert next(n for n, a in enumerate(L, 1) if a > 1+1e-9) == 13 and L[-1] > 8
# the puzzles
old = walk(lambda k: 1/k**2, 3000)
assert isclose(1/10**2, .01) and 1/81 > .01 and all(old[8]-.01-1e-12 <= a <= old[8] for a in old[8:])
ewe = lambda k: (k+1)/(2*k)
E = walk(ewe, 40000)
assert [ewe(k) for k in range(1, 6)] == [1, 3/4, 2/3, 5/8, 3/5] and all(ewe(k+1) < ewe(k) and ewe(k) > .5 for k in range(1, 5000))
assert round(E[-2], 2) == .85 and round(E[-1], 2) == .35 and isclose(E[-2]-E[-1], .5, abs_tol=1e-4)
assert A[999] > log(2) and A[999]-log(2) < 1/1000 and isclose(A[999]-log(2), .0005, abs_tol=1e-5)
assert (A[100]-log(2))/(A[1000]-log(2)) > 9.9                                 # one more digit costs ten times as many steps
# the play: with each brick the right moment comes, and the step before it is too early
for brick, n in ((.5, 1), (.1, 9), (.01, 99)):
    assert 1/(n+1) <= brick+1e-12 and (n == 1 or 1/n > brick)
assert list(accumulate([12, -6, 4, -3, 2.4, -2]))[:4] == [12, 6, 10, 7]
# the cards
assert [round(degrees(atan(2**-n)), 1) for n in range(5)] == [45, 26.6, 14, 7.1, 3.6] and 0.5 == 1/(1+1)
print('4.5: all sums are right')
