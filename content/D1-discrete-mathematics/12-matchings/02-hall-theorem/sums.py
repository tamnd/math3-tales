"""The numbers of D1 12.2: short groups, groups that are exactly full, Hall's theorem on small lists, and the rota."""
from itertools import combinations, permutations, product

JOBS = ['lamps', 'soup', 'flags', 'chairs', 'gate']
MONDAY = {'baker': {'lamps', 'soup'}, 'smith': {'lamps', 'flags'}, 'fiddler': {'soup', 'chairs', 'gate'}, 'gardener': {'lamps'}, 'sailor': {'lamps', 'flags'}}
TUESDAY = MONDAY | {'sailor': {'lamps', 'flags', 'chairs'}}
SHORT = ('smith', 'gardener', 'sailor')
STAIRS = ['gardener', 'smith', 'sailor', 'baker', 'fiddler']
STEPS = ['lamps', 'flags', 'chairs', 'soup', 'gate']
ROTA = ['12345', '31452', '23514']


def known(knows, group):
    return set().union(*(knows[p] for p in group))


def groups(knows):
    return [g for k in range(1, len(knows) + 1) for g in combinations(knows, k)]


def short(knows):
    return [g for g in groups(knows) if len(known(knows, g)) < len(g)]


def full(knows):
    return [g for g in groups(knows) if len(known(knows, g)) == len(g)]


def plans(knows):
    """All ways to give each person a job, one person for each job."""
    jobs = sorted(set().union(*knows.values()), key=str)
    return [dict(zip(knows, c, strict=True)) for c in permutations(jobs, len(knows)) if all(j in knows[p] for p, j in zip(knows, c, strict=True))]


def next_rows(rows):
    return [r for r in map(''.join, permutations('12345')) if all(a != b for old in rows for a, b in zip(old, r, strict=True))]


if __name__ == '__main__':
    assert short(MONDAY) == [SHORT, ('baker', *SHORT)] and known(MONDAY, SHORT) == {'lamps', 'flags'}
    assert all(MONDAY.values()) and len(known(MONDAY, MONDAY)) == 5 and not plans(MONDAY)
    assert len(groups(TUESDAY)) == 31 == 2**5 - 1 and 2**10 - 1 == 1023 and 2**20 - 1 == 1048575
    assert short(TUESDAY) == []
    assert all(set(STAIRS[:k]) in map(set, full(TUESDAY)) for k in range(1, 6))
    assert all(known(TUESDAY, STAIRS[:k]) == set(STEPS[:k]) for k in range(1, 6))
    assert plans(TUESDAY) == [{'baker': 'soup', 'smith': 'flags', 'fiddler': 'gate', 'gardener': 'lamps', 'sailor': 'chairs'}]
    assert (3 + 5, 2 + 5) == (8, 7) and (4 + 5, 3 + 5) == (9, 8)  # the others together with the full group
    # Hall's theorem for all lists of up to three people and four jobs
    some = [set(c) for k in range(5) for c in combinations('abcd', k)]
    for n in (1, 2, 3):
        for choice in product(some, repeat=n):
            knows = dict(enumerate(choice))
            assert bool(plans(knows)) == (not short(knows))
    # each person knows three jobs, and each job is known by three people
    ring = {i: {i, (i + 1) % 5, (i + 3) % 5} for i in range(5)}
    assert all(sum(j in ring[i] for i in ring) == 3 for j in range(5)) and not short(ring) and plans(ring)
    # the rota: the third row fits, and from each start of a rota one can go on
    assert ROTA[2] in next_rows(ROTA[:2]) and '45123' in next_rows(ROTA) and next_rows([*ROTA, '45123']) == ['54231']
    for a in next_rows(['12345']):
        assert next_rows(['12345', a])
        for b in next_rows(['12345', a]):
            assert next_rows(['12345', a, b])
    # question 1 and question 2
    assert len(short({'a': {1, 2}, 'b': {2, 3}, 'c': {1, 3}, 'd': {1, 2, 3}, 'e': {3, 4, 5}})) == 1
    print('ok')
