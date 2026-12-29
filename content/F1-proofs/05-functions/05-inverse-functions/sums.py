"""Every number of F1 5.5, checked."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt


def there(side, k): return 2*k-1 if side == 'L' else 2*k
def back(h): return ('L', (h+1)//2) if h % 2 else ('R', h//2)


seats = [(s, k) for s in 'LR' for k in range(1, 13)]
# both ways round
assert all(back(there(*s)) == s for s in seats) and all(there(*back(h)) == h for h in range(1, 25))
assert back(21) == ('L', 11) and back(14) == ('R', 7) and there('L', 11) == 21 and there('R', 7) == 14
assert there('L', 3) == 5 and there('L', 12) == 23

# the second violin: half first, then one more. All twelve odd hooks give a place between two seats
wrong = {h: Q(h, 2)+1 for h in range(1, 25, 2)}
assert len(wrong) == 12 and wrong[21] == Q(23, 2) and wrong[5] == Q(7, 2) and wrong[23] == Q(25, 2)
assert all(w-back(h)[1] == Q(1, 2) for h, w in wrong.items())

# the coats of the rehearsal: 311 seats with a coat, four helpers
assert 13*24-1 == 311 and 311//4 == 77

# the hats: five hooks
hats = {1: 4, 2: 7, 3: 11, 4: 6, 5: 2}
assert sum(hats.values()) == 30 and factorial(11) == 39916800

# a function on a small set has an inverse exactly if it is bijective; left and right inverses
for n, m in product(range(1, 4), repeat=2):
    for f in product(range(m), repeat=n):
        gs = list(product(range(n), repeat=m))
        left = [g for g in gs if all(g[f[a]] == a for a in range(n))]
        right = [g for g in gs if all(f[g[b]] == b for b in range(m))]
        both = [g for g in left if g in right]
        inj, sur = len(set(f)) == n, len(set(f)) == m
        assert bool(left) == inj and bool(right) == sur and len(both) == (1 if inj and sur else 0)

# puzzles
f, g = (lambda x: 3*x+2), (lambda y: Q(y-2, 3))
assert g(20) == 6 and all(g(f(x)) == x for x in range(-20, 20))
assert all((5-(5-2*x))/Q(2) == x for x in range(-20, 20))
assert isqrt((-3)**2) == 3

# the play: machines there, the number at the end, the machines that one can choose
M = {'d': lambda x: 2*x, 'h': lambda x: x/2, '+1': lambda x: x+1, '-1': lambda x: x-1, '+3': lambda x: x+3, '-3': lambda x: x-3}


def run(x, order):
    for c in order: x = M[c](x)
    return x


assert run(Q(11), ['d', '-1']) == 21 and run(Q(6), ['+3', 'd', '-1']) == 17
pool = list(M)
assert [o for o in product(pool, repeat=2) if run(Q(21), o) == 11] == [('+1', 'h')]
assert [o for o in product(pool, repeat=3) if run(Q(17), o) == 6] == [('+1', 'h', '-3'), ('-3', 'h', '-1')]  # both are the same function (y-5)/2
assert run(Q(21), ['h', '+1']) == Q(23, 2)
assert [x for x in range(-50, 51) if (x-3)**2 == 16] == [-1, 7]
print('F1 5.5: all sums are right')
