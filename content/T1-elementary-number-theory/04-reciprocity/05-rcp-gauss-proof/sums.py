"""All numbers of the tale T1 4.5."""
from itertools import product


def sign(a, p): return 0 if a % p == 0 else 1 if a % p in {x*x % p for x in range(1, p)} else -1

def star(p): return sign(-1, p)*p

def times(a, b, p):
    """The product of two walks around the ring of p; a walk is the list of its steps toward each place."""
    c = [0]*p
    for i, j in product(range(p), repeat=2): c[(i+j) % p] += a[i]*b[j]
    return c

def same(a, b, m=0):
    """Two walks with the same end (a full turn is nothing), or the same end when steps are thrown away by m."""
    d = [x-y for x, y in zip(a, b, strict=True)]
    d = [x-d[0] for x in d]
    return all(x % m == 0 if m else x == 0 for x in d)

def chord(p): return [sign(a, p) for a in range(p)]

g = chord(5)
g3 = times(times(g, g, 5), g, 5)
assert g == [0, 1, -1, -1, 1] and same(times(g, g, 5), [5, 0, 0, 0, 0]) and same(g3, [5*x for x in g])
assert same(g3, [2*x for x in g], 3) and same(g3, [-x for x in g], 3)
assert [5*x - -x for x in g] == [6*x for x in g]
# the plaits: three strands, each with one of the four socks
plaits = list(product(range(1, 5), repeat=3))
pure = [t for t in plaits if len(set(t)) == 1]
assert len(plaits) == 64 and len(pure) == 4 and (64-4) == 20*3
assert len({(1, 1, 4), (1, 4, 1), (4, 1, 1)}) == 3 and (1+1+4) % 5 == 1 and sign(1, 5)*sign(1, 5)*sign(4, 5) == 1
assert all(len({t[i:]+t[:i] for i in range(3)}) == 3 for t in plaits if t not in pure)
assert [(3*a % 5, sign(a, 5)**3) for a in range(1, 5)] == [(3, 1), (1, -1), (4, -1), (2, 1)]
for a, t in ((1, 3), (2, 6), (3, 9), (4, 12)): assert t % 5 == 3*a % 5
# five times in a hall of three makes no difference; in the hall of eleven five stays right
assert sign(3, 5) == sign(5, 3) == -1 and sign(11, 5) == sign(5, 11) == 1 and 5 % 3 == 2 and 4*4 % 11 == 5
assert sign(13, 5) == sign(5, 13) == -1 and sign(73, 5) == sign(5, 73) == -1
assert {(1, 2, 1, 2)[i:]+(1, 2, 1, 2)[:i] for i in range(4)} == {(1, 2, 1, 2), (2, 1, 2, 1)}
# the law for all small pairs, both ways of the chord
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    for q in (3, 5, 7, 11, 13, 17, 19, 23):
        if p == q: continue
        w = [1]+[0]*(p-1)
        for _ in range(q): w = times(w, chord(p), p)
        one, two = pow(star(p), (q-1)//2, q), [0]*p
        for a in range(p): two[q*a % p] = sign(a, p)
        assert same(w, two, q) and two == [sign(q, p)*x for x in chord(p)] and same(w, [one*x for x in chord(p)], q)
        assert sign(q, p) == sign(star(p), q) and (sign(q, p) == sign(p, q)) == (p % 4 == 1 or q % 4 == 1)
assert star(7) == -7 and pow(-7, 5, 11) == 1 and (11-1)//2 == 5 and pow(7, 5, 11) == 10 and sign(11, 7) == 1 and sign(7, 11) == -1
# gate 219
assert (383+1)//4 == 96 == 64+32 and 383 % 4 == 3
d = [pow(219, 2**k, 383) for k in range(7)]
assert d[5]*d[6] % 383 == pow(219, 96, 383) == 169 and 383-169 == 214 and 169*169 == 74*383+219 and 169 == 13**2
# at home and the puzzles
two = list(product((0, 1), repeat=3))
assert len(two) == 8 and sum(len(set(t)) == 1 for t in two) == 2 and (8-2)//3 == 2
five = list(product((0, 1), repeat=5))
assert len(five) == 32 and (32-2) == 5*6 and len({min(t[i:]+t[:i] for i in range(5)) for t in five}) == 8
assert sign(7, 5) == -1 and sign(5, 7) == -1 and 7 % 5 == 2 and {x*x % 7 for x in range(1, 4)} == {1, 2, 4}
assert (-7) % 3 == 2 and sign(-7, 3) == -1 == sign(3, 7) and 7 % 3 == 1 and sign(7, 3) == 1
assert 3604 % 2 == 0
print('T1 4.5 ok')
