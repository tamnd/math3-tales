"""The five lists in the folder of F1 4.7: who names whom, the diagonal, and what no list can do."""
from itertools import product

LISTS = ('kitchen', 'hats', 'stain', 'all', 'paper')
NAMES = {'kitchen': {'kettle', 'spoon', 'string', 'duck', 'candle'}, 'hats': {'top', 'straw', 'night'}, 'stain': {'kitchen', 'all'},
         'all': set(LISTS), 'paper': {*LISTS, 'wrapping paper', 'contract'}}
TABLE = [[b in NAMES[a] for b in LISTS] for a in LISTS]
NEW = {a for a in LISTS if a not in NAMES[a]}

if __name__ == '__main__':
    assert NEW == {'kitchen', 'hats', 'stain'} and [TABLE[i][i] for i in range(5)] == [False, False, False, True, True]
    row = [not TABLE[i][i] for i in range(5)]
    assert {a for a, yes in zip(LISTS, row, strict=True) if yes} == NEW and all(row[i] != TABLE[i][i] for i in range(5))
    # in each table with 3 rows the turned diagonal is not one of the rows
    for cells in product((False, True), repeat=9):
        table = [cells[3 * i:3 * i + 3] for i in range(3)]
        assert tuple(not table[i][i] for i in range(3)) not in table
    # "P exactly when not P" is false in both cases, and so is the sign of the barber
    assert not any(p == (not p) for p in (True, False))
    assert not any(shaves_himself == (not shaves_himself) for shaves_himself in (True, False))
    # small sets as frozensets: the things of A that are not in themselves are not a thing of A
    e = frozenset()
    one, both = frozenset({e}), frozenset({e, frozenset({e})})
    for a in (e, one, both, frozenset({both, e})):
        r = frozenset(x for x in a if x not in x)
        assert r not in a and r == a
    assert 7 in {1, 7, 9}
    # question 1: a folder with three lists
    t = {'a': {'a', 'b'}, 'b': {'a'}, 'c': {'c'}}
    assert {k for k in t if k not in t[k]} == {'b'} and {'b'} not in t.values()
