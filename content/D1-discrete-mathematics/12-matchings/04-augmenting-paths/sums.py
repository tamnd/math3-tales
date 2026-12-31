"""The numbers of D1 12.4: camp beds, a late guest, the search in rounds, a search that fails, and Berge's theorem on small graphs."""
from itertools import combinations

FITS = {'eldest': [1, 3], 'second': [2, 3], 'youngest': [3, 4], 'trombone': [4, 6], 'watch': [5, 6], 'miller': [1, 2]}
EVENING = {'eldest': 1, 'second': 2, 'youngest': 3, 'trombone': 4, 'watch': 5}
LATER = {'harp': [1, 2]}


def search(fits, plan, start):
    """Rounds from one guest without a bed: each round has the new beds and the guests in them. It stops at a free bed."""
    owner, came, rounds, now = {b: g for g, b in plan.items()}, {}, [], [start]
    while now:
        new = []
        for g in now:
            for b in fits[g]:
                if b not in came:
                    came[b] = g
                    new.append(b)
        if not new:
            break
        rounds.append([(b, owner.get(b)) for b in new])
        free = [b for b in new if b not in owner]
        if free:
            return rounds, chain(came, plan, free[0])
        now = [owner[b] for b in new]
    return rounds, None


def chain(came, plan, bed):
    way = [bed]
    while True:
        guest = came[bed]
        way.append(guest)
        if guest not in plan:
            return way[::-1]
        bed = plan[guest]
        way.append(bed)


def move(plan, way):
    return plan | dict(zip(way[::2], way[1::2], strict=True))


ROUNDS, WAY = search(FITS, EVENING, 'miller')
NIGHT = move(EVENING, WAY)


def is_matching(lines):
    ends = [e for line in lines for e in line]
    return len(ends) == len(set(ends))


def better(lines, m):
    """Is there an alternating path between two free dots? By trying all ways."""
    used, m = {e for x in m for e in x}, {frozenset(x) for x in m}
    near = {}
    for a, b in lines:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)

    def go(way, want_old):
        for b in near[way[-1]]:
            if b in way or (frozenset((way[-1], b)) in m) != want_old:
                continue
            if not want_old and b not in used or go([*way, b], not want_old):
                return True
        return False
    return any(go([a], False) for a in near if a not in used)


if __name__ == '__main__':
    assert all(b in FITS[g] for g, b in EVENING.items()) and 6 not in EVENING.values() and 6 not in FITS['miller']
    assert ROUNDS == [[(1, 'eldest'), (2, 'second')], [(3, 'youngest')], [(4, 'trombone')], [(6, None)]]
    assert WAY == ['miller', 1, 'eldest', 3, 'youngest', 4, 'trombone', 6]
    assert NIGHT == {'eldest': 3, 'second': 2, 'youngest': 4, 'trombone': 6, 'watch': 5, 'miller': 1}
    assert all(b in FITS[g] for g, b in NIGHT.items()) and len(set(NIGHT.values())) == 6
    # the harpist: the search fails and finds four guests for three beds
    rounds, way = search(FITS | LATER, NIGHT, 'harp')
    assert way is None and rounds == [[(1, 'miller'), (2, 'second')], [(3, 'eldest')]]
    group = ['harp', *(g for r in rounds for _, g in r)]
    assert len(group) == 4 and {b for g in group for b in (FITS | LATER)[g]} == {1, 2, 3}
    lines = [(g, b) for g, bs in (FITS | LATER).items() for b in bs]
    assert len(lines) == 14 and all(g not in group or b in (1, 2, 3) for g, b in lines)  # three guests outside and three beds are six guards
    assert 20 * (20 + 100) == 2400
    # Berge: a matching is a largest one exactly if there is no such path (all graphs on five dots)
    every = list(combinations(range(5), 2))
    for k in range(1, 9):
        for lines in combinations(every, k):
            all_m = [m for i in range(3) for m in combinations(lines, i) if is_matching(m)]
            top = max(map(len, all_m))
            assert all((len(m) < top) == better(lines, m) for m in all_m)
    # the odd ring R, A, B, C, D with F beside A: there is a chain, but the lanterns stop after R, A, D and the partners B, C
    ring, hands = ['RA', 'AB', 'BC', 'CD', 'DR', 'AF'], ['AB', 'CD']
    assert better([tuple(x) for x in ring], [tuple(x) for x in hands])
    way = 'RDCBAF'
    assert [any(set(way[i:i + 2]) == set(x) for x in ring) for i in range(5)] == [True] * 5
    assert [any(set(way[i:i + 2]) == set(x) for x in hands) for i in range(5)] == [False, True, False, True, False]
    lit, now = {'R'}, ['R']
    while now:
        new = sorted({c for a in now for x in ring if a in x and x not in hands for c in x} - lit)
        now = [c for a in new for x in hands if a in x for c in x if c != a and c not in lit]
        lit |= set(new) | set(now)
    assert lit == set('RABCD')
    print('ok')
