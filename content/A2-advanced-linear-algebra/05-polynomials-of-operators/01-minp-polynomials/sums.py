"""Check the numbers of tale 5.1: the cake, the sheet, the gingerbread, the divisions and the puzzles."""
from fractions import Fraction as F
from math import gcd


def trim(p):
    p = [F(c) for c in p]
    while p and p[-1] == 0:
        p.pop()
    return p


def mul(p, q):
    r = [F(0)]*(len(p)+len(q))
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return trim(r)


def add(p, q, c=1):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0)+c*(q[i] if i < len(q) else 0) for i in range(n)])


def divide(a, b):
    """a = q b + r, and r is shorter than b. The lists begin with the jar 1."""
    q, r, b = [], trim(a), trim(b)
    while len(r) >= len(b):
        piece = [F(0)]*(len(r)-len(b))+[r[-1]/b[-1]]
        q, r = add(q, piece), add(r, mul(piece, b), -1)
    return q, r


def common(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, divide(a, b)[1]
    return [c/a[-1] for c in a]


at = lambda p, x: sum(c*x**i for i, c in enumerate(p))
CAKE, SHEET, FINGER = [-1, 0, 0, 1], [-1, 0, 1], [-1, 1]
GINGER, BAR = [1, 0, 1], [1, 1]

# the table of Oliver
assert [(at(CAKE, x), at(SHEET, x), gcd(at(CAKE, x), at(SHEET, x))) for x in (4, 5, 7)] == [(63, 15, 3), (124, 24, 4), (342, 48, 6)]
assert all(gcd(at(CAKE, x), at(SHEET, x)) == x-1 for x in range(2, 500))
assert 124 % 3 and 24 % 3 == 0
# the gingerbread: always two for odd tins, and nothing for even ones
assert [(at(GINGER, x), at(BAR, x)) for x in (3, 5, 7, 4)] == [(10, 4), (26, 6), (50, 8), (17, 5)]
assert all(gcd(at(GINGER, x), at(BAR, x)) == (2 if x % 2 else 1) for x in range(2, 500))
# the divisions of Alice
assert divide(CAKE, SHEET) == ([0, 1], FINGER) and divide(SHEET, FINGER) == (BAR, [])
assert divide(CAKE, FINGER) == ([1, 1, 1], []) and common(CAKE, SHEET) == FINGER
assert add(CAKE, mul([0, 1], SHEET), -1) == FINGER
assert divide(GINGER, BAR) == ([-1, 1], [2]) and common(GINGER, BAR) == [1]
# the tin of six thumbs, and the three lots
assert (at(CAKE, 6), at(SHEET, 6)) == (215, 35) and (215//5, 35//5, 43+7) == (43, 7, 50) and (36, 6, 1) == (6**2, 6, 1)
# the third job of the play
A, B = mul(FINGER, [1, 0, 1]), mul(FINGER, [2, 1])
assert (A, B) == ([-1, 1, -1, 1], [-2, 1, 1]) and divide(A, B) == ([-2, 1], [-5, 5]) and divide(B, FINGER) == ([2, 1], [])
# the puzzles
assert divide([1, 0, 0, 0, 1], [1, 1, 1]) == ([0, -1, 1], [1, 1])
assert common([-1, 0, 0, 0, 1], [-1, 0, 0, 1]) == [-1, 1] and divide([-1, 0, 0, 0, 1], CAKE) == ([0, 1], [-1, 1])
assert common([-1, 0, 0, 0, 0, 0, 1], [-1, 0, 0, 0, 1]) == [-1, 0, 1]
assert divide([5, -3, 0, 1], [-2, 1])[1] == [7] and at([5, -3, 0, 1], 2) == 7
# on the clock with two hours: x + x^2 is always nought, and x^2 + 1 is a square
assert all((x+x*x) % 2 == 0 for x in (0, 1)) and [c % 2 for c in mul([1, 1], [1, 1])] == [1, 0, 1]
print('5.1 ok')
