"""The exhibition of G1 6.5: the rows of the table against the theorems of the chapter, the claims, the letters and the three circles."""
from itertools import product

STEPS = ('ground', 'T0', 'T1', 'Hausdorff', 'regular', 'normal')
TESTS = ('first', 'second', 'separable', 'lindelof', 'compact')

# number, name, highest step, and the five tests in the order of TESTS. The rows are those of the handbook, fig:sax-table.
# Row 3 is the cofinite topology on 1, 2, 3, ... (not on the real numbers), and row 5 is the answer of exr:sax-k-line-row.
ROOM = {
    1: ('Fog Street', 'ground', 'yyyyy'),
    2: ('Fog Street with one plate', 'T0', 'yyyyy'),
    3: ('The suburb', 'T1', 'yyyyy'),
    4: ('Upper Topolia', 'T1', 'nnnyn'),
    5: ('The street of the trombone', 'Hausdorff', 'yyyyn'),
    6: ('The two clocks', 'regular', 'ynynn'),
    7: ('The slots', 'normal', 'ynyyn'),
    8: ('Long Street', 'normal', 'yyyyn'),
    9: ('A street with two ends', 'normal', 'yyyyy'),
    10: ('The Hermits', 'normal', 'ynnnn'),
    11: ('The endless queue', 'normal', 'ynnnn'),
    12: ('The queue with a last man', 'normal', 'nnnyy'),
}
DICTIONARY = ('The dictionary town', 'normal', 'ynnyy')          # the ordered square
SUBURB_OF_REALS = ('The large suburb', 'T1', 'nnyyy')            # cofinite topology on the real numbers


def row(number):
    _, step, marks = ROOM[number] if number in ROOM else DICTIONARY
    return STEPS.index(step), dict(zip(TESTS, (m == 'y' for m in marks), strict=True))


def allowed(step, has):
    """The four theorems of the chapter that forbid rows."""
    if has['second'] and not (has['first'] and has['separable'] and has['lindelof']):
        return False
    if has['compact'] and not has['lindelof']:
        return False
    if has['compact'] and step in (3, 4):                        # compact Hausdorff gives normal
        return False
    return not (has['lindelof'] and step == 4)                   # regular Lindelof gives normal


def killers(yes, no):
    """The exhibits with all of `yes` and without `no`. A name of a step means this step or a higher one."""
    def holds(number, name):
        step, has = row(number)
        return has[name] if name in has else step >= STEPS.index(name)
    return [k for k in ROOM if all(holds(k, y) for y in yes) and not holds(k, no)]


ROWS = [(s, dict(zip(TESTS, marks, strict=True))) for s, marks in product(range(6), product((True, False), repeat=5))]
POSSIBLE = [r for r in ROWS if allowed(*r)]
CIRCLES = {}                                                     # exhibits by (first, separable, lindelof), without the second countable ones
BOOK = [k for k in ROOM if row(k)[1]['second']]
for _k in (*ROOM, 13):
    if _k not in BOOK:
        CIRCLES.setdefault(tuple(row(_k)[1][n] for n in ('first', 'separable', 'lindelof')), []).append(_k)

# The letters: each answer leaves some exhibits.
LETTERS = [
    [('compact', True), ('first', False)],
    [('Hausdorff', True), ('regular', False)],
    [('first', True), ('separable', False)],
]


def left(letter):
    """The exhibits that are left after each answer of a letter."""
    rest, out = list(ROOM), []
    for name, answer in letter:
        rest = [k for k in rest if (row(k)[1][name] if name in TESTS else row(k)[0] >= STEPS.index(name)) == answer]
        out.append(rest)
    return out


if __name__ == '__main__':
    assert all(allowed(*row(k)) for k in (*ROOM, 13))
    assert allowed(2, dict(zip(TESTS, (m == 'y' for m in SUBURB_OF_REALS[2]), strict=True)))
    assert (len(ROWS), len(POSSIBLE), len(ROWS) - len(POSSIBLE)) == (192, 69, 123)
    assert len({(step, marks) for _, step, marks in ROOM.values()}) == 11 and ROOM[10][1:] == ROOM[11][1:]
    assert BOOK == [1, 2, 3, 5, 8, 9]
    assert CIRCLES == {(False, False, True): [4, 12], (True, True, False): [6], (True, True, True): [7],
                       (True, False, False): [10, 11], (True, False, True): [13]}
    # The three letters.
    assert [left(letter) for letter in LETTERS] == [[[1, 2, 3, 9, 12], [12]], [[5, 6, 7, 8, 9, 10, 11, 12], [5]], [[1, 2, 3, 5, 6, 7, 8, 9, 10, 11], [10, 11]]]
    # The claims and the towns that refute them.
    assert killers(['separable'], 'lindelof') == [6]
    assert killers(['lindelof'], 'separable') == [4, 12]
    assert killers(['first', 'separable', 'lindelof'], 'second') == [7]
    assert killers(['compact'], 'Hausdorff') == [1, 2, 3]
    assert killers(['compact', 'Hausdorff'], 'normal') == []
    assert killers(['compact', 'first'], 'second') == []         # the claim of Oliver, which only the dictionary town refutes
    assert [k for k in ROOM if row(k)[1]['compact'] and row(k)[1]['first']] == [1, 2, 3, 9]
    assert row(13)[1] == {'first': True, 'second': False, 'separable': False, 'lindelof': True, 'compact': True}
    # First countable without a book, and the converses of the four theorems.
    assert killers(['first'], 'second') == [6, 7, 10, 11]
    assert killers(['lindelof'], 'compact') == [4, 5, 7, 8]
    assert 10 in killers(['normal'], 'lindelof') and 8 in killers(['normal'], 'compact')
    print('ok')
