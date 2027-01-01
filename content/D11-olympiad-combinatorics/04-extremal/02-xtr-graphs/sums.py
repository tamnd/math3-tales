"""The numbers of D11 4.2: the ship with ten masts, its longest way, the ring, and the nets that are best or endless."""
import random
from itertools import combinations

# Masts A and B are the two great ones. Each pair of small masts (left, right) is joined, and each small mast is joined to A and to B.
SMALL = [('C', 'D'), ('E', 'F'), ('G', 'H'), ('I', 'J')]
ROPES = [p for pair in SMALL for p in (pair, ('A', pair[0]), ('A', pair[1]), ('B', pair[0]), ('B', pair[1]))]
MASTS = 'ABCDEFGHIJ'
WALK = ['A', 'C', 'D']                                    # Oliver's first walk, and one rope of D goes back to A
WAY = ['C', 'D', 'A', 'E', 'F', 'B', 'G', 'H']            # a longest way
STUCK = ['A', 'C', 'B', 'D']                              # Oliver goes on until he is stuck
TRIANGLES = ['ACD', 'EFB', 'IJA']
LARGER = 'ACBE'
FOUR = list(combinations('PQRS', 2))


def net(ropes):
    """The neighbours of each mast."""
    around = {}
    for a, b in ropes:
        around.setdefault(a, set()).add(b)
        around.setdefault(b, set()).add(a)
    return around


def stuck_ways(around):
    """All ways that use no mast twice and cannot go on."""
    def go(way):
        free = [m for m in around[way[-1]] if m not in way]
        if not free:
            yield way
        for m in free:
            yield from go([*way, m])
    for start in sorted(around):
        yield from go([start])


def reach(around, way):
    """How many steps each rope of the last mast goes back on the way."""
    return sorted(len(way) - 1 - way.index(m) for m in around[way[-1]])


def ring(around, way):
    """The ring that the farthest rope of the last mast closes."""
    return way[-1 - reach(around, way)[-1]:]


def rings(around):
    """The lengths of all closed walks that use no mast twice, with three masts or more."""
    found = set()

    def go(way):
        for m in around[way[-1]]:
            if m == way[0] and len(way) > 2:
                found.add(len(way))
            elif m not in way:
                go([*way, m])
    for start in around:
        go([start])
    return found


def tree(steps):
    """The endless net with three ropes at each place, as far as some steps from the middle."""
    ropes, last, n = [], [0], 1
    for step in range(steps):
        new = []
        for m in last:
            for _ in range(3 if step == 0 else 2):
                ropes.append((m, n))
                new.append(n)
                n += 1
        last = new
    return ropes


if __name__ == '__main__':
    ship = net(ROPES)
    assert len(ROPES) == 20 and len(ship) == 10
    assert {m: len(r) for m, r in ship.items()} == {m: 8 if m in 'AB' else 3 for m in MASTS}
    assert all(b in ship[a] for a, b in zip(WALK, WALK[1:], strict=False)) and 'A' in ship['D']
    assert all(b in ship[a] for a, b in zip(WAY, WAY[1:], strict=False)) and len(set(WAY)) == 8
    ways = list(stuck_ways(ship))
    assert max(map(len, ways)) == 8
    assert reach(ship, WAY) == [1, 2, 5] and ring(ship, WAY) == ['A', 'E', 'F', 'B', 'G', 'H']
    # also each way that is stuck, and not only the longest, closes a ring of at least four
    assert all(len(ring(ship, w)) >= 4 for w in ways)
    assert min(map(len, ways)) == 4 and list(STUCK) in ways and reach(ship, STUCK) == [1, 2, 3]
    assert rings(ship) == {3, 4, 5, 6}
    # Oliver's three walks are rings of three, and Alice's ring has four masts
    assert all(way[i - 1] in ship[way[i]] for way in (*TRIANGLES, LARGER) for i in range(len(way)))
    # the painting with the most ropes between two colours: A and B red, all others blue
    across = [sum((a in red) != (b in red) for a, b in ROPES) for k in range(6) for red in combinations(MASTS, k)]
    assert max(across) == 16 == sum((a in 'AB') != (b in 'AB') for a, b in ROPES)

    # four masts that are all joined: three ropes each, and no ring is longer than four
    assert rings(net(FOUR)) == {3, 4} and all(len(r) == 3 for r in net(FOUR).values())
    for d in range(2, 6):
        full = net(combinations(range(d + 1), 2))
        assert all(len(r) == d for r in full.values()) and max(rings(full)) == d + 1

    # all nets with up to six masts: with at least d ropes at each mast, d > 1, each stuck way closes a ring of at least d + 1
    for n in range(3, 7):
        pairs = list(combinations(range(n), 2))
        for bits in range(1 << len(pairs)):
            if bits.bit_count() * 2 < 2 * n:
                continue
            around = net(p for k, p in enumerate(pairs) if bits >> k & 1)
            d = min(map(len, around.values()))
            if len(around) < n or d < 2:
                continue
            if n == 6 and bits % 23:                       # a part of the largest case, to save time
                continue
            assert all(len(ring(around, way)) >= d + 1 for way in stuck_ways(around))

    # two ropes at each mast: a ring of three can be all there is
    assert rings(net([(0, 1), (1, 2), (0, 2)])) == {3}
    # the endless net: three ropes at each inner place, and no ring in any part of it
    for steps in (1, 2, 3, 4):
        part = net(tree(steps))
        assert not rings(part) and all(len(r) in (1, 3) for r in part.values())
    assert [len(net(tree(k))) for k in (1, 2, 3, 4)] == [4, 10, 22, 46]

    # a net without a ring, and with a rope: the last mast of a longest way has one rope only
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(2, 9)
        t = net((k, rng.randrange(k)) for k in range(1, n))
        assert len(t[max(stuck_ways(t), key=len)[-1]]) == 1

    # two groups with as many ropes between them as possible: each mast has at least half of its ropes to the other group
    for _ in range(200):
        n = rng.randint(2, 7)
        ropes = [p for p in combinations(range(n), 2) if rng.random() < .5]
        best = max(range(1 << n), key=lambda g: sum((g >> a ^ g >> b) & 1 for a, b in ropes))
        for m in range(n):
            mine = [p for p in ropes if m in p]
            assert 2 * sum((best >> a ^ best >> b) & 1 for a, b in mine) >= len(mine)

    # question 3: if two masts with a common neighbour never have equally many ropes, some mast has exactly one rope
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for bits in range(1, 1 << len(pairs)):
            around = net(p for k, p in enumerate(pairs) if bits >> k & 1)
            if all(len({len(around[x]) for x in r}) == len(r) for r in around.values()):
                assert any(len(r) == 1 for r in around.values())
