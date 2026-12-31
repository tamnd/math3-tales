"""The numbers of D1 13.6: three houses, three wells, eight paths with four patches of grass, and the limits for maps without crossings."""
import runpy
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-vertex-colorings') / 'sums.py'))
FIVE = runpy.run_path(str(HERE.with_name('05-plane-graphs') / 'sums.py'))
chart, spot, painter, ring, degrees = (ONE[k] for k in ('chart', 'spot', 'painter', 'ring', 'degrees'))
walks, count, crossing, pieces = (FIVE[k] for k in ('walks', 'count', 'crossing', 'pieces'))

HOUSES, WELLS = 'ACE', '123'
PATHS = [(h, w) for h in HOUSES for w in WELLS]
MISSING = ('E', '1')
EIGHT = [p for p in PATHS if p != MISSING]
MEADOW = {'C': (0, 0), '2': (300, 0), 'E': (300, 200), '3': (0, 200), 'A': (165, 125), '1': (75, 55)}

# five houses: nine lines drawn, and the tenth between d and e
NINE = dict(a=(0, 170), b=(200, 170), c=(100, 0), d=(100, 115), e=(100, 240))
LINES = [p for p in combinations('abcde', 2) if p != ('d', 'e')]


def pull(places, s, x, y):
    return {k: (x + s * a, y + s * b) for k, (a, b) in places.items()}


if __name__ == '__main__':
    assert len(PATHS) == 9 and len(EIGHT) == 8
    assert not crossing(MEADOW, EIGHT) and count(MEADOW, EIGHT) == (6, 8, 4)
    fields = walks(MEADOW, EIGHT)
    assert [len(w) for w in fields] == [4] * 4
    assert not any('E' in w and '1' in w for w in fields)  # E and well 1 never lie on the same patch
    print([''.join(w) for w in fields])
    # nine paths would need five patches with twenty sides
    f = 2 - 6 + 9
    assert f == 5 and 4 * f == 20 > 2 * 9 == 18
    # five houses
    five = list(combinations(range(5), 2))
    assert len(five) == 10 > 3 * 5 - 6 == 9
    f = 2 - 5 + 10
    assert f == 7 and 3 * f == 21 > 20
    # the drawing with nine lines: c to e runs around the outside, so only the eight others are straight
    rest = [p for p in LINES if p != ('c', 'e')]
    assert not crossing(NINE, rest) and len(LINES) == 9
    # the table: dots, lines, limit
    table = {'four': (4, 6), 'cube': (8, 12), 'five': (5, 10), 'wells': (6, 9)}
    print({k: (v, e, 3 * v - 6) for k, (v, e) in table.items()})
    # four houses and two wells: eight paths, exactly the limit 2v - 4
    places = {'x': (0, 100), 'y': (200, 100)} | {k: (100, 60 * i) for i, k in enumerate('pqrs')}
    lines = [(w, i) for w in 'xy' for i in 'pqrs']
    assert count(places, lines) == (6, 8, 4) and 2 * 6 - 4 == 8
    # the ten islands of 13.4 have no ring shorter than five
    ten = [(i, i % 5 + 1) for i in range(1, 6)] + [(i, i + 5) for i in range(1, 6)] + [(6, 8), (8, 10), (10, 7), (7, 9), (9, 6)]
    near = {d: {b for p in ten for b in p if d in p and b != d} for d in range(1, 11)}
    assert not any(near[a] & near[b] for a, b in ten) and all(len(near[a] & near[b]) <= 1 for a, b in combinations(range(1, 11), 2))
    f = 2 - 10 + 15
    assert f == 7 and 5 * f == 35 > 30 and 15 <= 3 * 10 - 6
    # the plan of 13.5 has only islands with three bridges
    assert set(degrees(range(1, 21), FIVE['THIRTY']).values()) == {3}
    print('ok')
