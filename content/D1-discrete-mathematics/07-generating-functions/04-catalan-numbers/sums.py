"""The numbers of D1 7.4: shirts inside shirts, the line C with C = 1 + xCC, and its relatives."""
from functools import cache
from itertools import combinations, product
from math import comb, factorial

SIZE = 12


@cache
def ways(n):
    """All ways to hang n like shirts. A shirt is the tuple of the shirts in it, and a rope is a tuple of shirts. The first shirt has k others in it."""
    if n == 0:
        return ((),)
    return tuple((inside,) + right for k in range(n) for inside in ways(k) for right in ways(n - 1 - k))


def signs(rope):
    return ''.join('(' + signs(shirt) + ')' for shirt in rope)


def times(a, b, size=SIZE):
    a, b = list(a) + [0] * size, list(b) + [0] * size
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(size)]


def derivative(a):
    return [n * a[n] for n in range(1, len(a))]


def good(word):
    """Brackets that close properly."""
    height = 0
    for c in word:
        height += 1 if c == '(' else -1
        if height < 0:
            return False
    return height == 0


def products(letters):
    """All ways to put brackets into a product of letters in this order."""
    if len(letters) == 1:
        return [letters]
    return [f'({a}{b})' for k in range(1, len(letters)) for a in products(letters[:k]) for b in products(letters[k:])]


def cuts(m):
    """All ways to cut a polygon with m corners into triangles, found by trying all sets of m - 3 diagonals."""
    lines = [(a, b) for a, b in combinations(range(m), 2) if b - a > 1 and (a, b) != (0, m - 1)]
    cross = lambda p, q: p[0] < q[0] < p[1] < q[1] or q[0] < p[0] < q[1] < p[1]
    return [s for s in combinations(lines, m - 3) if not any(cross(p, q) for p, q in combinations(s, 2))]


C = [1]
while len(C) < SIZE:
    C.append(sum(C[k] * C[len(C) - 1 - k] for k in range(len(C))))
CC = times(C, C)
D = [1] + [-2 * c for c in C[:-1]]
OLIVER = [1, 2, 5, 14, 41]
FOUR = [[w for w in ways(4) if len(signs(w[0])) == 2 * k] for k in range(4)]


if __name__ == '__main__':
    assert C[:11] == [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796]
    for n in range(9):
        words = {signs(w) for w in ways(n)}
        assert len(words) == len(ways(n)) == C[n]
        if n < 8:
            assert words == {''.join(p) for p in product('()', repeat=2 * n) if good(p)}
    assert all(OLIVER[k] == 3 * OLIVER[k - 1] - 1 for k in range(1, 5)) and OLIVER[:4] == C[1:5] and OLIVER[4] + 1 == C[5]
    assert [len(g) for g in FOUR] == [5, 2, 2, 5] and [C[k] * C[4 - k] for k in range(5)] == [14, 5, 4, 5, 14]
    assert CC[:SIZE - 1] == C[1:] and C == [1] + CC[:SIZE - 1]
    assert D[:6] == [1, -2, -2, -4, -10, -28] and times(D, D) == [1, -4] + [0] * (SIZE - 2)
    assert derivative(D)[:5] == [-2, -4, -12, -40, -140]
    left = times([1, -4], derivative(D), SIZE - 1)
    assert left == [-2 * d for d in D[:-1]] and left[:5] == [-2, 4, 4, 8, 20]
    for a, b in ((C, D), ([1, 2, 3, 4], [5, 0, 7, 1])):
        a, b = times(a, [1]), times(b, [1])
        p, q = times(derivative(a), b, SIZE - 1), times(a, derivative(b), SIZE - 1)
        assert derivative(times(a, b)) == [u + v for u, v in zip(p, q, strict=True)]
    assert all((n + 1) * C[n] == (4 * n - 2) * C[n - 1] for n in range(1, SIZE))
    assert all(C[n] * (n + 1) == comb(2 * n, n) and C[n] == factorial(2 * n) // factorial(n) // factorial(n + 1) for n in range(SIZE))
    assert comb(8, 4) == 70 and comb(20, 10) == 184756 and 184756 // 11 == 16796
    for n in range(1, 7):
        assert len(cuts(n + 2)) == C[n] == len(products('abcdefgh'[:n + 1]))
    assert products('abcd') == ['(a(b(cd)))', '(a((bc)d))', '((ab)(cd))', '((a(bc))d)', '(((ab)c)d)']
    print('ok')
