"""The numbers of D1 12.6: sixteen guests with three friends each, the groups that remain, small companies, and ten musicians who all find a boat."""
from functools import cache
from itertools import combinations, product

COACH = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
CLERK = 15
GUESTS = [(5 * c + a, 5 * c + b) for c in range(3) for a, b in COACH] + [(5 * c, CLERK) for c in range(3)]
SEVEN = [(0, CLERK), (1, 3), (2, 4), (5, 7), (8, 9), (10, 12), (13, 14)]
KNOWN = (6, 11)
RING3, RING5, RING6 = ([(i, (i + 1) % n) for i in range(n)] for n in (3, 5, 6))
STAR = [(0, 1), (0, 2), (0, 3)]
TEN = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
FIVE = [(i, i + 5) for i in range(5)]


def groups(n, lines, away=()):
    """The groups that remain when the people in away have gone."""
    left, out = set(range(n)) - set(away), []
    while left:
        group, new = set(), {min(left)}
        while new:
            group |= new
            new = {b for x, y in lines for a, b in ((x, y), (y, x)) if a in group and b in left} - group
        out.append(group)
        left -= group
    return out


def odd(n, lines, away=()):
    return sum(len(g) % 2 for g in groups(n, lines, away))


def boats(n, lines):
    """The greatest number of boats, by trying everything."""
    near = [[b for x, y in lines for a, b in ((x, y), (y, x)) if a == v] for v in range(n)]

    @cache
    def best(free):
        if not free:
            return 0
        v = min(free)
        rest = free - {v}
        return max([best(rest)] + [1 + best(rest - {w}) for w in near[v] if w in rest])
    return best(frozenset(range(n)))


def ashore(n, lines):
    """The greatest surplus of odd groups over people taken away."""
    return max(odd(n, lines, s) - k for k in range(n + 1) for s in combinations(range(n), k))


def cut(n, lines):
    """The lines whose removal makes more groups."""
    return [e for e in lines if len(groups(n, [f for f in lines if f != e])) > len(groups(n, lines))]


def degrees(n, lines):
    return [sum(v in e for e in lines) for v in range(n)]


if __name__ == '__main__':
    assert degrees(16, GUESTS) == [3] * 16 and degrees(10, TEN) == [3] * 10
    assert boats(16, GUESTS) == 7 == len(SEVEN) and set(SEVEN) <= set(GUESTS) and len({v for e in SEVEN for v in e}) == 14
    assert set(range(16)) - {v for e in SEVEN for v in e} == set(KNOWN)
    assert sorted(len(g) for g in groups(16, GUESTS, [CLERK])) == [5, 5, 5] and odd(16, GUESTS) == 0
    assert boats(16, [*GUESTS, KNOWN]) == 8 and 3 * 5 == 2 * len(COACH) + 1
    assert cut(16, GUESTS) == [(0, 15), (5, 15), (10, 15)] and cut(10, TEN) == []
    assert ashore(16, GUESTS) == 2
    for n, lines, away, want in ((3, RING3, (), 1), (5, RING5, (), 1), (4, STAR, (0,), 2), (6, RING6, (0, 2, 4), 0)):
        assert odd(n, lines, away) - len(away) == want == ashore(n, lines) == n - 2 * boats(n, lines)
    assert set(FIVE) <= set(TEN) and boats(10, TEN) == 5 and ashore(10, TEN) == 0
    # Tutte and Berge for every company of at most five people, and the odd number of lines that leave an odd group
    for n in range(1, 6):
        every = list(combinations(range(n), 2))
        for on in product((0, 1), repeat=len(every)):
            lines = [e for e, x in zip(every, on, strict=True) if x]
            assert n - 2 * boats(n, lines) == ashore(n, lines)
    for k in (3, 5, 7, 9):
        for m in range(3 * k + 1):
            assert (3 * k - m) % 2 or m % 2 == 1
    # nine guards for the sixteen, and no group with too few friends
    assert not any(all(set(e) & set(c) for e in GUESTS) for c in combinations(range(16), 8))
    assert any(all(set(e) & set(c) for e in GUESTS) for c in combinations(range(16), 9))
    near = [sum(1 << b for x, y in GUESTS for a, b in ((x, y), (y, x)) if a == v) for v in range(16)]
    for mask in range(1, 1 << 16):
        all_near = 0
        for v in range(16):
            if mask >> v & 1:
                all_near |= near[v]
        assert all_near.bit_count() >= mask.bit_count()
    # questions: the star with five, two triangles that share a person
    bow = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)]
    assert boats(5, bow) == 2 and ashore(5, bow) == 1
    assert boats(6, [(0, i) for i in range(1, 6)]) == 1 and ashore(6, [(0, i) for i in range(1, 6)]) == 4
    assert sorted(len(g) for g in groups(10, TEN, range(5))) == [5] and odd(10, TEN, range(5)) == 1
    # each of the fifteen lines of the ten musicians can be a boat
    assert all(boats(8, [(a - (a > e[0]) - (a > e[1]), b - (b > e[0]) - (b > e[1])) for a, b in TEN if not {a, b} & set(e)]) == 4 for e in TEN)
    print('ok')
    # each coach alone needs three guards
    inside = [e for e in GUESTS if max(e) < 5]
    assert len(inside) == 7 and min(n for n in range(6) for c in combinations(range(5), n) if all(set(e) & set(c) for e in inside)) == 3
