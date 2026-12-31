"""The numbers of the tale "Seven Lines through Zero": lamps, cords, lines, planes and cards over the clock with two hours."""
from fractions import Fraction
from itertools import combinations, permutations, product

SETTINGS = list(product((0, 1), repeat=3))
OLIVER = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
ALICE = [(1, 0, 0), (1, 1, 0), (1, 1, 1)]
DOTS = [v for v in SETTINGS if any(v)]


def add(*vs, q=2):
    return tuple(sum(c) % q for c in zip(*vs, strict=True))


def pulls(cords):
    """setting -> the ways to pull that give it, each way as a tuple of 0 and 1."""
    ways = {}
    for way in product((0, 1), repeat=len(cords)):
        lit = add((0,) * len(cords[0]), *[c for c, a in zip(cords, way, strict=True) if a])
        ways.setdefault(lit, []).append(way)
    return ways


def planes(n=3):
    """The planes through zero over the clock with two hours, each as the set of its three other points."""
    points = [v for v in product((0, 1), repeat=n) if any(v)]
    return sorted({tuple(sorted((u, v, add(u, v)))) for u, v in combinations(points, 2)})


def points(q, n):
    """The lines through zero over the clock with q hours, q prime: one point of each, whose first number that is not 0 is 1."""
    return [v for v in product(range(q), repeat=n) if any(v) and next(a for a in v if a) == 1]


def spread():
    """Seven days with five rows of three for fifteen people, so that no two walk together twice."""
    rows, people = planes(4), [v for v in product((0, 1), repeat=4) if any(v)]
    days = []

    def fill(day, left):
        if not left:
            days.append(frozenset(day))
            return
        for r in rows:
            if left[0] in r and set(r) <= set(left):
                fill([*day, r], [p for p in left if p not in r])
    fill([], people)

    def week(chosen, used):
        if len(chosen) == 7:
            return chosen
        r = next(r for r in rows if r not in used)
        for d in days:
            if r in d and not d & used:
                found = week([*chosen, d], used | d)
                if found:
                    return found
        return None
    return week([], frozenset())


if __name__ == '__main__':
    o, a = pulls(OLIVER), pulls(ALICE)
    assert len(SETTINGS) == 8 and set(o) == {(0, 0, 0), *OLIVER} and all(len(w) == 2 and sum(v) % 2 == 0 for v, w in o.items())
    assert o[0, 0, 0] == [(0, 0, 0), (1, 1, 1)] and o[1, 1, 0] == [(0, 1, 1), (1, 0, 0)]
    assert add(OLIVER[0], OLIVER[1]) == OLIVER[2]
    assert set(a) == set(SETTINGS) and all(len(w) == 1 for w in a.values())
    assert a[0, 1, 0] == [(1, 1, 0)] and a[0, 0, 1] == [(0, 1, 1)]
    half = Fraction(1, 2)
    assert tuple(half * (x - y + z) for x, y, z in zip(*OLIVER, strict=True)) == (1, 0, 0)
    ps = planes()
    assert len(ps) == 7 == 7 * 6 // 6 and tuple(sorted(OLIVER)) in ps and len(DOTS) == 7
    good = [t for t in combinations(DOTS, 3) if len(pulls(t)) == 8]
    assert len(good) == 28 == 35 - 7 == 7 * 6 * 4 // 6 and len(list(combinations(DOTS, 3))) == 35
    assert not {tuple(sorted(t)) for t in good} & set(ps)
    assert sum(len(pulls(t)) == 8 for t in permutations(DOTS, 3)) == 168
    assert all(len(set(x) & set(y)) == 1 for x, y in combinations(ps, 2))
    # the game with 57 signs: a card is a plane ax + by + cz = 0 on the clock with seven hours
    signs = points(7, 3)
    cards = [{p for p in signs if sum(x * y for x, y in zip(p, c, strict=True)) % 7 == 0} for c in signs]
    assert len(signs) == len(cards) == 57 == (7 ** 3 - 1) // 6 and {len(c) for c in cards} == {8}
    assert all(len(x & y) == 1 for x, y in combinations(cards, 2))
    # the questions
    ring = pulls([(1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 1)])
    assert len(ring) == 8 and all(sum(v) % 2 == 0 for v in ring)
    assert len(planes(4)) == 35 == 15 * 14 // 6 and len(points(2, 4)) == 15
    plane = [v for v in product(range(5), repeat=3) if v[2] == 0]
    assert len(plane) == 25 and len([p for p in points(5, 3) if p in plane]) == 6
    days = spread()
    assert len(days) == 7 and sorted(r for d in days for r in d) == planes(4)
    assert all(len({p for r in d for p in r}) == 15 for d in days)
    print('ok')
