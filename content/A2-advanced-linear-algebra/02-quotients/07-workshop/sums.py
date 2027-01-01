"""The numbers of the workshop of A2 Chapter 2. Each claim is checked, the small cases one by one."""
from fractions import Fraction as Q
from itertools import combinations, product

LIGHT, OLIVER, ALICE = (2, 1), (1, 1), [(-3, -1), (-1, 0), (3, 2)]
RULES = {
    'side': lambda x, y: (x, y + 1),
    'uneven': lambda x, y: (2 * x, 3 * y),
    'mirror': lambda x, y: (x, -y),
    'cross': lambda x, y: (4 * y, x),
    'push': lambda x, y: (x + y, y),
    'row': lambda x, y: (x - 2 * y, 0),
}
WORKS = {'side': True, 'uneven': False, 'mirror': False, 'cross': True, 'push': False, 'row': True}
VIEWS = {(1, 0): 3, (1, 1): 5, (2, 1): 7, (3, 1): 9}
BEANS = list(product(range(3), repeat=2))
COINS = (2, 3, 7)
GROUPS = {4: (4, 5, 6, 7), 2: (2, 3, 6, 7), 1: (1, 3, 5, 7)}


def slat(p):
    return 2 * p[1] - p[0]


def along(p, d=LIGHT):
    """Is the step p a multiple of d?"""
    return p[0] * d[1] == p[1] * d[0]


def step(rule):
    """What becomes of the step (2, 1) from Oliver to Alice's place (3, 2)."""
    a, b = RULES[rule](*OLIVER), RULES[rule](*ALICE[-1])
    return b[0] - a[0], b[1] - a[1]


def name(bean, d):
    """Two beans hide one another along d exactly when this number is the same."""
    return d[0] * bean[1] - d[1] * bean[0]


def total(coins):
    """The trick with the groups: an odd number of heads in a group counts."""
    return sum(v for v, g in GROUPS.items() if len(set(g) & set(coins)) % 2)


def turn(coins, k):
    return set(coins) ^ ({k} if k else set())


def poly(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


if __name__ == '__main__':
    # experiment 1
    assert {slat(p) for p in [OLIVER, *ALICE]} == {1}
    for r, f in RULES.items():
        ok = all(slat(f(a, b)) == slat(f(a + 2 * t, b + t)) for a in range(-4, 5) for b in range(-4, 5) for t in range(-3, 4))
        assert ok == WORKS[r] == along(step(r)), r
        assert all((slat(f(*a)) == slat(f(*OLIVER))) == ok for a in ALICE), r  # in the play one look decides
        assert all(-6 <= x <= 8 and -3 <= y <= 6 for x, y in (f(*p) for p in [OLIVER, *ALICE])), r
    table = {r: (f(1, 1), slat(f(1, 1)), f(3, 2), slat(f(3, 2)), step(r)) for r, f in RULES.items()}
    assert table == {
        'side': ((1, 2), 3, (3, 3), 3, (2, 1)), 'uneven': ((2, 3), 4, (6, 6), 6, (4, 3)), 'mirror': ((1, -1), -3, (3, -2), -7, (2, -1)),
        'cross': ((4, 1), -2, (8, 3), -2, (4, 2)), 'push': ((2, 1), 0, (5, 2), -1, (3, 1)), 'row': ((-1, 0), 1, (-1, 0), 1, (0, 0))}
    # experiment 2: nine beans, and how many one sees
    for d, n in VIEWS.items():
        assert len({name(b, d) for b in BEANS}) == n
        pairs = [(p, q) for p, q in combinations(BEANS, 2) if along((q[0] - p[0], q[1] - p[1]), d)]
        classes = []  # the second way: beans that differ by a multiple of d stand together
        for b in BEANS:
            home = next((c for c in classes if along((b[0] - c[0][0], b[1] - c[0][1]), d)), None)
            home.append(b) if home else classes.append([b])
        assert len(classes) == n and (d != (2, 1) or len(pairs) == 2)
    assert 9 - 2 == 7
    # experiment 3: each of the 128 rows is at most one coin away from a signal
    rows = [{k for k in range(1, 8) if bits >> k & 1} for bits in range(0, 256, 2)]
    assert len(rows) == 128
    for row in rows:
        x = 0
        for k in row:
            x ^= k
        assert x == total(row)
        good = turn(row, total(row))
        assert total(good) == 0
        assert all(total(turn(good, k)) == k for k in range(8))
        assert sum(total(turn(row, k)) == 0 for k in range(8)) == 1
    assert total(COINS) == 6 and [len(set(g) & set(COINS)) for g in GROUPS.values()] == [1, 3, 2]
    after = turn(COINS, 6)
    assert after == {2, 3, 6, 7} and turn(after, 5) == {2, 3, 5, 6, 7} and total({2, 3, 5, 6, 7}) == 5
    assert [len(set(g) & {2, 3, 5, 6, 7}) for g in GROUPS.values()] == [3, 4, 3]
    # puzzle 1
    assert [slat(p) for p in ((4, 1), (0, -1), (6, 2), (1, 0))] == [-2, -2, -2, -1]
    # puzzle 2
    assert 3 + 3 - 2 == 4 == slat((0, 2))
    assert slat((1, 2)) == 3 and slat((3, 3)) == 3 and slat((2, 0)) == -2 == slat((4, 1))
    assert slat((1 + 3 + 2, 2 + 3 + 0)) == 4
    # puzzle 3: (x - y, y - z, z - x)
    for x, y, z in product(range(-3, 4), repeat=3):
        out = (x - y, y - z, z - x)
        assert sum(out) == 0 and (out == (0, 0, 0)) == (x == y == z)
    for a, b in product(range(-3, 4), repeat=2):
        x, y, z = a + b, b, 0
        assert (x - y, y - z, z - x) == (a, b, -a - b)
    # puzzle 4: steps (1, 1, 0) and (0, 1, 1)
    assert tuple(a - b - 2 * c for a, b, c in zip((1, 2, 3), (1, 1, 0), (0, 0, 0), strict=True)) == (0, 1, 3)
    assert tuple(a - b for a, b in zip((0, 1, 3), (0, 1, 1), strict=True)) == (0, 0, 2)
    for x, y, z in product(range(-3, 4), repeat=3):
        one = (0, y - x, z)
        assert (0, 0, one[2] - one[1]) == (0, 0, x - y + z)
    assert 1 - 2 + 3 == 2
    # puzzle 5: stretch by a and by b
    for a, b in product(range(-4, 5), repeat=2):
        assert along((2 * a, b)) == (a == b)
    # puzzle 6: two coins turned
    assert all(total(turn(turn(after, i), j)) not in (0, i, j) for i, j in combinations(range(1, 8), 2))
    assert total(turn(turn(after, 3), 5)) == 6
    three = turn(turn(turn(after, 3), 5), 6)
    assert total(three) == 0 and three != after and len(three ^ after) == 3
    # puzzle 7: (1 + x)^5 without x^3 and higher
    p = [1]
    for _ in range(5):
        p = poly(p, [1, 1])
    assert p == [1, 5, 10, 10, 5, 1] and p[:3] == [1, 5, 10]
    short = [1]
    for _ in range(5):
        short = poly(short, [1, 1])[:3]
    assert short == [1, 5, 10]
    at = Q(1, 100)
    assert sum(c * at ** k for k, c in enumerate(short)) == Q(1051, 1000) and round(float((1 + at) ** 5), 5) == 1.05101
    assert (1 + at) ** 5 == Q(10510100501, 10 ** 10)
    # puzzle 9: two ways back from the number of a slat
    assert all(slat((-n, 0)) == n == slat((0, Q(n, 2))) for n in range(-9, 10))
    assert slat((5, 2)) == -1 and (4 + 1, 2 + 0) == (5, 2) == (5 + 0, Q(5, 2) - Q(1, 2))
    assert along((4, 2)) and along((5, Q(5, 2))) and (2 * 2, 2 * 1) == (4, 2)
    # puzzle 10: at the powers of one prime only one of the three rows has a 1
    for prime in (2, 3, 5):
        assert all([prime ** k % q == 0 for q in (2, 3, 5)] == [q == prime for q in (2, 3, 5)] for k in range(1, 20))
    # the next door
    assert 3 + 0 == 2 + 1 and 2 * 1 + 2 * -1 == 0 and 1 != 0
    print('ok')
