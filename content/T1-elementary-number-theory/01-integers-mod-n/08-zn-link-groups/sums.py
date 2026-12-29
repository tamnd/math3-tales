"""The numbers of T1 1.8: the coats after three nights, the club on twelve chairs, the clubs on other tables, and the play."""
from itertools import combinations, permutations
from math import gcd, prod


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def club(n, inv):
    """The smallest club on n chairs with these guests and the 1."""
    c = {1}
    while True:
        d = c | {a*b % n for a in c | set(inv) for b in c | set(inv)} | set(inv)
        if d == c: return c
        c = d


# the three nights
U = units(12)
assert U == [1, 5, 7, 11] and 5*7 % 12 == 11 and 5*7*11 == 385 == 32*12+1
night = [[k*c % 12 for c in range(12)] for k in (5, 35, 385)]
assert night[2] == list(range(12))
assert night[1][1:] == list(range(11, 0, -1))                       # after Wednesday the row is the table backwards
assert [c for c in range(12) if 5*c % 12 == c] == [0, 3, 6, 9]      # these four find the right coat with the old sentence
assert all(5*(5*c % 12) % 12 == c for c in range(12))               # the other eight stand there in pairs with the wrong coats
assert [(c, 5*c % 12) for c in range(12) if c < 5*c % 12] == [(1, 5), (2, 10), (4, 8), (7, 11)]
assert [5*4 % 12, 7*8, 56 % 12, 11*8, 88 % 12] == [8, 56, 8, 88, 4]
assert [5*1 % 12, 7*5 % 12, 11*11 % 12] == [5, 11, 1] and [5*2, 7*10 % 12, 11*10 % 12] == [10, 10, 2]
assert [11*h % 12 for h in range(12)] == [0]+list(range(11, 0, -1))  # times 11 turns the row around

# the club on twelve chairs
assert all(a*b % 12 in U and a*a % 12 == 1 for a in U for b in U)
assert 5*7 % 12 == 11 and 7*11 % 12 == 5 and 11*5 % 12 == 7 and 7*11 == 77 and 5*11 == 55
assert all(prod(p) % 12 == 1 for p in permutations((5, 7, 11)))
assert all(sorted(a*b % n for b in units(n)) == units(n) for n in range(2, 40) for a in units(n))

# the club on ten chairs
assert units(10) == [1, 3, 7, 9] and [3**k % 10 for k in range(1, 5)] == [3, 9, 7, 1]
assert [a for a in units(10) if a*a % 10 == 1] == [1, 9]
assert units(8) == [1, 3, 5, 7] and all(a*a % 8 == 1 for a in units(8))
assert units(5) == [1, 2, 3, 4] and [2**k % 5 for k in range(1, 5)] == [2, 4, 3, 1]


def same(m, n):
    """Is there a way to give the members of one club the numbers of the other one, so that the tables agree?"""
    A = units(m)
    return any(all(f[a]*f[b] % n == f[a*b % m] for a in A for b in A) for p in permutations(units(n)) for f in [dict(zip(A, p, strict=True))])


assert same(12, 8) and same(10, 5) and not same(12, 10) and not same(8, 5)

# two switches: each member of twelve is 1 or -1 on the dial of 3 and on the dial of 4
assert sorted((a % 3, a % 4) for a in U) == [(1, 1), (1, 3), (2, 1), (2, 3)]
# the postcard: a flip to the side and a flip over the top change one sign each
card = {1: (1, 1), 5: (-1, 1), 7: (1, -1), 11: (-1, -1)}
assert all(card[a*b % 12] == (card[a][0]*card[b][0], card[a][1]*card[b][1]) for a in U for b in U)

# the days
assert 83 % 7 == 6 and 83 % 11 == 6 and 83-77 == 6 and [d for d in range(1, 8) if d % 7 == 6 or d % 11 == 6] == [6] and 6 % 3 == 0

# puzzles
assert prod((7, 5, 5, 11, 7, 11, 5)) % 12 == 5
assert club(7, [2]) == {1, 2, 4}
assert not any(len(club(12, s)) == 3 for r in range(4) for s in combinations(U, r))
assert (5*1+2) % 12 == 7 and 5*(1+2) % 12 == 3
assert {1, 3, 9} == {a*b % 12 for a in (1, 3, 9) for b in (1, 3, 9)} and 3*4 % 12 == 0 == 3*8 % 12


# the play: chairs, wanted size, fewest guests (0 = never)
def best(n, size):
    U = units(n)
    return next((r for r in range(len(U)) for s in combinations(U[1:], r) if len(club(n, s)) == size), None)


assert [best(12, 4), best(10, 4), best(7, 3), best(9, 4), best(15, 8)] == [2, 1, 1, None, 2]
assert units(9) == [1, 2, 4, 5, 7, 8] and {len(club(9, s)) for r in range(6) for s in combinations(units(9), r)} == {1, 2, 3, 6}
assert all(len(units(n)) % len(club(n, s)) == 0 for n in range(2, 20) for r in range(3) for s in combinations(units(n), r))
# the card: all orders of eight bells, and the time of the ringers in minutes
assert prod(range(1, 9)) == 40320 and (24*60+50) - (6*60+52) == 17*60+58
print('T1 1.8 ok')
