"""The five by five table, the jars, the fingers and the puzzles of the workshop of F1 Chapter 2."""
from itertools import product

DOORS, KEYS = [8, 9, 10, 11, 12], 'ABCDE'
THURSDAY = {'A': [8, 9], 'B': [9, 10, 11, 12], 'C': [8, 10], 'D': [11], 'E': [8, 9, 10, 12]}
JARS = LIDS = (5, 7, 9)                                                  # width in centimetres
HAND = range(6)
RULES = {'five': lambda a, b: a + b == 5, 'even': lambda a, b: (a + b) % 2 == 0, 'zero': lambda a, b: a * b == 0, 'odd': lambda a, b: a * b % 2 == 1}
PAIRS = [(1, 1), (3, 5), (7, 9), (11, 25)]


def each_has(p, xs, ys):
    """For each x there is a y."""
    return all(any(p(x, y) for y in ys) for x in xs)


def one_for_all(p, xs, ys):
    """There is a y for all x."""
    return any(all(p(x, y) for x in xs) for y in ys)


def papers(rows):
    """Paper A and paper B for a table that is given by the set of columns with a dot, for each row."""
    n = range(5)
    return each_has(lambda c, r: c in rows[r], n, n), one_for_all(lambda c, r: c in rows[r], n, n)


if __name__ == '__main__':
    everything = set(range(5))
    # all tables, sorted by the set of columns that each row covers: with one gap in each row at least, and no empty column
    subsets = [{c for c in range(5) if m >> c & 1} for m in range(32)]
    best = {}
    for rows in product([s for s in subsets if len(s) in (1, 4, 5)], repeat=5):
        k = sum(map(len, rows))
        best.setdefault(papers(rows), set()).add(k)
    assert max(best[True, False]) == 20 and min(best[True, True]) >= 5 and (False, True) not in best
    # more than 20 dots leave fewer than 5 gaps, so one of the five rows is full
    assert all(papers([everything - {g} for g in gaps]) == (len(set(gaps)) > 1, False) for gaps in product(range(5), repeat=5))
    assert papers([{i} for i in range(5)]) == (True, False)          # the diagonal, five dots
    assert papers([everything] + [set()] * 4) == (True, True)
    assert papers([everything - {0}] * 5) == (False, False) and papers([everything - {0}] + [everything] * 4) == (True, True)
    assert papers([{DOORS.index(d) for d in THURSDAY[k]} for k in KEYS]) == (True, False) and sum(map(len, THURSDAY.values())) == 13
    # jars
    fits, covers = (lambda j, d: d == j), (lambda j, d: d >= j)
    assert each_has(fits, JARS, LIDS) and not one_for_all(fits, JARS, LIDS) and each_has(covers, JARS, LIDS) and one_for_all(covers, JARS, LIDS)
    # fingers: Oliver second, Oliver first
    assert {k: (each_has(p, HAND, HAND), one_for_all(p, HAND, HAND)) for k, p in RULES.items()} == {
        'five': (True, False), 'even': (True, False), 'zero': (True, True), 'odd': (False, False)}
    # puzzles
    die = range(1, 7)
    assert [x for x in die if x % 2 == 0 and x > 3] == [4, 6] and [x for x in die if x % 2 == 0 or x > 3] == [2, 4, 5, 6]
    assert all(x * x < 40 for x in die) and [x for x in die if x * x == 2 * x + 3] == [3]
    whole = range(-20, 21)
    assert each_has(lambda x, y: (x + y) % 2 == 0, whole, whole) and not one_for_all(lambda x, y: (x + y) % 2 == 0, whole, whole)
    assert not each_has(lambda x, y: x * y == 1, whole, whole) and one_for_all(lambda x, y: x * y == x, whole, whole)
    ones = [rows for rows in product(range(5), repeat=5)]                    # the row of the only dot in each column
    assert len(ones) == 3125 and sum(len(set(r)) == 1 for r in ones) == 5
    likes = {('Anna', 'Ben'), ('Ben', 'Cara'), ('Cara', 'Anna')}
    people = ('Anna', 'Ben', 'Cara')
    arrows = [(x, y) for x in people for y in people if x != y]
    drawings = [{a for i, a in enumerate(arrows) if m >> i & 1} for m in range(64)]
    loved = [w for w in drawings if any(all((x, y) in w for x in people if x != y) for y in people)]
    fine = [w for w in drawings if w not in loved and each_has(lambda x, y, w=w: (x, y) in w, people, people)]
    assert len(fine) == 2 and likes in fine and {(y, x) for x, y in likes} in fine
    assert all((a + b) % 2 == 0 for a in range(1, 200, 2) for b in range(1, 200, 2)) and [a + b for a, b in PAIRS] == [2, 8, 16, 36]
    print('ok')
