"""The numbers of D1 9.3: reports that can and cannot be maps, regular graphs, and the method of Havel and Hakimi."""
from itertools import combinations, product

ISLES = 'abcde'
LINES = ['ab', 'ac', 'bc', 'cd', 'de']
REPORTS = {'north': [3, 3, 2, 2, 2], 'east': [4, 3, 3, 2, 2, 2, 1], 'south': [3, 3, 1, 1], 'west': [4, 4, 4, 1, 1]}
NORTH = ['pq', 'pr', 'ps', 'qt', 'qr', 'ts']                     # the map that the method builds for the report from the north
BEFORE = ['vw', 'vz', 'vy', 'xw', 'xz', 'xy']                    # another map for the north: the two 3s are not joined
AFTER = ['vx', 'vz', 'vy', 'xw', 'xz', 'wy']                     # the lines vw, xy have become vx, wy
SEVEN = [(i, (i + k) % 7) for i in range(7) for k in (1, 2)]     # seven dots, four lines at each
EIGHT = [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]  # eight dots, three lines at each


def degrees(lines, dots):
    return [sum(v in e for e in lines) for v in dots]


def steps(numbers):
    """Largest first. It returns the sorted lists on the way, and True if all numbers come down to 0."""
    now = sorted(numbers, reverse=True)
    way = [now]
    while now and now[0]:
        k, rest = now[0], now[1:]
        if k > len(rest) or rest[k - 1] == 0:
            return way, False
        now = sorted([x - 1 for x in rest[:k]] + rest[k:], reverse=True)
        way.append(now)
    return way, True


def lists(n):
    """The degree lists of all simple graphs with n dots."""
    pairs = list(combinations(range(n), 2))
    return {tuple(sorted(degrees(g, range(n)), reverse=True)) for r in range(len(pairs) + 1) for g in combinations(pairs, r)}


if __name__ == '__main__':
    assert {k: sum(v) for k, v in REPORTS.items()} == {'north': 12, 'east': 17, 'south': 8, 'west': 14}
    assert steps(REPORTS['north']) == ([[3, 3, 2, 2, 2], [2, 2, 1, 1], [1, 1, 0], [0, 0]], True)
    assert steps(REPORTS['west']) == ([[4, 4, 4, 1, 1], [3, 3, 0, 0]], False)
    assert not steps(REPORTS['south'])[1]
    assert degrees(NORTH, 'pqrst') == REPORTS['north']
    assert degrees(BEFORE, 'vxwyz') == degrees(AFTER, 'vxwyz') == REPORTS['north'] and len(set(AFTER)) == 6
    assert degrees(SEVEN, range(7)) == [4] * 7 and len({frozenset(e) for e in SEVEN}) == 14
    assert degrees(EIGHT, range(8)) == [3] * 8 and len({frozenset(e) for e in EIGHT}) == 12
    # the method says yes exactly for the lists that are maps, and an odd list is never one (all lists with up to 6 dots)
    for n in range(1, 7):
        real = lists(n)
        assert all(sum(x) % 2 == 0 for x in real)
        for numbers in product(range(n), repeat=n):
            if list(numbers) == sorted(numbers, reverse=True):
                assert steps(numbers)[1] == (numbers in real)
    assert (3, 1, 1, 1) in lists(4) and (5, 3, 2, 2, 1, 1) in lists(6)
    print('ok')
