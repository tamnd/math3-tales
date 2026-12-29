"""Every number of A1 5.1 that a reader can check. A key is a list: how far one turn moves each bolt."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

T, W, C = (2, 1), (-1, 0), (1, 1)                            # Thomas, William, Clara


def turn(*parts):
    """The bolts after some turns, given as pairs of a number and a key."""
    return tuple(sum(c * k[i] for c, k in parts) for i in range(len(parts[0][1])))


def rank(rows):
    """The number of independent rows, by elimination with fractions."""
    M, r = [[F(x) for x in row] for row in rows], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            f = M[i][c] / M[r][c]
            M[i] = [x - f * y for x, y in zip(M[i], M[r], strict=True)]
        r += 1
    return r


assert turn((1, T), (1, W)) == C and turn((1, C), (-1, W)) == T and turn((1, C), (-1, T)) == W
assert turn((1, T), (1, W), (-1, C)) == (0, 0)
assert all(rank(p) == 2 for p in combinations((T, W, C), 2)) and rank((T, W, C)) == 2
assert [p for p in product(range(-9, 10), repeat=2) if turn((p[0], T), (p[1], W)) == (0, 0)] == [(0, 0)]
assert turn((2, T), (-1, (4, 2))) == (0, 0) and turn((0, T), (5, (0, 0))) == (0, 0)
assert 212 - 172 == 40 and comb(40, 3) == 9880 and comb(40, 4) == 91390

P1 = ((1, -1, 0), (0, 1, -1), (-1, 0, 1))                    # puzzle 1
assert turn(*((1, k) for k in P1)) == (0, 0, 0) and all(rank(p) == 2 for p in combinations(P1, 2))
assert rank(((1, 1, 0), (0, 1, 1), (1, 0, 1))) == 3          # puzzle 2
four = ((2, 1, 0), (-1, 0, 0), (1, 1, 0), (0, 0, 1))         # puzzle 3
assert rank(four) == 3
assert [rank(four[:i] + four[i + 1:]) for i in range(4)] == [3, 3, 3, 2]

S3 = list(permutations(range(3)))                            # the postcard: six dances of three, made from two
made, new = {(0, 1, 2)}, {(0, 1, 2)}
while new:
    new = {tuple(p[i] for i in g) for p in new for g in ((1, 0, 2), (1, 2, 0))} - made
    made |= new
assert len(S3) == 6 and made == set(S3)
