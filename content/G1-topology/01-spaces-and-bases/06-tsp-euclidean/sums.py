"""The rulers of G1 1.6: the room that is left in a ball, a timetable that is no ruler, three rulers with one topology, two odd rulers."""
from itertools import product
from math import hypot


def crow(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def taxi(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def crane(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


def lazy(p, q):
    return 0 if p == q else 1


def short(p, q):
    """Oliver's ruler: it is 30 long, and what is farther is called 30."""
    return min(crow(p, q), LAST)


def is_ruler(d, points, tiny=1e-9):
    return (all((d(p, q) == 0) == (p == q) and d(p, q) == d(q, p) >= 0 for p, q in product(points, repeat=2))
            and all(d(p, r) <= d(p, q) + d(q, r) + tiny for p, q, r in product(points, repeat=3)))


LAST = 30
ROPE, SEAT = 5, 3                                             # Euclid's string, and how far from the peg he sits
SPOT = (3, 4)
FAR = {'crow': 5, 'taxi': 7, 'crane': 4}
HOURS = {('A', 'B'): 1, ('B', 'C'): .5, ('A', 'C'): 10}       # the timetable


def hours(p, q):
    return 0 if p == q else HOURS[tuple(sorted((p, q)))]


def ball(d, points, x, r):
    return {p for p in points if d(x, p) < r}


if __name__ == '__main__':
    small = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
    for d in (crow, taxi, crane, lazy, short):
        assert is_ruler(d, small)
    wide = [(17 * i, 23 * j) for i in range(4) for j in range(4)]
    assert is_ruler(short, wide)
    home = (0, 0)
    assert (crow(home, SPOT), taxi(home, SPOT), crane(home, SPOT)) == tuple(FAR.values())
    # the room that is left: string 5, seat at 3, second string 2
    fine = [(i / 10, j / 10) for i in range(-70, 71) for j in range(-70, 71)]
    seat = (SEAT, 0)
    assert all(crow(home, p) < ROPE for p in ball(crow, fine, seat, ROPE - SEAT))
    assert any(crow(home, p) >= ROPE for p in ball(crow, fine, seat, ROPE - SEAT + .2))
    # crane <= crow <= taxi <= twice crane, so the lawns lie in each other
    for p in fine:
        assert crane(home, p) <= crow(home, p) + 1e-9 <= taxi(home, p) + 2e-9 <= 2 * crane(home, p) + 3e-9
    # the timetable: the direct train is longer than the way over B, and the room that is left is no room
    assert not is_ruler(hours, 'ABC')
    assert ball(hours, 'ABC', 'A', 2) == {'A', 'B'} and ball(hours, 'ABC', 'B', 2 - 1) == {'B', 'C'}
    # more halts behind B, at 1/2, 1/3, 1/4 ... of an hour: each string round B reaches one of them, and none is in the ball round A
    halt = lambda p, q: 0 if p == q else 1 if {p, q} == {'A', 'B'} else 10 if 'A' in (p, q) else 1 / (q if p == 'B' else p) if 'B' in (p, q) else 1
    for n in range(2, 60):
        stops = ['A', 'B', *range(2, n + 2)]
        assert ball(halt, stops, 'A', 2) == {'A', 'B'} and ball(halt, stops, 'B', 1 / n) - {'A', 'B'} == {n + 1}
    # the queue with the lady: number n at 1/n, the lady at 0
    line = [(1 / n, 0) for n in range(1, 60)]
    assert all(ball(crow, [*line, (0, 0)], p, 1 / n - 1 / (n + 1)) == {p} for n, p in enumerate(line, 1))
    # the lazy ruler: string 1/2 holds only the peg. The short ruler: the same lawns up to 30, then everything
    assert ball(lazy, small, home, .5) == {home}
    big = [(5 * i, 5 * j) for i in range(-20, 21) for j in range(-20, 21)]
    assert all(ball(short, big, home, r) == ball(crow, big, home, r) for r in (6, 11, 29, 30)) and ball(short, big, home, 31) == set(big)
    # the answers: string 1 round (1, 5) stays on the right of the upright axis
    assert all(p[0] > 0 for p in ball(crow, [(1 + a, 5 + b) for a, b in fine], (1, 5), 1))
    print('the rulers of 1.6 fit')
