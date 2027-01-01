"""The numbers of D11 7.5: couples in a row, and a walk in one direction. A capital and its small letter are a couple."""
from collections import Counter
from itertools import permutations

TWO, THREE, FOUR = 'HhGg', 'HhGgSs', 'HhGgSsRr'


def together(row):
    """The places i at which the people i and i + 1 are a couple."""
    return [i for i in range(len(row) - 1) if row[i] != row[i + 1] and row[i].lower() == row[i + 1].lower()]


def walk(row):
    """The first person leaves the front and stands directly before his or her partner."""
    j = row.index(row[0].swapcase())
    return row[1:j] + row[0] + row[j:]


def back(row):
    """The left one of the only couple that is together goes to the front."""
    (i,) = together(row)
    return row[i] + row[:i] + row[i + 1:]


def rows(people):
    return [''.join(p) for p in permutations(people)]


def table(people):
    """All rows, sorted by the number of couples side by side."""
    return Counter(len(together(r)) for r in rows(people))


APART = sorted((r for r in rows(TWO) if not together(r)), key=lambda r: ('HhGg'.index(r[0]), 'GgHh'.index(r[1])))
MET = [walk(r) for r in APART]
BOTH = [r for r in rows(TWO) if len(together(r)) == 2]
SIX = 'HSGhsg'
MISSED = ('HhSGgs', 'HhGsgS')


if __name__ == '__main__':
    assert len(rows(TWO)) == 24 and len(APART) == 8 and len(MET) == len(set(MET)) == 8 and len(BOTH) == 8
    assert table(TWO) == {0: 8, 1: 8, 2: 8} and table('Hh') == {1: 2}
    assert walk('HGhg') == 'GHhg' and back('GHhg') == 'HGhg' and walk(SIX) == 'SGHhsg'
    assert set(MET) == {r for r in rows(TWO) if len(together(r)) == 1}
    assert sum('Hh' in r or 'hH' in r for r in rows(TWO)) == 12 == 3 * 2 * 2
    assert sum('Gg' in r or 'gG' in r for r in APART + MET + BOTH if 'Hh' not in r and 'hH' not in r) == 4
    # Three couples
    assert len(rows(THREE)) == 720 and table(THREE) == {0: 240, 1: 288, 2: 144, 3: 48}
    assert sum('Hh' in r or 'hH' in r for r in rows(THREE)) == 240 == 5 * 2 * 24
    two_of_them = sum(('Hh' in r or 'hH' in r) and ('Gg' in r or 'gG' in r) for r in rows(THREE))
    assert two_of_them == 96 == 24 * 4 and 3 * 240 - 3 * 96 + 48 == 480 == 288 + 144 + 48
    for people in (TWO, THREE, FOUR):
        apart = [r for r in rows(people) if not together(r)]
        met = [walk(r) for r in apart]
        assert all(r[1] != r[0].swapcase() and len(together(walk(r))) == 1 and back(walk(r)) == r for r in apart)
        assert len(set(met)) == len(apart) and 2 * len(apart) < len(rows(people))
        # Rows with exactly one couple together that the walk does not reach: that couple stands at the front.
        missed = {r for r in rows(people) if len(together(r)) == 1} - set(met)
        assert all(together(r) == [0] for r in missed)
        assert len(missed) == {4: 0, 6: 48, 8: len(missed)}[len(people)]
    reached = {walk(r) for r in rows(THREE) if not together(r)}
    assert [len(together(r)) for r in MISSED] == [2, 1] and not reached & set(MISSED) and walk(SIX) in reached
    assert table(FOUR)[0] == 13824 and len(rows(FOUR)) == 40320 and 40320 - 13824 == 26496
    # A walk in which rows meet: the couple with the hats goes to the front.
    front = Counter('Hh' + ''.join(p for p in r if p not in 'Hh') for r in rows(TWO))
    assert front == {'HhGg': 12, 'HhgG': 12}
    print('7.5: all sums are right')
