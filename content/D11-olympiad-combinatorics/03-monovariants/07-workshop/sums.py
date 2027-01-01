"""The numbers of the workshop of D11 Chapter 3: cards, five slips in a ring, eight coins, and the puzzles."""
from functools import lru_cache
from itertools import combinations, groupby, permutations, product

# First experiment: cards in a row, two neighbours in the wrong order change places.
CARDS = (4, 1, 5, 2, 3)


def wrong(row):
    """The pairs in the wrong order."""
    return [(a, b) for a, b in combinations(row, 2) if a > b]


def swaps(row):
    """All rows after one swap of neighbours in the wrong order."""
    return [row[:i] + (row[i + 1], row[i]) + row[i + 2:] for i in range(len(row) - 1) if row[i] > row[i + 1]]


WAY1 = [(4, 1, 5, 2, 3), (1, 4, 5, 2, 3), (1, 4, 2, 5, 3), (1, 2, 4, 5, 3), (1, 2, 4, 3, 5), (1, 2, 3, 4, 5)]
WAY2 = [(4, 1, 5, 2, 3), (4, 1, 2, 5, 3), (4, 1, 2, 3, 5), (1, 4, 2, 3, 5), (1, 2, 4, 3, 5), (1, 2, 3, 4, 5)]

# Second experiment: five whole numbers in a ring with a positive sum.
RING = (2, -3, 4, -1, 1)


def turn(row, i):
    """The negative number at i becomes positive, and both neighbours get it added."""
    assert row[i] < 0
    new = list(row)
    new[i] = -row[i]
    new[i - 1] += row[i]
    new[(i + 1) % 5] += row[i]
    return tuple(new)


def unrest(row):
    """The sum of the squares of the differences of the numbers that are next but one."""
    return sum((row[(i + 1) % 5] - row[i - 1]) ** 2 for i in range(5))


@lru_cache(None)
def results(row):
    """All pairs (number of moves, last ring) over all orders of moves, and the number of orders."""
    bad = [i for i in range(5) if row[i] < 0]
    if not bad:
        return frozenset({(0, row)}), 1
    out, ways = set(), 0
    for i in bad:
        r, w = results(turn(row, i))
        out |= {(n + 1, last) for n, last in r}
        ways += w
    return frozenset(out), ways


def first_run(row):
    """Always turn the smallest number."""
    rows = [row]
    while min(rows[-1]) < 0:
        rows.append(turn(rows[-1], rows[-1].index(min(rows[-1]))))
    return rows


RUN = first_run(RING)
STARTS = [RING, (-2, 3, -4, 5, -1), (1, 1, -5, 3, 1), (-1, -1, 7, -1, -3)]


# Third experiment: the machine with n gold and n silver coins.
def blocks(row):
    return [''.join(g) for _, g in groupby(row)]


def pull(row, k):
    b, end = blocks(row), 0
    for i, x in enumerate(b):
        end += len(x)
        if k <= end:
            return x + ''.join(b[:i] + b[i + 1:])


def rows(n):
    return [''.join('G' if i in gold else 'S' for i in range(2 * n)) for gold in combinations(range(2 * n), n)]


def opens(row, k):
    seen = set()
    while len(blocks(row)) > 2:
        if row in seen:
            return False
        seen.add(row)
        row = pull(row, k)
    return True


OPEN8 = {k: sum(opens(r, k) for r in rows(4)) for k in range(1, 9)}
SHUT = {1: 'GSSSSGGG', 2: 'GGSSSSGG', 3: 'GGGSSSSG', 7: 'GGSSGGSS', 8: 'GGSSGGSS'}


def clock(row):
    """Puzzle 5: the egg clock of 3.5."""
    places = [i for i, c in enumerate(row, 1) if c]
    return 2 * sum(places) - len(places) ** 2


SEVEN = [''.join('H' if c else 'T' for c in r) for r in product((0, 1), repeat=5) if clock(r) == 7]


@lru_cache(None)
def cups(a, b, c):
    """Puzzle 3: the lengths of all runs."""
    out = set()
    if a:
        out |= {n + 1 for n in cups(a - 1, b + 3, c)}
    if b:
        out |= {n + 1 for n in cups(a, b - 1, c + 3)}
    if c:
        out |= {n + 1 for n in cups(a, b, c - 1)}
    return frozenset(out or {0})


# The next door: the seven marbles of 3.2, and how many of the 128 ways have each number of pairs inside a bowl.
PAIRS = 'AB AC AE BC BE CD CE CG DF EF FG'.split()
HOPS = ('ABCE', 'ABCEF', 'ABEF', 'ABF', 'ABCF', 'ACF')


def inside(left):
    return sum((a in left) == (b in left) for a, b in PAIRS)


WAYS = [inside({n for n, c in zip('ABCDEFG', bits, strict=False) if c}) for bits in product((0, 1), repeat=7)]


if __name__ == '__main__':
    assert [inside(h) for h in HOPS] == [8, 7, 6, 4, 3, 2] and len(WAYS) == 128 and min(WAYS) == 2
    for way in (WAY1, WAY2):
        assert all(b in swaps(a) for a, b in zip(way, way[1:], strict=False))
        print([len(wrong(r)) for r in way])
    assert wrong(CARDS) == [(4, 1), (4, 2), (4, 3), (5, 2), (5, 3)]
    for row in permutations(range(1, 6)):
        assert all(len(wrong(r)) == len(wrong(row)) - 1 for r in swaps(row))
        # the differences of neighbouring cards follow the rule of the ring
        for i in range(4):
            if row[i] > row[i + 1]:
                d = [b - a for a, b in zip(row, row[1:], strict=False)]
                new = row[:i] + (row[i + 1], row[i]) + row[i + 2:]
                e = [b - a for a, b in zip(new, new[1:], strict=False)]
                want = d[:]
                want[i] = -d[i]
                if i:
                    want[i - 1] += d[i]
                if i < 3:
                    want[i + 1] += d[i]
                assert e == want
        # puzzle 2: any pair in the wrong order changes places
        for i, j in combinations(range(5), 2):
            if row[i] > row[j]:
                new = list(row)
                new[i], new[j] = new[j], new[i]
                between = sum(row[j] < x < row[i] for x in row[i + 1:j])
                assert len(wrong(row)) - len(wrong(new)) == 1 + 2 * between
    print(RUN, [unrest(r) for r in RUN])
    for s in STARTS:
        print(s, sum(s), unrest(s), results(s))
    tried = 0
    for row in product(range(-4, 5), repeat=5):
        if sum(row) > 0:
            tried += 1
            for i in range(5):
                if row[i] < 0:
                    assert unrest(turn(row, i)) - unrest(row) == 2 * row[i] * sum(row)
            assert len(results(row)[0]) == 1
    print('rings tried', tried)
    print(OPEN8, {k: [opens(r, k) for r in [SHUT[k]]] for k in SHUT})
    assert not any(opens(r, k) for k, r in SHUT.items())
    print({n: [k for k in range(1, 2 * n + 1) if all(opens(r, k) for r in rows(n))] for n in range(1, 7)})
    print(SEVEN, cups(1, 0, 0), opens('GGGSSSGGSS', 9))
    assert cups(1, 0, 0) == {13} and not opens('GGGSSSGGSS', 9) and OPEN8 == {1: 2, 2: 6, 3: 20, 4: 70, 5: 70, 6: 70, 7: 64, 8: 8}
    assert results(RING) == (frozenset({(4, (0, 2, 0, 0, 1))}), 3) and {n for n, _ in results(STARTS[2])[0]} == {18} and tried == 27549
    assert [unrest(r) for r in RUN] == [42, 24, 18, 12, 6]
    three = ['GSGGSSSG']    # the row of Figure 4 with the finger at the seventh place
    while len(blocks(three[-1])) > 2:
        three.append(pull(three[-1], 7))
    assert three[1:] == ['SSSGSGGG', 'GGGSSSGS', 'GGGGSSSS']
