"""The numbers of D1 12.3: seven people for the washing-up, two paper jobs, five guards, five rulers and three aunts."""
from itertools import combinations, product

KNOWS = {
    'postman': ['plates'], 'barber': ['plates', 'spoons'], 'teacher': ['spoons'], 'innkeeper': ['plates', 'spoons'],
    'tailor': ['glasses', 'pots'], 'weaver': ['plates', 'glasses', 'bowls'], 'baker': ['spoons', 'pots', 'trays', 'floor'],
}
PEOPLE, JOBS = list(KNOWS), ['plates', 'spoons', 'glasses', 'pots', 'bowls', 'trays', 'floor']
LINES = [(p, j) for p in PEOPLE for j in KNOWS[p]]
BENCH, PAPER = PEOPLE[:4], ['praise', 'pudding']
PLAN = [('postman', 'plates'), ('barber', 'praise'), ('teacher', 'spoons'), ('innkeeper', 'pudding'),
        ('tailor', 'glasses'), ('weaver', 'bowls'), ('baker', 'pots')]
REAL = [(p, j) for p, j in PLAN if j in JOBS]
GUARDS = [*PEOPLE[4:], 'plates', 'spoons']


def missing(knows, group):
    return len(group) - len(set().union(*(knows[p] for p in group)))


def worst(knows):
    """The largest shortage, and all groups that have it. The empty group has the shortage 0."""
    every = [g for k in range(len(knows) + 1) for g in combinations(knows, k)]
    d = max(missing(knows, g) for g in every)
    return d, [g for g in every if missing(knows, g) == d]


def pairs(lines):
    """The size of a largest matching, by trying each line in and out."""
    if not lines:
        return 0
    (a, b), rest = lines[0], lines[1:]
    return max(pairs(rest), 1 + pairs([x for x in rest if not {a, b} & set(x)]))


def guards(lines):
    dots = sorted({e for line in lines for e in line}, key=str)
    return next(k for k in range(len(dots) + 1) if any(all(set(c) & set(line) for line in lines) for c in combinations(dots, k)))


if __name__ == '__main__':
    assert len(LINES) == 15 and {j for _, j in LINES} == set(JOBS)
    assert worst(KNOWS) == (2, [tuple(BENCH)])
    assert [missing(KNOWS, g) for g in (PEOPLE[:1], PEOPLE[:3], PEOPLE[:4], PEOPLE[:5], PEOPLE)] == [0, 1, 2, 1, 0]
    assert missing(KNOWS, ['baker']) == 1 - 4 == -3 and missing(KNOWS, ()) == 0 and 7 - 4 + 2 == 5
    more = {p: KNOWS[p] + PAPER for p in PEOPLE}
    assert worst(more)[0] == 0 and worst({p: KNOWS[p] + PAPER[:1] for p in PEOPLE})[0] == 1
    assert all(j in more[p] for p, j in PLAN) and len({j for _, j in PLAN}) == 7 and len(REAL) == 5
    assert pairs(LINES) == guards(LINES) == len(GUARDS) == 5 == 7 - 2
    assert all(set(GUARDS) & set(line) for line in LINES) and all(len(set(GUARDS) & set(line)) == 1 for line in REAL)
    # the theorem for all tables with three rows and three columns, and with two rows and four columns
    for rows, columns in ((3, 3), (2, 4)):
        for marks in product((0, 1), repeat=rows * columns):
            lines = [(f'r{i}', f'c{k}') for i in range(rows) for k in range(columns) if marks[i * columns + k]]
            knows = {f'r{i}': [c for r, c in lines if r == f'r{i}'] for i in range(rows)}
            assert pairs(lines) == guards(lines) == rows - worst(knows)[0]
    aunts = [(0, 1), (1, 2), (0, 2)]
    assert (pairs(aunts), guards(aunts)) == (1, 2)
    # the questions: a path with six dots and one with seven, and a table of three rows and five columns full of ones
    assert [(pairs(p), guards(p)) for p in ([(i, i + 1) for i in range(n - 1)] for n in (6, 7))] == [(3, 3), (3, 3)]
    full = [(f'r{i}', f'c{k}') for i in range(3) for k in range(5)]
    assert pairs(full) == guards(full) == 3
    print('ok')
