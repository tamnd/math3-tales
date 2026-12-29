"""The numbers of D11 2.5: wrong pairs, the walk of the hole, the queue, and the small boxes of the play."""
from collections import deque
from itertools import permutations
from random import Random

BOX = [*range(1, 14), 15, 14, 16]                  # the box of Edmund; 16 is the hole
WALK = [(3, 3), (3, 2), (2, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]  # a walk of the hole that comes home
# small boxes with 5 tiles, and the fewest pushes
PLAY = [((1, 3, 5, 4, 2, 6), 4), ((1, 2, 3, 5, 4, 6), None), ((2, 3, 6, 1, 4, 5), 5), ((4, 1, 6, 2, 3, 5), None)]


def wrong(s):
    """How many pairs stand in the wrong order."""
    return sum(s[i] > s[j] for i in range(len(s)) for j in range(i+1, len(s)))


def home(s, w):
    """How many steps the hole is away from the last corner of a box of width w."""
    i = s.index(len(s))
    return (len(s)//w-1-i//w)+(w-1-i % w)


def pushes(s, w):
    """All boxes after one push."""
    i, h = s.index(len(s)), len(s)//w
    for r, c in ((i//w+1, i % w), (i//w-1, i % w), (i//w, i % w+1), (i//w, i % w-1)):
        if 0 <= r < h and 0 <= c < w:
            t = list(s); t[i], t[r*w+c] = t[r*w+c], t[i]; yield tuple(t)


def near(s, i, j):
    """Exchange the places i < j by exchanges of neighbours only; gives all lists on the way."""
    s, way = list(s), [list(s)]
    for k in [*range(i, j), *range(j-2, i-1, -1)]: s[k], s[k+1] = s[k+1], s[k]; way.append(list(s))
    return way


QUEUE = near([5, 2, 3, 4, 1], 0, 4)

if __name__ == '__main__':
    assert wrong(BOX) == 1 and home(BOX, 4) == 0
    # The hole comes home after an even number of steps, and each step goes from dark to light or back.
    assert len(WALK)-1 == 10 and all(abs(a-c)+abs(b-d) == 1 for (a, b), (c, d) in zip(WALK, WALK[1:], strict=False)) and len(set(WALK[1:-1])) == 8
    # The queue: four exchanges for the father, three for the son; each changes the number of wrong pairs by exactly 1.
    assert len(QUEUE)-1 == 7 and QUEUE[-1] == [1, 2, 3, 4, 5] and [wrong(q) for q in QUEUE] == [7, 6, 5, 4, 3, 2, 1, 0]
    assert all(len(near(range(n), 0, n-1))-1 == 2*(n-2)+1 for n in range(2, 12))
    # Any exchange changes the number of wrong pairs by an odd number (all lists of 6, all pairs).
    for p in permutations(range(1, 7)):
        for i in range(6):
            for j in range(i+1, 6):
                q = list(p); q[i], q[j] = q[j], q[i]; assert (wrong(q)-wrong(p)) % 2
    # Each push keeps the parity of both together; and Oliver ends with 11 and 12, with 1 and 2, or with 3 and 8.
    rng, s = Random(1), tuple(BOX)
    for _ in range(20000):
        s = rng.choice(list(pushes(s, 4))); assert (wrong(s)+home(s, 4)) % 2 == 1
    for a, b in ((11, 12), (1, 2), (3, 8)):
        t = [*range(1, 17)]; t[a-1], t[b-1] = b, a; assert wrong(t) % 2 == 1
    ring = [*range(1, 13), 14, 15, 13, 16]; assert wrong(ring) == 2
    # Puzzles: all backwards, the hole in front, and 6 and 9 alike
    assert wrong([*range(15, 0, -1), 16]) == 105
    front = [16, *range(1, 16)]; assert wrong(front) == 15 and home(front, 4) == 6 and (15+6) % 2 == 1
    two = list(BOX); two[5], two[8] = 9, 6; assert wrong(two) % 2 == 0
    # The small box of the play: half of all 720 boxes can be reached, and the sum tells which half.
    goal, far = tuple(range(1, 7)), {tuple(range(1, 7)): 0}; q = deque([goal])
    while q:
        a = q.popleft()
        for b in pushes(a, 3):
            if b not in far: far[b] = far[a]+1; q.append(b)
    assert len(far) == 360 and all((p in far) == ((wrong(p)+home(p, 3)) % 2 == 0) for p in permutations(range(1, 7)))
    assert all(far.get(p) == n for p, n in PLAY)
