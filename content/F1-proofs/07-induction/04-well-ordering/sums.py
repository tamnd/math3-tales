"""Every number and every claim of F1 7.4 that a reader can check."""
from fractions import Fraction as F
from functools import cache
from math import isqrt


def lowest(s):
    """The least element of a finite set, found as the postmistress goes down: from one element to a smaller one, as long as there is one."""
    s, here, n = set(s), max(s), 0
    while lower := [x for x in s if x < here]: here, n = max(lower), n+1
    return here, n


# the steps between the ground and the cloud: if the first burns and each lights the next, then no step is dark
def dark(n, first=True, hands=None):
    on = [first]
    for k in range(1, n): on.append(on[k-1] and (hands is None or hands[k-1]))
    return [k for k in range(n) if not on[k]]


assert dark(400) == [] and dark(400, first=False)[0] == 0
for bad in range(0, 50): assert dark(60, hands=[k != bad for k in range(60)])[0] == bad+1              # the lowest dark one stands above the bad hand
assert 112 < 181                                                                                        # the round dry place is below the cloud

# the first puzzle
assert next(n for n in range(100) if n*n > 200) == 15 and (14*14, 15*15) == (196, 225)
assert all(1 < (1+q)/2 < q for q in (F(3, 2), F(9, 8), F(1001, 1000))) and [n for n in range(100) if 7 < n < 8] == []
assert lowest(range(-5, 40)) == (-5, 44)
# the second and the third puzzle
q = F(1)
for _ in range(60): assert 0 < q/2 < q; q /= 2
assert not any(isqrt(2*b*b)**2 == 2*b*b for b in range(1, 5000))


# nuts and beans: with at most c new beans for each nut, the longest game has a last turn
@cache
def longest(nuts, beans, c): return max([0]+([1+longest(nuts, beans-1, c)] if beans else [])+([1+longest(nuts-1, beans+k, c) for k in (0, c)] if nuts else []))


assert longest(3, 4, 0) == 7 and longest(3, 4, 10) == 37 and longest(3, 4, 100) == 307 and all(longest(3, 4, c) == 4+3*(c+1) for c in range(0, 60))
# the card: 4k+1
primes = [p for p in range(2, 2000) if all(p % d for d in range(2, isqrt(p)+1))]
assert all(any(isqrt(p-a*a)**2 == p-a*a for a in range(1, isqrt(p)+1)) for p in primes if p % 4 == 1)
# the bags of the play
assert next(n for n in range(100) if n*n > 50) == 8 and not any(n*n == 3 for n in range(10))
