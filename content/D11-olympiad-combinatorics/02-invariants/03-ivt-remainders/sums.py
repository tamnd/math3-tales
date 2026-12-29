"""The numbers of D11 2.3: the lizards behind the stove, the ring in which Oliver walks, the egg, and the families of the play."""


def meet(s, i, j):
    """One lizard of colour i and one of colour j take the third colour."""
    return tuple(n+2 if k not in (i, j) else n-1 for k, n in enumerate(s))


def walk(s, pairs):
    seen = [s]
    for i, j in pairs: seen.append(meet(seen[-1], i, j))
    return seen


def reach(s):
    """All states that the family can come to, with the number of meetings."""
    seen, now = {s: 0}, [s]
    while now:
        now = [b for a in now for i, j in ((0, 1), (0, 2), (1, 2)) if a[i] and a[j] and (b := meet(a, i, j)) not in seen and not seen.update({b: seen[a]+1})]
    return seen


def alike(s):
    """For each colour that all can take in the end: the smallest number of meetings."""
    seen, n = reach(s), sum(s)
    return {k: seen[t] for k in range(3) if (t := tuple(n*(i == k) for i in range(3))) in seen}


GREY, BROWN, RED = 0, 1, 2
WALL = (13, 15, 17)
GAME = walk(WALL, [(GREY, BROWN)]*12+[(BROWN, RED)]+[(GREY, BROWN)]*2)
RING = walk(GAME[-1], [(GREY, RED), (BROWN, RED), (GREY, BROWN)])
assert GAME[12:] == [(1, 3, 41), (3, 2, 40), (2, 1, 42), (1, 0, 44)] and RING == [(1, 0, 44), (0, 2, 43), (2, 1, 42), (1, 0, 44)]
# Oliver lays them out: one of each pair, and he is back where he began.
LAID = walk(WALL, [(GREY, BROWN), (BROWN, RED), (GREY, RED)])
assert LAID == [(13, 15, 17), (12, 14, 19), (14, 13, 18), (13, 15, 17)]
OVER = [tuple(n % 3 for n in s) for s in LAID]
assert OVER == [(1, 0, 2), (0, 2, 1), (2, 1, 0), (1, 0, 2)]

if __name__ == '__main__':
    assert alike(WALL) == {} and all(sorted(n % 3 for n in s) == [0, 1, 2] for s in reach(WALL))
    EGG = (14, 15, 17)
    assert alike(EGG) == {BROWN: 17}
    assert walk(EGG, [(BROWN, RED)]+[(GREY, RED)]*16)[1::16] == [(16, 14, 16), (0, 46, 0)]
    # Every meeting moves all three remainders one step back.
    for s in reach(EGG): assert all(tuple(n % 3 for n in meet(s, i, j)) == tuple((n-1) % 3 for n in s) for i, j in ((0, 1), (0, 2), (1, 2)))
    # The postcard: the ways in which 45 lizards can wear three colours, and those that the family can come to.
    print('ways', sum(1 for a in range(46) for b in range(46-a)), 'reached', len(reach(WALL)))
    # Puzzles: a small family; an egg of another colour; one, doubled or less by three
    assert alike((2, 3, 5)) == {BROWN: 5}
    assert [list(alike(tuple(n+(i == k) for i, n in enumerate(WALL)))) for k in range(3)] == [[BROWN], [RED], [GREY]]
    # The remainder decides, for every small family with at least two colours.
    for s in ((a, b, c) for a in range(9) for b in range(9) for c in range(9) if sum(n > 0 for n in (a, b, c)) > 1):
        want = {k for k in range(3) if (s[k-1]-s[k-2]) % 3 == 0}
        assert set(alike(s)) == want, (s, alike(s))
    # The families of the play
    print([alike(s) for s in ((1, 2, 4), (3, 4, 5), (3, 6, 1), (4, 5, 6))], [alike(s) for s in ((5, 5, 6), (4, 6, 6), (4, 5, 7))])
