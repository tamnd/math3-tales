"""Every number of N1 4.4 that a reader can check. The three cards of Edmund, the hundred years in the cupboard, and the puzzles."""
from fractions import Fraction as F
from itertools import accumulate
from math import e, factorial, isclose, log

N = 200
green = [F(3, 2**n) for n in range(1, N+1)]                                   # 1.50 and then always a half
red, yellow = [F(1)], [F(1)]
for n in range(1, N):
    red.append(red[-1]*F(n, n+1))                                             # a half, two thirds, three quarters
    yellow.append(yellow[-1]*F(1, n+1))                                       # a half, a third, a quarter
assert red == [F(1, n) for n in range(1, N+1)] and yellow == [F(1, factorial(n)) for n in range(1, N+1)]
assert all(b < a for row in (green, red, yellow) for a, b in zip(row, row[1:], strict=False))             # the guarantee
G, R, Y = [list(accumulate(row)) for row in (green, red, yellow)]
assert green[0] == F(3, 2) and all(3-g == a for g, a in zip(G, green, strict=True))
assert [R[k-1] < G[k-1] for k in (1, 5, 10, 11, 12)] == [True, True, True, False, False]
assert R[9] < 3 < R[10] and round(float(R[10]), 2) == 3.02                    # half hour 11 starts five hours after eight, at one o'clock
assert 8+10/2 == 13 and (24-8)*2+24*2+12*2 == 104                             # Thursday at eight to Saturday at noon
assert round(float(R[103]), 2) == 5.23 and F(5, 100)*45 == F(225, 100) and round(5.23-3, 2) == 2.23
assert all(1+y < 3 for y in Y) and [1/y for y in yellow[:4]] == [1, 2, 6, 24]
assert round(1+float(Y[6]), 5) == 2.71825 and 0 < e-1-float(Y[6]) < 1/(factorial(7)*7) < .00003          # eight terms
assert round(.9**2, 2) == .81 and round(.9**3, 2) == .73 and round(.9**7, 2) == .48 and .9**6 > .5
part = [red[n]/red[n-1] for n in range(1, N)]                                 # part[0] is taken in half hour 2
assert part[9] == F(10, 11) > F(9, 10) == part[8] and part[99] == F(100, 101) > F(99, 100) == part[98]
years = 48*365.25
H = lambda n: log(n)+0.5772156649015329+1/(2*n)
assert isclose(H(104), float(R[103]), abs_tol=1e-4)
assert 14.95 <= H(100*years+7*48) < 14.96 and H(104*years) < 15 < H(105*years) and 1/(100*years) < 1e-6
assert 30+14 == 44 and 90-44 == 1+45 and 60*5 == 300
assert round(sum(1/n for n in range(31, 91)), 2) == 1.09                      # sixty stones, laid from the bottom
# the secret
assert all(isclose(sum(r**k for k in range(1, 4000)), r/(1-r)) for r in (.5, .75, .9, .99))
assert isclose((1000/2001), .5, abs_tol=1e-3)
# the puzzles
blue = [F(n, 2**n) for n in range(1, N+1)]
assert blue[:3] == [F(1, 2), F(1, 2), F(3, 8)] and isclose(float(sum(blue)), 2)
assert all(blue[n]/blue[n-1] == F(n+1, 2*n) for n in range(1, N)) and all(F(n+1, 2*n) <= F(3, 4) for n in range(2, N))
white = [F(1, n*n) for n in range(1, N+1)]
assert [white[n]/white[n-1] for n in (1, 2, 3)] == [F(1, 4), F(4, 9), F(9, 16)] and sum(white) < 2
black = [F(2**n, factorial(n)) for n in range(1, 60)]
assert black[:4] == [2, 2, F(4, 3), F(2, 3)] and [n for n in range(1, 50) if black[n]/black[n-1] <= F(1, 2)][0] == 3
assert sum(black) < 2+2+F(8, 3) < 6.67
# the play: the fences and the half hour in which each card is under them for good
for fence, first in ((F(9, 10), 11), (F(99, 100), 101)):
    assert next(n+1 for n in range(1, N) if F(n, n+1) > fence) == first
# the card: ten digits of e, on the first page of the paper of Google
assert int(e*10**9) == 2718281828 and len(str(int(e*10**9))) == 10
print('4.4: all sums are right')
