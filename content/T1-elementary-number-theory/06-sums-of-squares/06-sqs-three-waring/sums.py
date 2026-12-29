"""The sums of T1 6.6: how many lamps a load needs, the remainders over eight, the loads with three floors, the cubes of sugar and the puzzles."""
from itertools import combinations_with_replacement as cwr
from math import isqrt


def least(n, k):
    """The least number of k-th powers for each number up to n."""
    best = [0]+[n+1]*n
    for m in range(1, n+1):
        t = 1
        while t**k <= m: best[m] = min(best[m], best[m-t**k]+1); t += 1
    return best


def bad(n):
    """Is it seven over eight, or four times such a number, and so on?"""
    while n and n % 4 == 0: n //= 4
    return n % 8 == 7


L = least(20000, 2)
assert max(L) == 4 and all((L[n] == 4) == bad(n) for n in range(1, 20001))
# the thirteen loads, and the ones that need a fourth lamp
LOADS = (5, 7, 10, 11, 13, 15, 17, 21, 28, 41, 45, 65, 43)
assert len(LOADS)*3 == 39 and [n for n in LOADS if L[n] == 4] == [7, 15, 28] and [n for n in LOADS if L[n] == 3] == [11, 21, 43]
assert [L[n] for n in (5, 10, 13)] == [2, 2, 2] and 5 == 4+1
assert 43 == 25+9+9 == 25+16+1+1 and 11 == 9+1+1 and 21 == 16+4+1 and 28 == 16+4+4+4 and 29 == 25+4 and L[29] == 2
# the squares over eight
assert [t*t % 8 for t in range(1, 9)] == [1, 4, 1, 0, 1, 4, 1, 0] and {t*t % 8 for t in range(1000)} == {0, 1, 4}
three = {sum(t) % 8 for t in cwr((0, 1, 4), 3)}
assert three == set(range(7)) and {sum(t) % 4 for t in cwr((0, 1), 3)} == {0, 1, 2, 3}
assert [n % 8 for n in (7, 15, 28, 11, 21, 43)] == [7, 7, 4, 3, 5, 3]
# four over eight: only 4+0+0 and 4+4+4, so all sides are even, and 28 is seven big tiles
assert [t for t in cwr((0, 1, 4), 3) if sum(t) % 8 == 4] == [(0, 0, 4), (4, 4, 4)] and 28 == 4*7
for n in range(4, 3000, 8):
    for a in range(isqrt(n)+1):
        for b in range(a+1):
            c = n-a*a-b*b
            if c >= 0 and isqrt(c)**2 == c: assert a % 2 == b % 2 == isqrt(c) % 2 == 0
# up to 96 on the wall of the play, and up to 100 in the handbook
four = [n for n in range(1, 97) if L[n] == 4]
assert four == [7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95] and [n for n in four if n % 8 != 7] == [28, 60, 92] == [4*7, 4*15, 4*23]
assert [sum(1 for n in range(1, 101) if L[n] == k) for k in (1, 2, 3, 4)] == [10, 33, 42, 15]
# sugar: 23, 24 and 239
S = least(20000, 3)
assert 23 == 2*8+7 and 2+7 == S[23] == 9 and 24 == 3*8 and S[24] == 3 and 239 == 2*64+4*27+3 and 2+4+3 == S[239] == 9
assert [n for n in range(1, 20001) if S[n] == 9] == [23, 239] and max(n for n in range(1, 20001) if S[n] == 8) == 454
assert [n for n in range(1, 251) if S[n] == 9] == [23, 239]
# puzzles
assert [n for n in (39, 44, 60, 100, 112) if bad(n)] == [39, 60, 112] and 39 == 4*8+7 and 112 == 16*7 and 44 == 36+4+4 and 100 == 10**2
assert 8*11+3 == 91 == 81+9+1 and 11 == 10+1+0 and 9*9 == 8*10+1 and 3*3 == 8*1+1
for n in range(300):
    m = 8*n+3
    assert any(isqrt(m-a*a-b*b)**2 == m-a*a-b*b for a in range(1, isqrt(m)+1, 2) for b in range(1, a+1, 2) if m-a*a-b*b > 0)
Q = least(2000, 4)
assert 79 == 4*16+15 and Q[79] == 19 == max(Q)
# the card
assert 8866128975287528**3-8778405442862239**3-2736111468807040**3 == 33 and 29 == 3**3+1+1
assert {sum(t) % 9 for t in cwr((0, 1, 8), 3)} == {0, 1, 2, 3, 6, 7, 8} and 114 % 9 == 6
print('T1 6.6 ok')
