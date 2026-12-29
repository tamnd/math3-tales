"""The numbers of D11 2.6: the twelve boxes that came back, all positions of the small box, and the seven cups."""
from collections import Counter, deque
from itertools import combinations
from random import Random

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 9)                 # 9 is the hole
WRONG = (1, 2, 3, 4, 6, 5, 7, 8, 9)                # the other end


def wrong(s):
    """Pairs of tiles that stand in the wrong order. The hole does not count."""
    t = [n for n in s if n != 9]
    return sum(a > b for a, b in combinations(t, 2))


def pushes(s):
    """All positions one push away, each with True if the push goes up or down."""
    h = s.index(9); r, c = divmod(h, 3)
    for a, b in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
        if 0 <= a < 3 and 0 <= b < 3:
            t = list(s); t[h], t[3*a+b] = t[3*a+b], 9; yield tuple(t), a != r


def search(start):
    dist, q = {start: 0}, deque([start])
    while q:
        s = q.popleft()
        for t, _ in pushes(s):
            if t not in dist: dist[t] = dist[s]+1; q.append(t)
    return dist


def shelf(seed=11):
    """Twelve boxes, filled from the bag. The hole is always in its corner, as Edmund fills them."""
    rnd, out = Random(seed), []
    for _ in range(12):
        t = list(range(1, 9)); rnd.shuffle(t); out.append((*t, 9))
    return out


BOXES = shelf()
LEVERS = {k: (k, k+1, k+2) for k in range(1, 11)}


def turn(cups, which): return tuple(c ^ (i+1 in which) for i, c in enumerate(cups))


def fewest(n, k):
    """The fewest turns of k cups that make n cups stand, or None."""
    dist, q = {n: 0}, deque([n])
    while q:
        d = q.popleft()
        for j in range(max(0, k-(n-d)), min(d, k)+1):
            e = d-j+(k-j)
            if e not in dist: dist[e] = dist[d]+1; q.append(e)
    return dist.get(0), max(n-d for d in dist)


if __name__ == '__main__':
    good, bad = search(GOAL), search(WRONG)
    assert len(good) == len(bad) == 181440 and not set(good) & set(bad)
    assert all(wrong(s) % 2 == 0 for s in good) and all(wrong(s) % 2 == 1 for s in bad)
    assert max(good.values()) == 31 and Counter(good.values())[31] == 2
    for s in list(good)[::97]:
        for t, up in pushes(s):
            assert abs(wrong(s)-wrong(t)) in ((0, 2) if up else (0,))
    for b in BOXES: print(b[:8], wrong(b), good.get(b, 'never'))
    print('can be done:', sum(b in good for b in BOXES), 'of 12; more than ten pushes:', Counter(good.values())[31])
    # one exchange of two tiles mends each refused box
    assert all((b[1], b[0], *b[2:]) in good for b in BOXES if b not in good)
    # the last ring: three tiles in four places
    ends = [s for s in [*good, *bad] if s[:4] == (1, 2, 3, 4) and s[6] == 7]
    assert len(ends) == 24 and sum(s in good for s in ends) == 12
    # seven cups
    print({k: fewest(7, k) for k in range(2, 8)})
    assert [fewest(7, k)[0] for k in range(2, 8)] == [None, 3, None, 3, None, 1] and fewest(7, 2)[1] == 6
    for way in (((1, 2, 3), (1, 4, 5), (1, 6, 7)), ((1, 6, 7), (1, 2, 3), (1, 4, 5)), ((1, 2, 3, 4, 5), (1, 2, 3, 4, 6), (1, 2, 3, 4, 7))):
        c = (1,)*7
        for w in way: c = turn(c, w); print(c, sum(c), end=' ')
        print(); assert not any(c)
    assert fewest(5, 5)[0] == 1 and fewest(8, 3)[0]
    # five cups, all five at a time, one of them upside down: only 1 and 4 come
    d, seen = 1, []
    for _ in range(4): d = 5-d; seen.append(d)
    print(seen)
    # puzzle: 1 to 8 backwards
    back = (8, 7, 6, 5, 4, 3, 2, 1, 9); print(wrong(back), good.get(back))
    print('two by two:', 24//2)
    # the lamps of the volume after two evenings
    lit = set(range(1, 13))-{5}
    for k in (1, 7): lit ^= set(LEVERS[k])
    assert sorted(lit) == [4, 6, 10, 11, 12]
