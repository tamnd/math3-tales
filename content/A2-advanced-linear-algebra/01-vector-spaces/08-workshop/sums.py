"""The numbers of the workshop: cranks on clocks with 5 to 12 hours, three coins, six dinners, and the puzzles."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd

HOURS = range(5, 13)                                                # the locks of the play


def turn(hours, wheel):
    """All places of the hand, from 0 on, until it is at 1 or back at 0."""
    way = [0]
    while way[-1] != 1 and (len(way) == 1 or way[-1]):
        way.append((way[-1] + wheel) % hours)
    return way


def opens(hours):
    """The wheels that open a lock, each with its number of turns."""
    return {w: len(turn(hours, w)) - 1 for w in range(1, hours) if turn(hours, w)[-1] == 1}


N = 5                                                               # guests at a table, tables in the room
GUESTS = list(product(range(N), repeat=2))
STEPS = [(0, 1)] + [(1, m) for m in range(N)]                       # one step for each evening


def table(step, guest, n=N):
    """All places that one gets to from a guest with the same step again and again."""
    return frozenset(tuple((g + k * s) % n for g, s in zip(guest, step, strict=True)) for k in range(n))


def number(m, x, y):
    """The table of the guest (x, y) on the evening with the step (1, m), or (0, 1) for m = None."""
    return x if m is None else (y - m * x) % N


def span(family, q):
    size = len(family[0])
    return {tuple(sum(a * v[i] for a, v in zip(t, family, strict=True)) % q for i in range(size)) for t in product(range(q), repeat=len(family))}


if __name__ == '__main__':
    # 1. the crank
    assert opens(12) == {1: 1, 5: 5, 7: 7, 11: 11} and opens(6) == {1: 1, 5: 5}
    assert opens(5) == {1: 1, 2: 3, 3: 2, 4: 4} and opens(7) == {1: 1, 2: 4, 3: 5, 4: 2, 5: 3, 6: 6}
    assert opens(8) == {1: 1, 3: 3, 5: 5, 7: 7} and opens(9) == {1: 1, 2: 5, 4: 7, 5: 2, 7: 4, 8: 8}
    assert opens(10) == {1: 1, 3: 7, 7: 3, 9: 9} and opens(11) == {1: 1, 2: 6, 3: 4, 4: 3, 5: 9, 6: 2, 7: 8, 8: 7, 9: 5, 10: 10}
    assert turn(12, 10) == [0, 10, 8, 6, 4, 2, 0] and turn(12, 5) == [0, 5, 10, 3, 8, 1]
    for n in range(2, 60):
        assert set(opens(n)) == {w for w in range(1, n) if gcd(w, n) == 1}
        for w in range(1, n):
            reached = {w * k % n for k in range(n)}
            d = min((h for h in reached if h), default=n)
            assert d == gcd(w, n) and reached == set(range(0, n, d))
    assert sum(len(opens(n)) for n in HOURS) == 4 + 2 + 6 + 4 + 6 + 4 + 10 + 4 == 40 and sum(n - 1 for n in HOURS) == 60
    # 2. the coins: heads is 1, and one pull turns two coins
    moves = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
    plane = span(moves, 2)
    start = (1, 0, 0)
    seen = {tuple((a + b) % 2 for a, b in zip(start, v, strict=True)) for v in plane}
    assert seen == {(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)} and len(plane) == 4
    for hidden in range(3):                                         # the two open coins fix the third, and they take each of the four values
        opened = {tuple(c for i, c in enumerate(s) if i != hidden): s[hidden] for s in seen}
        assert opened == {(0, 0): 1, (1, 0): 0, (0, 1): 0, (1, 1): 1}
    for n in range(2, 9):                                           # n coins: pairs reach half of all settings
        pairs = [tuple(int(i in p) for i in range(n)) for p in combinations(range(n), 2)]
        reach, edge = {(0,) * n}, [(0,) * n]
        while edge:
            v = edge.pop()
            for p in pairs:
                if (w := tuple((a + b) % 2 for a, b in zip(v, p, strict=True))) not in reach:
                    reach.add(w)
                    edge.append(w)
        assert len(reach) == 2 ** (n - 1)
    assert turn(12, 8) == [0, 8, 4, 0]
    # 3. the dinners
    evenings = [{table(s, g) for g in GUESTS} for s in STEPS]
    assert len(GUESTS) == 25 and len(evenings) == 6 == 24 // 4 and all(len(e) == 5 and all(len(t) == 5 for t in e) for e in evenings)
    for a, b in combinations(GUESTS, 2):
        assert sum(a in t and b in t for e in evenings for t in e) == 1
    for s, e in zip(STEPS, evenings, strict=True):
        m = None if s == (0, 1) else s[1]
        assert {frozenset(g for g in GUESTS if number(m, *g) == k) for k in range(N)} == e
    for e, f in combinations(evenings, 2):
        assert all(len(t & u) == 1 for t in e for u in f)
    assert table((1, 2), (0, 0)) == {(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)}
    six = [(0, 1)] + [(1, m) for m in range(6)]                      # on six hours it fails in both ways
    meets = {g: [s for s in six if g in table(s, (0, 0), 6)] for g in product(range(6), repeat=2) if any(g)}
    assert meets[3, 0] == [(1, 0), (1, 2), (1, 4)] and meets[2, 1] == [] and 35 == 7 * 5
    # the puzzles
    assert (3 * 4 + 6) % 7 == 4 and 3 * 5 % 7 == 1 and [x for x in range(7) if (3 * x + 6) % 7 == 4] == [4]
    shelf = [(x, y) for x, y in product(range(5), repeat=2) if (x + y) % 5 == 0]
    assert all(tuple((a + b) % 5 for a, b in zip(u, v, strict=True)) in shelf for u in shelf for v in shelf) and len(shelf) == 5
    assert 1 * 1 - 2 * 3 == -5 and all(any((k % p, 2 * k % p) == (3 % p, 1 % p) for k in range(p)) == (p == 5) for p in (2, 3, 5, 7, 11, 13, 17, 19, 23))
    free = [set(c) for r in range(6) for c in combinations(range(1, 6), r) if all(b - a > 1 for a, b in zip(c, c[1:], strict=False))]
    top = [s for s in free if not any(s < t for t in free)]
    assert sorted(map(sorted, top)) == [[1, 3, 5], [1, 4], [2, 4], [2, 5]] and len(free) == 13
    recipe = lambda a, b, x: a * (x - 1) + b * (x * x - 1)          # noqa: E731
    assert all(recipe(a, b, 1) == 0 for a, b in product(range(-3, 4), repeat=2))
    c = (Fraction(-7), Fraction(4), Fraction(3))                     # 3x² + 4x - 7
    assert sum(c) == 0 and c == (-4 - 3, 4, 3)
    plates = list(product(range(2), repeat=6))                       # two rows of three
    zero = [p for p in plates if p[0] == 0 and p[3] == 0]
    assert len(plates) == 64 and len(zero) == 16
    assert 4 ** 3 == 64 == 2 ** 6 and 63 // 3 == 21 and 63 // 1 == 63
    assert [n for n in range(2, 2000) if all(w * w % n == 1 for w in range(1, n) if gcd(w, n) == 1)] == [2, 3, 4, 6, 8, 12, 24]
    assert list(opens(24)) == [1, 5, 7, 11, 13, 17, 19, 23]
    assert 48 // 6 == 8 and 15 // 3 == 5
    # sixteen people: 0, 1, 2, 3 stand for 0, 1, w, w + 1, the sum is the exclusive or, and w w = w + 1
    times = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    people = list(product(range(4), repeat=2))
    plan = [{frozenset((g[0] ^ times[k][s[0]], g[1] ^ times[k][s[1]]) for k in range(4)) for g in people} for s in [(0, 1)] + [(1, m) for m in range(4)]]
    assert len(plan) == 5 and all(len(e) == 4 for e in plan) and all(sum(a in t and b in t for e in plan for t in e) == 1 for a, b in combinations(people, 2))
    assert [times[2][c] for c in range(4)] == [0, 2, 3, 1]
    # the next door: the lines of the direction (1, 2) and how they are added
    lines = {k: {g for g in GUESTS if number(2, *g) == k} for k in range(5)}
    assert all(((x + u) % 5, (y + v) % 5) in lines[(j + k) % 5] for j in lines for k in lines for x, y in lines[j] for u, v in lines[k])
    assert (1, 0) in lines[3] and (0, 4) in lines[4] and (1, 4) in lines[2] and (3, 3) in lines[2]
    assert (2, 2) in lines[3] and (1, 1) in lines[4]
    print('ok')
