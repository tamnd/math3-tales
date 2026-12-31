"""The numbers of the workshop of D1 Chapter 2: slips in piles, beans between matchsticks, paper rings and the puzzles."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, gcd


def turned(p):
    return [p[k:] + p[:k] for k in range(len(p))]


def words(letters, k=None):
    return [''.join(p) for p in permutations(letters, k)]


def strips(n, colours='wr'):
    return [''.join(p) for p in product(colours, repeat=n)]


# each case has its slips and a key. Two slips with the same key show the same thing
CASES = {
    'crew': (words('ABCD', 2), lambda p: ''.join(sorted(p))),
    'anna': (words('AaNn'), str.upper),
    'signal': (words('1234', 2), str),
    'lamps': ([p for p in strips(4) if p.count('r') == 2], lambda p: min(turned(p))),
    'table': (words('ABCD'), lambda p: min(turned(p) + turned(p[::-1]))),
    'sweets': (strips(2, '123'), lambda p: ''.join(sorted(p))),
}


def mixed(slips):
    """The slips out of order, but always in the same way, so that the picture and the play show the same table."""
    n = len(slips)
    step = next(s for s in range(n // 2 + 1, n) if gcd(s, n) == 1) if n > 6 else 5
    return [slips[(i * step + 1) % n] for i in range(n)]


def piles(name):
    slips, key = CASES[name]
    out = {}
    for slip in slips:
        out.setdefault(key(slip), []).append(slip)
    return out


def rings(n, colours='wr', mirror=False):
    out = {}
    for p in strips(n, colours):
        out.setdefault(min(turned(p) + (turned(p[::-1]) if mirror else [])), []).append(p)
    return out


def beans(k):
    """The rows with k beans and two matchsticks."""
    return sorted({''.join(p) for p in permutations('o' * k + '||')}) if k < 5 else ['x'] * comb(k + 2, 2)


BEANS = [comb(k + 2, 2) for k in range(7)]
FOUR = sorted(beans(4), key=lambda r: tuple(-len(part) for part in r.split('|')))
FIVES = rings(5)


def after(line):
    """The next line in the order of a dictionary."""
    everything = sorted(permutations(sorted(line)))
    return everything[everything.index(tuple(line)) + 1]


def paths(x, y, stop=None):
    """The courses from (0, 0) to (x, y) with steps to the east and to the north. With stop: only those through that buoy."""
    if stop:
        return paths(*stop) * paths(x - stop[0], y - stop[1])
    return 1 if x == 0 or y == 0 else paths(x - 1, y) + paths(x, y - 1)


if __name__ == '__main__':
    sizes = {name: sorted(len(p) for p in piles(name).values()) for name in CASES}
    assert {name: len(c[0]) for name, c in CASES.items()} == {'crew': 12, 'anna': 24, 'signal': 12, 'lamps': 6, 'table': 24, 'sweets': 9}
    assert sizes == {'crew': [2] * 6, 'anna': [4] * 6, 'signal': [1] * 12, 'lamps': [2, 4], 'table': [8] * 3, 'sweets': [1, 1, 1, 2, 2, 2]}
    for slips, _ in CASES.values():
        assert sorted(mixed(slips)) == sorted(slips)
    # beans
    assert BEANS == [1, 3, 6, 10, 15, 21, 28]
    for k in range(5):
        assert len(beans(k)) == BEANS[k] == sum(sum(s) == k for s in product(range(k + 1), repeat=3))
        assert sum(r.endswith('|') for r in beans(k)) == k + 1
    assert all(BEANS[k] == BEANS[k - 1] + k + 1 for k in range(1, 7))
    assert len(FOUR) == 15
    # rings
    assert len(strips(5)) == 32
    assert sorted(len(p) for p in rings(3).values()) == [1, 1, 3, 3] and len(strips(3)) == 8
    assert [[1 + k * i % 5 for i in range(5)] for k in (2, 3, 4)] == [[1, 3, 5, 2, 4], [1, 4, 2, 5, 3], [1, 5, 4, 3, 2]]
    assert sorted(len(p) for p in FIVES.values()) == [1, 1] + [5] * 6
    assert len(FIVES) == 8 == len(rings(5, mirror=True)) == 2 + 30 // 5
    assert (len(rings(6)), len(rings(6, mirror=True))) == (14, 13)
    odd = [k for k in rings(6) if min(turned(k[::-1])) != k]
    assert len(odd) == 2
    assert all(k.count('r') == 3 for k in odd)
    assert min(turned('rrwrww')) in odd and min(turned('rrwwrw')) in odd and min(turned('rrwrww')) != min(turned('rrwwrw'))
    # puzzles
    assert comb(10, 3) == 120 and 10 * 9 * 8 == 720
    assert paths(5, 3) == 56 == comb(8, 3)
    assert paths(5, 3, (2, 1)) == 30 == 3 * 10
    assert 56 - 30 == 26
    tiles = {tuple(sorted(p)) for p in product(range(7), repeat=2)}
    assert len(tiles) == 28 == comb(8, 2) == 7 + (49 - 7) // 2
    assert after((3, 5, 2, 6, 4, 1)) == (3, 5, 4, 1, 2, 6)
    seats = [p for p in permutations(range(1, 8)) if p[0] != 1 and p[-1] != 1]
    assert len(seats) == 3600 == factorial(7) - 2 * factorial(6)
    assert factorial(11) // (factorial(4) * factorial(4) * factorial(2)) == 34650 == factorial(12) // factorial(4)**3
    assert 34650 // 6 == 5775
    assert len(list(combinations('0123456789', 4))) == 210
    assert len(list(combinations_with_replacement('0123456789', 4))) == comb(13, 4) == 715
    assert 10**4 == 10000
    assert [[comb(n, k) for k in range(n + 1)] for n in range(5)] == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert comb(5, 2) == 10
    print('ok')
