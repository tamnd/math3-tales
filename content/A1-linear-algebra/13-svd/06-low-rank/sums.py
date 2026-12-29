"""The numbers of A1 13.6: the wire, the test card of five pieces, the two heaviest pieces and the mixtures of Oliver."""
from itertools import combinations
from math import cos, hypot, isclose, radians, sin

W = (20, 10, 4, 2, 1)
P = ((1,)*8, (1, 1, 1, 1, -1, -1, -1, -1), (1, 1, -1, -1, -1, -1, 1, 1), (1, 1, -1, -1, 1, 1, -1, -1), (1, -1, -1, 1, 1, -1, -1, 1))


def flat(w, u, v):
    return [[w*a*b for b in v] for a in u]


def plus(*ms):
    return [[sum(m[i][j] for m in ms) for j in range(8)] for i in range(8)]


def score(a, b):
    """The mean of the squares of the mistakes of all 64 dots."""
    return sum((a[i][j]-b[i][j])**2 for i in range(8) for j in range(8))/64


def mix(t):
    """The second and the third piece mixed into one flat piece by the angle t, with the best weight."""
    c, s = cos(radians(t)), sin(radians(t))
    u = [c*a+s*b for a, b in zip(P[1], P[2], strict=True)]
    return flat(10*c*c+4*s*s, u, u), 10*c*c+4*s*s


# The big picture: a thousand rows of a thousand dots, two numbers in a second.
sec = 1000*1000//2
assert sec == 500000 and divmod(sec, 86400) == (5, 68000) and 68000/3600 > 18.8       # five days and almost 19 hours
assert 1000+1000+1 == 2001 and 20*2001 == 40020 and 40020//2 == 5*3600+33*60+30
start = 11*3600+20010
assert (start//3600, start % 3600//60, start % 60) == (16, 33, 30)
end = start+90*60
assert (end//3600, end % 3600//60) == (18, 3)                                          # three minutes after six
# The patterns are square to each other, so the weights are the wheels.
assert all(sum(a*b for a, b in zip(p, q, strict=True)) == (8 if p is q else 0) for p in P for q in P)
pieces = [flat(w, p, p) for w, p in zip(W, P, strict=True)]
CARD = plus(*pieces)
assert max(max(r) for r in CARD) == 37 and min(min(r) for r in CARD) == 7
assert CARD[0][0] == 20+10+4+2+1 == 37 and CARD[0][1] == 20+10+4+2-1 == 35
assert score(CARD, flat(0, P[0], P[0])) == sum(w*w for w in W) == 521
assert 8*8//2 == 32 and 8+8+1 == 17 and 2*17//2 == 17 and 5*17 == 85 > 64
# The two heaviest leave 21, and no other two of the five do better.
two = {(i, j): score(CARD, plus(pieces[i], pieces[j])) for i, j in combinations(range(5), 2)}
assert two[0, 1] == 21 == 16+4+1 == min(two.values()) and two[0, 2] == 105 and 521-21 == 500 and round(500/521*100, 2) == 95.97
# The mixtures of Oliver.
m, w = mix(45)
assert isclose(w, 7) and isclose(score(CARD, plus(pieces[0], m)), 72)
m, w = mix(10)
assert round(score(CARD, plus(pieces[0], m)), 1) == 24.6
errs = [score(CARD, plus(pieces[0], mix(t)[0])) for t in range(91)]
assert errs == sorted(errs) and isclose(errs[0], 21) and isclose(errs[90], 105)
# Of any mixture of the three heaviest spokes the card makes at least 4 times its length.
for a in range(0, 360, 15):
    for b in range(-90, 91, 15):
        c = (cos(radians(a))*cos(radians(b)), sin(radians(a))*cos(radians(b)), sin(radians(b)))
        assert hypot(*(w*x for w, x in zip(W, c, strict=False))) >= 4-1e-9
# Puzzles.
assert (3+2+1, 9+4+1) == (6, 14) and 10*(200+300+1) == 5010 and 200*300 == 60000
assert score(flat(1, P[0], P[0]), flat(1, P[0], P[0])) == 0
print('ok')
