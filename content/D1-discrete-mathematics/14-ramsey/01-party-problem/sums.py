"""D1 14.1: five guests can avoid three of a kind, six cannot. Each number of the tale is tested here."""
from itertools import combinations, product

FIVE = 'ABCDE'
RING5 = {frozenset(p) for p in ('AB', 'BC', 'CD', 'DE', 'EA')}  # who knows whom at the dinner of last week
RING6 = {frozenset(p) for p in ('AB', 'BC', 'CD', 'DE', 'EF', 'FA')}
DINNER = RING5 | {frozenset('FA'), frozenset('FC')}  # Professor Abel is F
LATER = DINNER | {frozenset('FB')}  # after the cheese F and B know each other


def trios(guests, red):
    """All groups of three with one colour, as (colour, letters)."""
    out = []
    for g in combinations(guests, 3):
        n = sum(frozenset(p) in red for p in combinations(g, 2))
        if n in (0, 3):
            out.append(('red' if n else 'blue', ''.join(map(str, g))))
    return out


def plans(n):
    """All plans for n guests: each one is the set of its red lines."""
    lines = [frozenset(p) for p in combinations(range(n), 2)]
    for choice in product((0, 1), repeat=len(lines)):
        yield {e for e, c in zip(lines, choice, strict=True) if c}


def mixed_corners(guests, red):
    """How often two lines of different colours meet at a guest, over all groups of three."""
    total = 0
    for v in guests:
        r = sum(frozenset((v, w)) in red for w in guests if w != v)
        total += r * (len(guests) - 1 - r)
    return total


if __name__ == '__main__':
    assert trios(FIVE, RING5) == []
    assert len(list(combinations(range(6), 2))) == 6 * 5 // 2 == 15 and 2**15 == 32768
    assert 10 * 2**15 / 3600 > 90
    assert trios('ABCDEF', RING6) == [('blue', 'ACE'), ('blue', 'BDF')]
    # Oliver joins F to the five of last week in all 32 ways, and there is a trio each time
    ways = [RING5 | {frozenset(('F', x)) for x, c in zip(FIVE, choice, strict=True) if c} for choice in product((0, 1), repeat=5)]
    assert len(ways) == 32 and all(trios('ABCDEF', w) for w in ways)
    assert trios('ABCDEF', DINNER) == [('blue', 'BDF'), ('blue', 'BEF')]
    assert trios('ABCDEF', LATER) == [('red', 'ABF'), ('red', 'BCF')]
    assert max(r * (5 - r) for r in range(6)) == 6
    assert mixed_corners('ABCDEF', DINNER) == 36
    assert len(list(combinations(range(6), 3))) == 20 and 20 - 36 // 2 == 2
    # all plans for six and for five
    least = min(len(trios(range(6), p)) for p in plans(6))
    assert least == 2
    good = [p for p in plans(5) if not trios(range(5), p)]
    assert good and all(sum(v in e for e in p) == 2 for p in good for v in range(5))
    print('ok')
