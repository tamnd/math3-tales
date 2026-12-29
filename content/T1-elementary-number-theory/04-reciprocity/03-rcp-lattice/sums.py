"""Sums of T1 4.3: fifteen trees, a ditch, and two counts of one field."""
from math import gcd


def clicks(a, p): return [k*a//p for k in range(1, (p+1)//2)]


def opens(a, p): return a % p in {x*x % p for x in range(1, p)}


def field(p, q): return [(x, y) for x in range(1, (p+1)//2) for y in range(1, (q+1)//2)]


def sides(p, q):
    """Trees below, in and above the ditch p*y = q*x."""
    f = field(p, q)
    return sum(p*y < q*x for x, y in f), sum(p*y == q*x for x, y in f), sum(p*y > q*x for x, y in f)


# the orchard
assert clicks(7, 11) == [0, 1, 1, 2, 3] and sum(clicks(7, 11)) == 7 and clicks(11, 7) == [1, 3, 4] and sum(clicks(11, 7)) == 8
assert sides(11, 7) == (7, 0, 8) and len(field(11, 7)) == 15 == 3*5 and 14//11 == 1
assert not opens(7, 11) and opens(11, 7) and [n for n in range(1, 20) if 7*n % 11 == 0] == [11]
assert len(field(13, 7)) == 18 and sides(13, 7) == (9, 0, 9)
# the four Sundays and the fifth
for p, q, w, h in ((5, 17, 2, 8), (13, 23, 6, 11), (5, 7, 2, 3), (73, 19, 36, 9)):
    assert ((p-1)//2, (q-1)//2) == (w, h) and w*h % 2 == 0 and opens(p, q) == opens(q, p)
# figure 3
assert sides(5, 7) == (3, 0, 3) and sides(3, 7) == (2, 0, 1) and len(field(3, 7)) == 3
# the whole law, for all pairs of odd primes below 100
P = [p for p in range(3, 100) if all(p % d for d in range(2, p))]
for p in P:
    for q in P:
        if p != q:
            b, w, a = sides(p, q)
            assert w == 0 and b == sum(clicks(q, p)) and a == sum(clicks(p, q)) and a+b == (p-1)//2*((q-1)//2)
            assert opens(q, p) == (b % 2 == 0) and opens(p, q) == (a % 2 == 0)
            assert (opens(p, q) == opens(q, p)) == ((p-1)//2*((q-1)//2) % 2 == 0) == (not p % 4 == q % 4 == 3)
# the chocolate and the puzzles
assert 3*5 % 2 == 1 and 4*6 % 2 == 0
assert len(field(5, 7)) == 6 and not opens(5, 7) and not opens(7, 5)
assert len(field(13, 17)) == 48 and 17 % 13 == 4 and opens(17, 13) and opens(13, 17) and (5-1)//2 == 2
# the play: a straight ditch through the corner is fair for 6 by 3 and 6 by 5, never for 5 by 3 and 9 by 3
def fair(m, n):
    s = sorted({(y/x) for x in range(1, m+1) for y in range(1, n+1)})
    return any(2*sum(y < (u+v)/2*x for x in range(1, m+1) for y in range(1, n+1)) == m*n for u, v in zip([0]+s, s+[99], strict=True))


assert [fair(*f) for f in ((5, 3), (6, 3), (6, 5), (9, 3))] == [False, True, True, False] and gcd(7, 11) == 1
print('T1 4.3 ok')
