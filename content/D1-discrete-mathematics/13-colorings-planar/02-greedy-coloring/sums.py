"""The numbers of D1 13.2: eight islands in two rows, painted with the first free bucket."""
import runpy
from itertools import combinations, permutations
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-vertex-colorings') / 'sums.py'))
bucket, chart, spot, painter = (ONE[k] for k in ('bucket', 'chart', 'spot', 'painter'))
least, greedy, degrees, good, ring = (ONE[k] for k in ('least', 'greedy', 'degrees', 'good', 'ring'))

ISLANDS = list(range(1, 9))
NORTH, SOUTH = [1, 3, 5, 7], [2, 4, 6, 8]
BRIDGES = [(a, b) for a in NORTH for b in SOUTH if b != a + 1]  # between 1 and 2, 3 and 4 and so on there is a ferry
OLIVER = greedy(ISLANDS, BRIDGES)
ALICE = greedy(NORTH + SOUTH, BRIDGES)
STAR = [(0, k) for k in range(1, 8)]
LARGE = [('A', k) for k in range(1, 7)] + [('B', k) for k in range(1, 7)]


def limit(order, lines):
    """The limit of Welsh and Powell for an order of the dots."""
    deg = degrees(order, lines)
    return max(min(deg[d] + 1, i) for i, d in enumerate(order, 1))


if __name__ == '__main__':
    assert len(BRIDGES) == 12 and set(degrees(ISLANDS, BRIDGES).values()) == {3}
    assert OLIVER == {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4}
    assert set(ALICE.values()) == {1, 2} and all(ALICE[k] == 1 for k in NORTH) and good(BRIDGES, OLIVER) and good(BRIDGES, ALICE)
    assert least(ISLANDS, BRIDGES) == 2
    used = {max(greedy(o, BRIDGES).values()) for o in permutations(ISLANDS)}
    assert used == {2, 3, 4}  # never more than four, in all 40 320 orders
    # the table of limits
    four = list(combinations(range(4), 2))
    assert max(degrees(range(8), STAR).values()) == 7 and least(range(8), STAR) == 2
    assert max(degrees(range(4), four).values()) == 3 and least(range(4), four) == 4
    assert max(degrees(ONE['EXAMS'], ONE['SHARED']).values()) == 5 and least(ONE['EXAMS'], ONE['SHARED']) == 4
    # two large islands
    order = ['A', 'B', 1, 2, 3, 4, 5, 6]
    deg = degrees(order, LARGE)
    assert [deg[d] for d in order] == [6, 6, 2, 2, 2, 2, 2, 2]
    assert [min(deg[d] + 1, i) for i, d in enumerate(order, 1)] == [1, 2, 3, 3, 3, 3, 3, 3]
    assert limit(order, LARGE) == 3 and max(greedy(order, LARGE).values()) == 2
    # some order reaches the least number
    for lines, dots in ((BRIDGES, ISLANDS), (ONE['SHARED'], ONE['EXAMS']), (ring('abcde'), list('abcde'))):
        assert min(max(greedy(o, lines).values()) for o in permutations(dots)) == least(dots, lines)
    # the questions
    row = [(1, 2), (2, 3), (3, 4)]
    assert greedy([1, 4, 2, 3], row) == {1: 1, 4: 1, 2: 2, 3: 3} and max(max(greedy(o, row).values()) for o in permutations([1, 2, 3, 4])) == 3
    pairs = {frozenset(b) for b in BRIDGES}
    assert not any(all(frozenset(p) in pairs for p in combinations(t, 2)) for t in combinations(ISLANDS, 3))
    nine = BRIDGES + [(9, k) for k in ISLANDS]
    assert max(degrees([*ISLANDS, 9], nine).values()) == 8 and least([*ISLANDS, 9], nine) == 3
    print('ok')
