"""Check the numbers of tale 6.5: two plates of one gate, the dictionary between them, and the shadow on the table."""
from fractions import Fraction as F


def mul(a, b):
    return [[sum(F(x)*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def use(a, v):
    return tuple(r[0] for r in mul(a, [[x] for x in v]))


def inv(a):
    (p, q), (r, s) = a
    d = F(p*s-q*r)
    return [[s/d, -q/d], [-r/d, p/d]]


A, B = [[2, 1], [1, 2]], [[3, 0], [0, 1]]
P = [[1, 1], [1, -1]]
Q = inv(P)
assert Q == [[F(1, 2), F(1, 2)], [F(1, 2), F(-1, 2)]] and mul(mul(Q, A), P) == B

# the rods of Oliver and the threads of Kora
assert use(A, (1, 0)) == (2, 1) and use(A, (0, 1)) == (1, 2) and use(A, (1, 1)) == (3, 3) and use(A, (1, -1)) == (1, -1)

# the pin: Kora says 2, 1 and Kester 3, 1. After the gate Kora says 6, 1 and Kester 7, 5
assert use(P, (2, 1)) == (3, 1) and use(A, (3, 1)) == (7, 5) and use(B, (2, 1)) == (6, 1) and use(P, (6, 1)) == (7, 5) and use(Q, (7, 5)) == (6, 1)
assert use(A, (2, 1)) == (5, 4)                                 # the mistake: Kora's numbers in Kester's plate
assert use(P, (3, 2)) == (5, 1) and use(A, (5, 1)) == (11, 7) and use(Q, (11, 7)) == (9, 2) == use(B, (3, 2))

# the shadow on the table, counted from its feet
feet, head, hand = (2, 1), (5, 4), (6, 4)
d = [tuple(a-b for a, b in zip(p, feet, strict=True)) for p in (head, hand)]
assert d == [(3, 3), (4, 3)] and [use(Q, v) for v in d] == [(3, 0), (F(7, 2), F(1, 2))]

# the puzzles
assert use(P, (4, 1)) == (5, 3) and use(Q, (2, 0)) == (1, 1)
assert mul(mul(Q, [[0, 1], [1, 0]]), P) == [[1, 0], [0, -1]]
W = [[1, 1], [0, 1]]
A3 = mul(mul(inv(W), A), W)
assert A3 == [[1, 0], [1, 3]] and use(A, (1, 0)) == (2, 1) and use(W, (1, 1)) == (2, 1) and use(W, (0, 3)) == (3, 3)
assert {m[0][0]+m[1][1] for m in (A, B, A3)} == {4} and 5+1 != 4

# where the story is not quite true: same sum, not the same gate. And the luck of Kora: the two dictionaries can be changed over
I, N = [[1, 0], [0, 1]], [[1, 1], [0, 1]]
assert I[0][0]+I[1][1] == N[0][0]+N[1][1] and I != N
assert mul(mul(P, A), Q) == B and mul(mul(W, A), inv(W)) != A3 and mul(P, P) == [[2, 0], [0, 2]]

# the play: for each customer, which rows of three cards give the right plate for all pins
good = {}
for name, d in (('kora', P), ('william', W)):
    cards = {'d': d, 'b': inv(d), 'k': A}
    want = mul(mul(inv(d), A), d)
    good[name] = [x+y+z for x in 'dbk' for y in 'dbk' for z in 'dbk' if mul(cards[z], mul(cards[y], cards[x])) == want]
assert good == {'kora': ['dkb', 'bkd'], 'william': ['dkb']}, good
print('sums of 6.5: ok')
