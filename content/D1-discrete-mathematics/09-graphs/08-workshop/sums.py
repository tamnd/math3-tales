"""The numbers of the workshop of D1 Chapter 9: three plates and one pattern, grapes, heaps of coins, and the puzzles."""
from collections import Counter, deque
from itertools import combinations, permutations, product

PATTERN = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3)]
PLATES = {'I': ['13', '15', '25', '26', '34', '45', '46'], 'II': ['12', '14', '16', '23', '24', '35', '56'], 'III': ['13', '14', '23', '24', '26', '35', '56']}
KNIGHTS = {1: (6, 8), 2: (7, 9), 3: (4, 8), 4: (3, 9), 6: (1, 7), 7: (2, 6), 8: (1, 3), 9: (2, 4)}


def matches(threads, order):
    """How many threads lie on lines of the pattern, if order[k] is the pin at place k."""
    on = {frozenset(e) for e in PATTERN}
    return sum(frozenset((order.index(a), order.index(b))) in on for a, b in threads)


def swaps(threads):
    """The least number of exchanges from 123456 to a best place of all pins."""
    best = max(matches(threads, p) for p in permutations('123456'))
    seen, wait = {tuple('123456'): 0}, deque([tuple('123456')])
    while wait:
        now = wait.popleft()
        if matches(threads, now) == best:
            return best, seen[now]
        for i, j in combinations(range(6), 2):
            new = list(now)
            new[i], new[j] = new[j], new[i]
            if tuple(new) not in seen:
                seen[tuple(new)] = seen[now] + 1
                wait.append(tuple(new))


def heaps(coins, largest=True):
    """Take the first heap away and one coin from each of the next ones. All lists on the way; the last is all zeros or stuck."""
    rows = [sorted(coins, reverse=True)]
    while rows[-1] and rows[-1][0]:
        k, *rest = rows[-1]
        rest = [c for c in rest if c] + [0] * rest.count(0)
        full = sum(c > 0 for c in rest)
        if k > full:
            return rows, False
        spots = range(k) if largest else range(full - k, full)
        rows.append(sorted((c - (i in spots) for i, c in enumerate(rest)), reverse=True))
    return rows, True


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for k in range(len(pairs) + 1):
        yield from combinations(pairs, k)


def degrees(n, g):
    return tuple(sum(v in e for e in g) for v in range(n))


if __name__ == '__main__':
    for name, want in (('I', (2, 7, 3, 4)), ('II', (5, 6, 2, 12)), ('III', (3, 7, 3, 4))):
        g = PLATES[name]
        count = Counter(matches(g, p) for p in permutations('123456'))
        best, need = swaps(g)
        assert (matches(g, tuple('123456')), best, need, count[best]) == want
        assert sorted(sum(v in e for e in g) for v in '123456') == [2, 2, 2, 2, 3, 3]
        print(name, want, [''.join(p) for p in permutations('123456') if matches(g, p) == best][:4])
    # plate II has the triangle 1, 2, 4; in the pattern each line joins an even place and an odd one
    assert {'12', '14', '24'} <= set(PLATES['II']) and all((a + b) % 2 for a, b in PATTERN)
    # grapes: three toothpicks at each
    assert [3 * n / 2 for n in (4, 5, 6, 7, 8)] == [6, 7.5, 9, 10.5, 12]
    # heaps of coins
    assert heaps([2, 2, 1, 1]) == ([[2, 2, 1, 1], [1, 1, 0], [0, 0]], True) and heaps([2, 2, 1, 1], False) == ([[2, 2, 1, 1], [2, 0, 0]], False)
    assert heaps([3, 3, 2, 2, 2])[0] == [[3, 3, 2, 2, 2], [2, 2, 1, 1], [1, 1, 0], [0, 0]]
    assert heaps([4, 4, 4, 1, 1]) == ([[4, 4, 4, 1, 1], [3, 3, 0, 0]], False)
    assert heaps([3] * 7)[0][-1] == [1, 0, 0] and not heaps([3] * 7)[1] and heaps([3] * 6)[1]
    real = {tuple(sorted(degrees(5, g), reverse=True)) for g in graphs(5)}
    assert all(heaps(c)[1] == (tuple(sorted(c, reverse=True)) in real) for c in product(range(5), repeat=5))
    # puzzle 1: the letters, with a dot at each end and at each place where strokes meet or turn
    letters = {'E': '322111', 'F': '32111', 'H': '331111', 'T': '3111', 'X': '41111', 'Y': '3111'}
    assert all(sum(map(int, d)) == 2 * (len(d) - 1) for d in letters.values())
    # puzzle 3: one map only with the row sums 4, 2, 2, 1, 1
    assert [g for g in graphs(5) if degrees(5, g) == (4, 2, 2, 1, 1)] == [((0, 1), (0, 2), (0, 3), (0, 4), (1, 2))]
    assert max(p * (10 - p) for p in range(11)) == 25
    # puzzle 6: four dots and three lines
    three = Counter(tuple(sorted(degrees(4, g), reverse=True)) for g in graphs(4) if len(g) == 3)
    assert three == {(2, 2, 2, 0): 4, (3, 1, 1, 1): 4, (2, 2, 1, 1): 12}
    # puzzle 7: three couples 01, 23, 45; person 0 asks the five others and hears 0, 1, 2, 3, 4
    pairs = [e for e in combinations(range(6), 2) if e not in ((0, 1), (2, 3), (4, 5))]
    heard = {degrees(6, g)[1] for k in range(13) for g in combinations(pairs, k) if sorted(degrees(6, g)[1:]) == [0, 1, 2, 3, 4]}
    assert heard == {2}
    # puzzle 8: the four knights
    ring = [1, 6, 7, 2, 9, 4, 3, 8]
    assert all(ring[(i + 1) % 8] in KNIGHTS[ring[i]] for i in range(8))
    start = (frozenset((1, 3)), frozenset((7, 9)))
    seen, wait = {start: 0}, deque([start])
    while wait:
        now = wait.popleft()
        for side in (0, 1):
            for a in now[side]:
                for b in KNIGHTS[a]:
                    if b not in now[0] | now[1]:
                        new = list(now)
                        new[side] = now[side] - {a} | {b}
                        if tuple(new) not in seen:
                            seen[tuple(new)] = seen[now] + 1
                            wait.append(tuple(new))
    assert seen[(frozenset((7, 9)), frozenset((1, 3)))] == 16 and (frozenset((1, 9)), frozenset((3, 7))) not in seen
    print('ok')
