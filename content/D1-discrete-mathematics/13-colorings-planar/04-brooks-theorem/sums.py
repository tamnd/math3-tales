"""The numbers of D1 13.4: eight islands painted from far to near, and ten islands with three bridges each."""
import runpy
from itertools import combinations, product
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-vertex-colorings') / 'sums.py'))
bucket, chart, spot, painter, least, good, ring, greedy, degrees = (
    ONE[k] for k in ('bucket', 'chart', 'spot', 'painter', 'least', 'good', 'ring', 'greedy', 'degrees'))
distances = runpy.run_path(str(Path(__file__).parent.with_name('03-two-colorings') / 'sums.py'))['distances']

ISLANDS = 'ACEFGKLM'
BRIDGES = [tuple(p) for p in 'AC AE CE CM EL ML MK LG KG KF GF'.split()]
FAR = distances('A', BRIDGES)
HABIT = greedy(ISLANDS, BRIDGES)  # by the alphabet
ORDER = sorted(ISLANDS, key=lambda d: (-FAR[d], d))  # from far to near
SAVED = greedy(ORDER, BRIDGES)

# ten islands with three bridges each: a ring of five, a star of five, five spokes
TEN = list(range(1, 11))
LINES = [(i, i % 5 + 1) for i in range(1, 6)] + [(i, i + 5) for i in range(1, 6)] + [(6, 8), (8, 10), (10, 7), (7, 9), (9, 6)]
TWINS = [2, 5]  # two neighbours of island 1 that are not joined
REST = [d for d in TEN if d not in TWINS]
NEAR = distances(1, [e for e in LINES if not set(TWINS) & set(e)])
TURN = [*TWINS, *sorted(REST, key=lambda d: (-NEAR[d], d))]
PAINT = greedy(TURN, LINES)


def bare(order, lines):
    """For each island the neighbours that are still bare when its turn comes."""
    return {d: [b for b in order[i + 1:] if (d, b) in lines or (b, d) in lines] for i, d in enumerate(order)}


if __name__ == '__main__':
    assert len(BRIDGES) == 11 and degrees(ISLANDS, BRIDGES) == dict(A=2, C=3, E=3, F=2, G=3, K=3, L=3, M=3)
    assert FAR == dict(A=0, C=1, E=1, L=2, M=2, G=3, K=3, F=4)
    assert good(BRIDGES, HABIT) and HABIT == dict(A=1, C=2, E=3, F=1, G=2, K=3, L=1, M=4)
    assert ORDER == list('FGKLMCEA') and good(BRIDGES, SAVED)
    assert SAVED == dict(F=1, G=2, K=3, L=1, M=2, C=1, E=2, A=3) and least(ISLANDS, BRIDGES) == 3
    left = bare(ORDER, BRIDGES)
    assert all(left[d] for d in ORDER[:-1]) and left['A'] == []
    print(left)
    # the exceptions, and maps that only look like them
    assert least(range(5), ring(range(5))) == 3 and least(range(6), ring(range(6))) == 2 and least('abcd', list(combinations('abcd', 2))) == 4
    tail = [*ring('abc'), ('c', 'd')]
    assert max(degrees('abcd', tail).values()) == 3 and least('abcd', tail) == 3
    row = [*ring('abc'), ('p', 'q'), ('q', 'r'), ('r', 's')]
    assert max(degrees('abcpqrs', row).values()) == 2 and least('abcpqrs', row) == 3
    # the ten islands
    assert len(LINES) == 15 and set(degrees(TEN, LINES).values()) == {3}
    assert set(NEAR) == set(REST) and tuple(TWINS) not in LINES and TURN == [2, 5, 3, 4, 7, 10, 8, 9, 6, 1]
    assert good(LINES, PAINT) and max(PAINT.values()) == 3 and least(TEN, LINES) == 3
    assert PAINT == {2: 1, 5: 1, 3: 2, 4: 3, 7: 2, 10: 3, 8: 1, 9: 1, 6: 2, 1: 3}
    assert all(bare(TURN, LINES)[d] for d in TURN[:-1])
    # the cube has three edges at each corner and needs two
    corners = [''.join(c) for c in product('01', repeat=3)]
    edges = [(a, b) for a, b in combinations(corners, 2) if sum(x != y for x, y in zip(a, b, strict=True)) == 1]
    assert least(corners, edges) == 2
    print('ok')
