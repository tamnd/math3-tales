"""Numbers of A2 12.1: signed areas of copper sheets, and rules that turn their sign."""
from itertools import permutations, product

U, V, W = (2, 1), (1, 3), (-1, -2)


def add(*many):
    return tuple(sum(c) for c in zip(*many, strict=True))


def times(c, u):
    return tuple(c * x for x in u)


def area(u, v):
    """The rule in the cover of the book."""
    return u[0] * v[1] - u[1] * v[0]


def shoelace(points):
    """Twice the area of a polygon, with its sign. The second way to an area."""
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, points[1:] + points[:1], strict=True))


def swaps(order):
    """The number of pairs that stand the wrong way round."""
    return sum(a > b for i, a in enumerate(order) for b in order[i + 1:])


def sorted_by_swaps(order):
    """Sort with exchanges of two neighbours and count them."""
    order, n = list(order), 0
    for _ in order:
        for i in range(len(order) - 1):
            if order[i] > order[i + 1]:
                order[i], order[i + 1], n = order[i + 1], order[i], n + 1
    return n


def volume(*rows):
    """The alternating rule for as many edges as numbers, with the value 1 for the unit box: the sum over all orders."""
    total = 0
    for p in permutations(range(len(rows))):
        term = (-1) ** swaps(p)
        for i, j in enumerate(p):
            term *= rows[i][j]
        total += term
    return total


ORDERS = [(p, sorted_by_swaps(p), (-1) ** swaps(p)) for p in permutations((1, 2, 3))]

if __name__ == '__main__':
    assert area(U, V) == 5 and area(V, U) == -5 and area(U, U) == 0
    # 5 by cutting: a rectangle of 3 by 4 without two pairs of triangles and two tiles; and by the shoelace rule
    assert 3 * 4 - 2 * 1 - 2 * 1 - 3 * 1 == 5
    assert shoelace([(0, 0), U, add(U, V), V]) == 2 * 5
    # the two edges V and W, and their sum
    assert add(V, W) == (0, 1) and area(U, W) == -3 and area(U, add(V, W)) == 2 == area(U, V) + area(U, W)
    assert shoelace([(0, 0), U, add(U, W), W]) == -6
    assert area(U, add(V, U)) == 5 and area(U, times(2, V)) == 10
    assert add(V, times(-1, U)) == (-1, 2) and area(U, (-1, 2)) == 5 and add(U, V) == (3, 4) and area(U, (3, 4)) == 5
    # the rule is fair to each edge, equal edges give 0, and then a change of places turns the sign
    small = list(product(range(-2, 3), repeat=2))
    for a, b, c in product(small, repeat=3):
        assert area(a, add(b, c)) == area(a, b) + area(a, c) and area(add(a, b), c) == area(a, c) + area(b, c)
    assert all(area(a, b) == -area(b, a) and area(a, a) == 0 for a in small for b in small)
    # the four products of the two sums
    table = [[U[i] * V[j] for j in range(2)] for i in range(2)]
    assert table == [[2, 6], [1, 3]] and table[0][1] - table[1][0] == 5
    # three edges
    assert [(o, n, s) for o, n, s in ORDERS] == [
        ((1, 2, 3), 0, 1), ((1, 3, 2), 1, -1), ((2, 1, 3), 1, -1), ((2, 3, 1), 2, 1), ((3, 1, 2), 2, 1), ((3, 2, 1), 3, -1)]
    assert len(list(product(range(3), repeat=3))) == 27 and sum(len(set(p)) == 3 for p in product(range(3), repeat=3)) == 6
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert volume(*e) == 1 and volume(e[2], e[0], e[1]) == 1 and volume(e[1], e[0], e[2]) == -1
    assert volume((2, 0, 0), (0, 3, 0), (0, 0, 1)) == 6 and volume((1, 2, 0), (0, 1, 3), add((1, 2, 0), (0, 1, 3))) == 0
    # on a clock with two hours: x1*y1 does not feel a change of places, plus is minus, and equal edges can give 1
    two = list(product((0, 1), repeat=2))
    assert all(a[0] * b[0] % 2 == -b[0] * a[0] % 2 for a in two for b in two) and (1 * 1) % 2 == 1
    print('A2 12.1: ok')
