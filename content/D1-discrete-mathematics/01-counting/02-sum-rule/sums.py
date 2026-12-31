"""The numbers of D1 1.2: ropes on two shelves, squares in a window, and pulleys with and without oil."""
from itertools import combinations, product

UPPER, LOWER = 4, 3             # ropes that lie on one shelf only. One more rope lies on both.
PANES = 3
PULLEYS, EACH = 100, 5


def squares(n):
    """All squares whose corners are nails of a grid with n by n panes, as (corner, side vector) with the corners in a set."""
    nails = set(product(range(n + 1), repeat=2))
    found = {}
    for a, b in product(range(n + 1), range(n + 1)):
        if a == 0:
            continue
        for x, y in nails:
            corners = frozenset([(x, y), (x + a, y + b), (x + a - b, y + a + b), (x - b, y + a)])
            if corners <= nails:
                found[corners] = (a, b)
    return found


if __name__ == '__main__':
    upper = {f'u{i}' for i in range(UPPER)}
    lower = {f'l{i}' for i in range(LOWER)}
    assert len(upper | lower) == 4 + 3 == 7
    # Alice's tickets 1, 2, 3 become 5, 6, 7
    assert [*range(1, 5), *(n + 4 for n in range(1, 4))] == list(range(1, 8))
    both = {'long'}
    assert len(upper | both) == 5 and len(lower | both) == 4 and 5 + 4 == 9
    assert len(upper | lower | both) == 8 == 5 + 4 - 1 == 4 + 3 + 1
    # the window: straight squares by size, then all squares on the sixteen nails
    found = squares(PANES)
    straight = [v for v in found.values() if v[1] == 0]
    assert [sum(a == k for a, _ in straight) for k in (1, 2, 3)] == [9, 4, 1] and len(straight) == 14
    tilted = [v for v in found.values() if v[1]]
    assert sorted(tilted) == [(1, 1)] * 4 + [(1, 2), (2, 1)] and len(found) == 20
    # a second search without any idea: four nails with four equal sides and two equal diagonals
    nails, n = list(product(range(4), repeat=2)), 0
    for four in combinations(nails, 4):
        d = sorted((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for p, q in combinations(four, 2))
        n += d[0] == d[3] and d[4] == d[5] == 2 * d[0]
    assert n == 20
    # the pulleys
    oiled = [k for k in range(1, PULLEYS + 1) if k % EACH == 0]
    assert len(oiled) == 20 and PULLEYS - len(oiled) == 80
    # questions: numbers below 1000 that are written with one digit; the window with 2 by 2 panes
    same = [k for k in range(1, 1000) if len(set(str(k))) == 1]
    assert [sum(len(str(k)) == d for k in same) for d in (1, 2, 3)] == [9, 9, 9] and len(same) == 27
    two = squares(2).values()
    assert sum(b == 0 for _, b in two) == 5 and sum(b > 0 for _, b in two) == 1
    # 30 people, 18 with a hammer, 15 with a saw, 7 with both
    assert 18 + 15 - 7 == 26 and 30 - 26 == 4
