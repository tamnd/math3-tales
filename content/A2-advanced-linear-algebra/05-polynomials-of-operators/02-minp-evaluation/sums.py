"""Check the numbers of tale 5.2: the trainer, the mistake of Oliver, the order of two recipes, the gauge and the puzzles."""
I2 = [[1, 0], [0, 1]]


def mul(A, B):
    return [[sum(a*b for a, b in zip(r, c, strict=False)) for c in zip(*B, strict=False)] for r in A]


def comb(*parts):
    """The sum of number times plate."""
    n = len(parts[0][1])
    return [[sum(c*P[i][j] for c, P in parts) for j in range(n)] for i in range(n)]


def put(p, A):
    """Put the plate A into the recipe p. The list p begins with the jar 1."""
    n = len(A); one = [[int(i == j) for j in range(n)] for i in range(n)]
    S, Q = [[0]*n for _ in range(n)], one
    for c in p:
        S, Q = comb((1, S), (c, Q)), mul(A, Q)
    return S


def run(A, v, k):
    out = [v]
    for _ in range(k):
        out.append([sum(a*x for a, x in zip(r, out[-1], strict=False)) for r in A])
    return out


def mix(p, slips):
    return [sum(c*s[i] for c, s in zip(p, slips, strict=False)) for i in range(len(slips[0]))]


M, WISH = [[1, 1], [1, 0]], [-1, 1, 0, 1]
slips = run(M, [1, 0], 3)
assert slips == [[1, 0], [1, 1], [2, 1], [3, 2]] and mix(WISH, slips) == [3, 3]
# Oliver takes one off each dial
both = lambda v: [a+b for a, b in zip(run(M, v, 3)[3], run(M, v, 1)[1], strict=False)]
oliver = lambda v: [a-1 for a in both(v)]
assert both([1, 0]) == [4, 3] and oliver([1, 0]) == [3, 2] and oliver([0, 0]) == [-1, -1]
assert oliver([2, 0]) == [7, 5] != [6, 4] and mix(WISH, run(M, [2, 0], 3)) == [6, 6] and mix(WISH, run(M, [0, 0], 3)) == [0, 0]
# the mixture is one plate, and it is three times the old one
assert put(WISH, M) == [[3, 3], [3, 0]] == comb((3, M)) and mix(WISH, run(M, [0, 1], 3)) == [3, 0]
assert mul(M, M) == comb((1, M), (1, I2)) and put([0, 0, 0, 1], M) == [[3, 2], [2, 1]]
# two recipes one after the other, in both orders
p, q = [1, 1], [-1, 1]
a = mix(p, run(M, [1, 0], 1)); b = mix(q, run(M, [1, 0], 1))
assert (a, mix(q, run(M, a, 1))) == ([2, 1], [1, 1]) and (b, mix(p, run(M, b, 1))) == ([0, 1], [1, 1]) and mix([-1, 0, 1], slips) == [1, 1]
# the cracked gauge: slips 0 to 3, and the plate of Number Eight behind it
gauge = [7, 1, -4, 0]
assert sum(c*g for c, g in zip(WISH, gauge, strict=False)) == -6
# an arrow with a number: put the number in
S = [[2, 1], [1, 2]]
P = put([1, -3, 1], S)
val = lambda p, x: sum(c*x**k for k, c in enumerate(p))
assert P == [[0, 1], [1, 0]] and (val([1, -3, 1], 3), val([1, -3, 1], 1)) == (1, -1)
assert put([-2, 1], S) == P and (val([-2, 1], 3), val([-2, 1], 1)) == (1, -1)
# puzzles
B = [[1, 1], [0, 2]]
assert put([0, -3, 1], B) == mul(B, comb((1, B), (-3, I2))) == [[-2, 0], [0, -2]]
Z = [[0, 1], [0, 0]]
assert mul(comb((1, M), (1, Z)), comb((1, M), (-1, Z))) != comb((1, mul(M, M)), (-1, mul(Z, Z)))
# x^3 + x - 1 = (x + 1)(x^2 - x - 1) + 3x, and x^2 - x - 1 is nought on the plate
assert put([-1, -1, 1], M) == [[0, 0], [0, 0]]
assert all(x**3+x-1 == (x+1)*(x*x-x-1)+3*x for x in range(9))
assert put([-1, 0, 0, 0, 1], M) == comb((3, M), (1, I2)) == [[4, 3], [3, 1]] or put([0, 0, 0, 0, 1], M) == [[5, 3], [3, 2]]
print('5.2 ok')
