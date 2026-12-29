"""Check the numbers of A1 6.4: the plate of an arrow gate, the gate for garlands, the machine on four bolts, the baskets and the puzzles."""


def go(plate, v):
    return tuple(sum(a*b for a, b in zip(row, v, strict=True)) for row in plate)


# the entry in the book: 4 to the right and 2 up
A = [(2, 1), (1, 3)]
assert go(A, (1, 0)) == (2, 1) and go(A, (0, 1)) == (1, 3) and go(A, (4, 2)) == (10, 10)
assert (4*2+2*1, 4*1+2*3) == (10, 10)

# the gate for garlands: a + bx + cx^2 becomes its steepness b + 2cx
D = [(0, 1, 0), (0, 0, 2)]
at = lambda p, x: sum(c*x**i for i, c in enumerate(p))
for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (5, 3, 4), (-1, 2, .5)):
    q = go(D, p)
    for x in (-2, -1, 0, 1, 1.5):
        h = 1e-6
        assert abs((at(p, x+h)-at(p, x-h))/(2*h)-at(q, x)) < 1e-6
assert go(D, (5, 3, 4)) == (3, 8)
# two garlands that begin in the same place and the same direction, and are not the same
assert at((1, 1, 0), 0) == at((1, 1, 1), 0) and go(D, (1, 1, 0))[0] == go(D, (1, 1, 1))[0] and go(D, (1, 1, 0)) != go(D, (1, 1, 1))
# other keys on the near side: 1, 1 + x, 1 + x + x^2 give another plate for the same gate
assert [go(D, k) for k in ((1, 0, 0), (1, 1, 0), (1, 1, 1))] == [(0, 0), (1, 0), (1, 2)]

# the machine from the shed
M = [(2, 1), (1, 1)]
assert go(M, (1, 0)) == (2, 1) and go(M, (0, 1)) == (1, 1)
assert [go(M, p) for p in ((1, 0), (1, 3), (2, 2))] == [(2, 1), (5, 4), (6, 4)]

# the shop at home: price in cents and weight in grams for one apple, one egg, one bun
S = [(40, 30, 60), (150, 60, 80)]
baskets = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
bills = [go(S, k) for k in baskets]
assert bills == [(70, 210), (90, 140), (100, 230)]
apple = tuple((a+c-b)//2 for a, b, c in zip(*bills, strict=True))
assert apple == (40, 150) and go(S, (3, 2, 5)) == (480, 970)

# puzzles
assert go([(3, 0), (1, 2)], (2, 5)) == (6, 12)
assert (2-1, 5-3) == (1, 2) and (3-(1, 2)[0], 3-(1, 2)[1]) == (2, 1)
print('6.4 ok')
