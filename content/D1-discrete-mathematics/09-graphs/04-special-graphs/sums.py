"""The numbers of D1 9.4: paths, rings, stars, complete graphs, two sides, cubes, and the graph of the ten watches."""
from itertools import combinations, product


def path(n):
    return range(n), [(i, i + 1) for i in range(n - 1)]


def ring(n):
    return range(n), [(i, (i + 1) % n) for i in range(n)]


def star(q):
    return range(q + 1), [(0, i) for i in range(1, q + 1)]


def complete(n):
    return range(n), list(combinations(range(n), 2))


def sides(p, q):
    return range(p + q), [(i, p + j) for i in range(p) for j in range(q)]


def cube(d):
    dots = [''.join(x) for x in product('01', repeat=d)]
    return dots, [(a, b) for a, b in combinations(dots, 2) if sum(x != y for x, y in zip(a, b, strict=True)) == 1]


WATCHES = [''.join(x) for x in combinations('12345', 2)]
PETERSEN = WATCHES, [(a, b) for a, b in combinations(WATCHES, 2) if not set(a) & set(b)]
RING5 = ['12', '34', '15', '23', '45']                       # a ring of five in it


def degrees(graph):
    dots, lines = graph
    return [sum(v in e for e in lines) for v in dots]


def hats(graph):
    """Can one give each dot one of two kinds of hats so that each line has both kinds?"""
    dots, lines = graph
    dots = list(dots)
    return any(all(h[dots.index(a)] != h[dots.index(b)] for a, b in lines) for h in product((0, 1), repeat=len(dots)))


if __name__ == '__main__':
    for n in range(1, 9):
        assert len(path(n)[1]) == n - 1 and hats(path(n)) and hats(star(n)) and len(star(n)[1]) == n
        assert len(complete(n)[1]) == n * (n - 1) // 2 and hats(complete(n)) == (n <= 2)
        if n >= 3:
            assert len(ring(n)[1]) == n and hats(ring(n)) == (n % 2 == 0) and set(degrees(ring(n))) == {2}
    for p, q in product(range(1, 5), repeat=2):
        assert len(sides(p, q)[1]) == p * q and hats(sides(p, q))
    for d in range(1, 5):
        dots, lines = cube(d)
        assert len(dots) == 2 ** d and len(lines) == d * 2 ** (d - 1) and set(degrees((dots, lines))) == {d}
        assert all((a.count('1') + b.count('1')) % 2 == 1 for a, b in lines)
    assert [len(cube(d)[1]) for d in (1, 2, 3, 4)] == [1, 4, 12, 32]
    dots, lines = PETERSEN
    joined = {frozenset(e) for e in lines}
    assert len(dots) == 10 and len(lines) == 15 and set(degrees(PETERSEN)) == {3} and not hats(PETERSEN)
    assert not any(all(frozenset(e) in joined for e in combinations(t, 2)) for t in combinations(dots, 3))
    for a, b in combinations(dots, 2):
        common = [c for c in dots if {frozenset((a, c)), frozenset((b, c))} <= joined]
        assert len(common) == (0 if frozenset((a, b)) in joined else 1)
    assert all(frozenset((RING5[i], RING5[(i + 1) % 5])) in joined for i in range(5))
    assert 10 * 9 // 2 - 15 == 30
    print('ok')
