"""Every number of N1 2.6 that a reader can check. Four rows of lamps, and a debt that grows on each day."""
from fractions import Fraction as F
from math import comb, floor


def root(n):
    return n**(1/n)


assert [round(root(n), 2) for n in range(1, 8)] == [1, 1.41, 1.44, 1.41, 1.38, 1.35, 1.32]
assert max(range(1, 5000), key=root) == 3 and all(root(n) > 1 for n in range(2, 5000)) and round((root(3)-1)*20, 1) == 8.8
assert [float(F(1, 2)**n) for n in range(1, 6)] == [.5, .25, .125, .0625, .03125]
assert [round(100**(1/n), 2) for n in range(1, 6)] == [100, 10, 4.64, 3.16, 2.51] and 99*20 == 1980
assert [round(n*n/2**n, 2) for n in range(1, 7)] == [.5, 1, 1.12, 1, .78, .56] and 9/8 == 1.125 and round(100/2**10, 3) == .098
assert round(400/2**20*20*1000) == 8                                         # rope 20 of the fourth row: eight millimetres from mark 0
# the debt: on day n it is n crowns, and each day the same part comes on top
assert [round((root(n)-1)*100, 1) for n in (2, 3, 10, 100, 1000)] == [41.4, 44.2, 25.9, 4.7, .7]
assert comb(1000, 2) == 499500 and 499500/100 == 4995 and 1000/10 == 100      # a tenth a day for a thousand days
assert comb(3, 2) == 3 and 1.1**3-1-.3-3*.01-.001 < 1e-12                     # start, three days, three pairs, one triple
assert next(n for n in range(2, 999) if F(n*(n-1), 200) > n) == 202            # the pairs alone are too many from rope 202 on
assert next(n for n in range(2, 999) if n*(n-1) == 200*n) == 201
assert next(n for n in range(4, 999) if root(n) < 1.1) == 39 and all(root(n) < 1.1 for n in range(39, 5000)) and root(38) > 1.1
assert .1*20 == 2 and round((root(300)-1)*20, 2) == .38 and round((root(202)-1)*20, 2) == .53
assert round(100**(1/50), 3) == 1.096 and round(50**(1/50), 3) == 1.081
assert floor(99/.1) == 990                                                    # the plain bound for the second row
# the puzzles
assert .9**44 < .01 < .9**43
assert round(5000**(1/1000), 3) == 1.009 and (F(1, 2)**10+F(3, 4)**10) < F(6, 100)
e = [n**10/1.1**n for n in range(1, 400)]
assert e.index(max(e)) == 104 and round(e[1]/e[0]) == 931 and 7.2e15 < max(e) < 7.4e15
assert 11**10/1.1**10 < 11**10 and (1+1/104)**10 > 1.1 > (1+1/105)**10
# the card about Malthus: seven millions, and the food for them
assert [7*2**k for k in range(5)] == [7, 14, 28, 56, 112] and [7*(1+k) for k in range(5)] == [7, 14, 21, 28, 35]
