"""The numbers of D1 13.7: a wheel that is taken apart, ten islands with one in the pocket, two swaps, and six countries with enclaves."""
import runpy
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-vertex-colorings') / 'sums.py'))
FIVE = runpy.run_path(str(HERE.with_name('05-plane-graphs') / 'sums.py'))
WANTED = ('FILL', 'spot', 'chart', 'bucket', 'painter', 'good', 'least', 'greedy', 'ring')
FILL, spot, chart, bucket, painter, good, least, greedy, ring = (ONE[k] for k in WANTED)
crossing, count = (FIVE[k] for k in ('crossing', 'count'))

# a small town: K in the middle of a ring of five
WHEEL = [*ring('ACEFG'), *[(d, 'K') for d in 'ACEFG']]
OUT = 'ACEFGK'  # the order in which the islands go into the pocket

# ten islands, N in the pocket, five neighbours with five paints
TEN = dict(N=(0, 0), A=(-104, -28), C=(0, -78), E=(104, -28), F=(66, 80), G=(-66, 80), K=(-140, -200), L=(140, -200), M=(0, -128), S=(0, -174))
AROUND = 'ACEFG'
SHORT = [*ring(AROUND), ('A', 'K'), ('K', 'L'), ('C', 'M'), ('K', 'M'), ('L', 'M'), ('M', 'S'), ('K', 'S'), ('L', 'S')]
POCKET = [(d, 'N') for d in AROUND]
EXTRA = ('L', 'E')
LONG = [*SHORT, EXTRA]
PAINT = dict(A=1, C=2, E=3, F=4, G=5, K=3, L=1, M=4, S=2)


def neighbours(d, lines):
    return {b if a == d else a for a, b in lines if d in (a, b)}


def chain(start, pair, paint, lines):
    """All islands that one can reach from start on islands with the two paints of the pair."""
    found, todo = {start}, [start]
    while todo:
        for b in neighbours(todo.pop(), lines) - found:
            if paint.get(b) in pair:
                found.add(b)
                todo.append(b)
    return found


def swap(start, pair, paint, lines):
    part = chain(start, pair, paint, lines)
    return {d: sum(pair) - k if d in part else k for d, k in paint.items()}


back = greedy(OUT[::-1], WHEEL)
AFTER = swap('A', (1, 3), PAINT, SHORT) | {'N': 1}
FENCED = swap('C', (2, 4), PAINT, LONG) | {'N': 2}

if __name__ == '__main__':
    left, bridges = list(OUT), []
    for d in OUT:
        bridges.append(len(neighbours(d, [p for p in WHEEL if set(p) <= set(left)])))
        left.remove(d)
    assert bridges == [3, 2, 2, 2, 1, 0] and max(bridges) <= 5
    assert back == dict(K=1, G=2, F=3, E=2, C=3, A=4) and good(WHEEL, back) and least('ACEFGK', WHEEL) == 4
    for lines in (SHORT, LONG):
        everything = lines + POCKET
        assert not crossing(TEN, everything) and good(lines, PAINT)
        v, e, f = count(TEN, everything)
        assert v == 10 and v - e + f == 2 and e <= 3 * v - 6
    assert len(neighbours('N', LONG + POCKET)) == 5 and {PAINT[d] for d in AROUND} == {1, 2, 3, 4, 5}
    # without the bridge from L to E the chain of A stops
    assert chain('A', (1, 3), PAINT, SHORT) == set('AKL') and good(SHORT + POCKET, AFTER)
    assert [AFTER[d] for d in 'AKL'] == [3, 1, 3]
    # with this bridge it reaches E, and the chain of C cannot get out
    assert chain('A', (1, 3), PAINT, LONG) == set('AKLE') and chain('C', (2, 4), PAINT, LONG) == set('CMS')
    assert good(LONG + POCKET, FENCED) and [FENCED[d] for d in 'CMS'] == [4, 2, 4]
    # question 2: red and yellow from A
    assert chain('A', (1, 4), PAINT, LONG) == {'A'} and good(LONG + POCKET, swap('A', (1, 4), PAINT, LONG) | {'N': 1})
    # question 3: six countries, each with four of the others, three more borders through enclaves
    at = dict(a=(100, 190), b=(200, 190), c=(150, 100), x=(150, 270), y=(290, 80), z=(10, 80))
    eight = [*ring('abc'), *ring('xyz'), ('a', 'x'), ('b', 'x'), ('b', 'y'), ('c', 'y'), ('c', 'z'), ('a', 'z')]
    assert not crossing(at, eight) and len(eight) == 12 == 3 * 6 - 6 and 12 + 3 == 6 * 5 // 2
    # the same map as a cake: a, b, c in the middle, x, y, z in the ring
    assert all(len(neighbours(d, eight)) == 4 for d in at) and not {('a', 'y'), ('b', 'z'), ('c', 'x')} & set(eight)
    print('ok')
