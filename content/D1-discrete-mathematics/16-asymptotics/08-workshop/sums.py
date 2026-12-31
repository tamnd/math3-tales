"""The numbers of the workshop of D1 Chapter 16: two charts to play with, a net of strings and nine puzzles."""
import sys
from itertools import combinations
from math import ceil, log2
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def other(folder):
    """The names of the sums.py of another tale."""
    sys.path.insert(0, str(HERE / folder))
    space = {'__name__': folder}
    exec(compile((HERE / folder / 'sums.py').read_text(), folder, 'exec'), space)
    sys.path.pop(0)
    return space


SOUP = other('06-shortest-paths')
CHART = {'HA': 12, 'HC': 2, 'HE': 9, 'AC': 6, 'CE': 2, 'AD': 5, 'BC': 7, 'BD': 3, 'DF': 2, 'BF': 8}

# Two charts of eleven islands. The second one has the way 6-7 instead of the way 1-5.
ONE = [(1, 2), (1, 4), (1, 5), (2, 3), (2, 6), (2, 7), (3, 4), (3, 8), (4, 9), (4, 10), (5, 6), (5, 10), (6, 11), (7, 8), (7, 11), (8, 9), (9, 11), (10, 11)]
TWO = [w for w in ONE if w != (1, 5)] + [(6, 7)]


def trips(ways):
    """All round trips from island 1, each in one direction."""
    on = {v: [a + b - v for a, b in ways if v in (a, b)] for v in range(1, 12)}
    found = []

    def go(walk):
        if len(walk) == 11:
            if 1 in on[walk[-1]] and walk[1] < walk[-1]:
                found.append(walk)
            return
        for v in on[walk[-1]]:
            if v not in walk:
                go([*walk, v])
    go([1])
    return found


def two_kinds(ways):
    """The islands in two kinds, so that each way joins one kind to the other, or None."""
    kind, todo = {1: 0}, [1]
    while todo:
        v = todo.pop()
        for a, b in ways:
            if v in (a, b):
                w = a + b - v
                if w not in kind:
                    kind[w] = 1 - kind[v]
                    todo.append(w)
                elif kind[w] == kind[v]:
                    return None
    return [sorted(v for v in kind if kind[v] == k) for k in (0, 1)]


def widest(ways, start, end):
    """The largest depth d such that one gets from start to end by ways with at least d."""
    for d in sorted(set(ways.values()), reverse=True):
        reach = {start}
        while more := {v for e in ways if ways[e] >= d and set(e) & reach for v in e} - reach:
            reach |= more
        if end in reach:
            return d


if __name__ == '__main__':
    steps, _, before = SOUP['rounds'](CHART, 'HABCDEF')
    print([(u, d) for u, d, _ in steps], before)
    assert [(u, d) for u, d, _ in steps] == [('H', 0), ('C', 2), ('E', 4), ('A', 8), ('B', 9), ('D', 12), ('F', 14)]
    far = {u: d for u, d, _ in steps}
    print('slack', {e: (w, abs(far[e[0]] - far[e[1]])) for e, w in CHART.items() if w > abs(far[e[0]] - far[e[1]])})
    soup = {u: d for u, d, _ in SOUP['STEPS']}
    print('soup slack', {e: (w, abs(soup[e[0]] - soup[e[1]])) for e, w in SOUP['WAYS'].items() if w > abs(soup[e[0]] - soup[e[1]])})
    print('trips', trips(ONE), trips(TWO), two_kinds(ONE), two_kinds(TWO), len(ONE), len(TWO))
    assert not trips(ONE) and len(trips(TWO)) == 3 and two_kinds(TWO) is None
    # puzzles
    assert ceil(log2(101)) == 7 and ceil(log2(201)) == 8
    assert next(n for n in range(100, 300) if 2**(n / 10) > n * n) == 144
    T = lambda n, a: 1 if n == 1 else a * T(n // 2, a) + n
    print('T', [T(2**k, 3) for k in range(5)], [T(2**k, 2) for k in range(5)], T(1024, 3), T(1024, 2))
    crates = [13, 22, 8, 31, 17, 26]
    print('crates', [c for k in range(7) for c in combinations(crates, k) if sum(c) == 64], 2**6)
    print('deepest', {v: widest(SOUP['WAYS'], 'H', v) for v in 'ABCDEF'})
