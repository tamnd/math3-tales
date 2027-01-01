"""The numbers of D11 10.1: seven nails on a wall, the string round them, and the two tests for a nail."""
from itertools import combinations
from math import gcd

# place of each nail on the squared wall: squares from the left, squares from the bottom
WALL = dict(A=(0, 1), B=(3, 0), C=(9, 1), D=(7, 6), E=(2, 5), F=(4, 3), G=(7, 3))


def turn(p, q, r):
    """More than 0 if r lies left of the line from p to q, less than 0 if it lies right, 0 if it lies on it. No length, no angle."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def line_past(name, wall):
    """A direction in which a line through the nail has all other nails on its left, or None. Directions up to 40 squares are tried."""
    p = wall[name]
    for dx in range(-40, 41):
        for dy in range(-40, 41):
            if gcd(dx, dy) == 1 and all(turn(p, (p[0] + dx, p[1] + dy), wall[o]) > 0 for o in wall if o != name):
                return dx, dy
    return None


def in_triangle(p, a, b, c):
    signs = {turn(a, b, p) > 0, turn(b, c, p) > 0, turn(c, a, p) > 0}
    return len(signs) == 1


def triangles(name, wall):
    """All triangles of three other nails that hold the nail."""
    others = [n for n in wall if n != name]
    return [''.join(t) for t in combinations(others, 3) if in_triangle(wall[name], *(wall[n] for n in t))]


def wrap(start, wall):
    """Hold the string at a touched nail and turn it until it lies on the next one: all other nails must be left of the string."""
    way = [start]
    while True:
        here = way[-1]
        step = next(n for n in wall if n != here and all(turn(wall[here], wall[n], wall[o]) > 0 for o in wall if o not in (here, n)))
        if step == start:
            return way
        way.append(step)


def farthest(dx, dy, wall):
    """The nail that is farthest in the direction (dx, dy)."""
    best = max(dx * x + dy * y for x, y in wall.values())
    (name,) = [n for n, (x, y) in wall.items() if dx * x + dy * y == best]
    return name


if __name__ == '__main__':
    assert all(turn(WALL[a], WALL[b], WALL[c]) for a, b, c in combinations(WALL, 3)), 'three nails in one line'
    four = [farthest(*d, WALL) for d in ((-1, 0), (1, 0), (0, 1), (0, -1))]
    print('left, right, top, bottom:', four)
    assert four == ['A', 'C', 'D', 'B'] and farthest(-1, 1, WALL) == 'E'
    for n in WALL:
        held, past = triangles(n, WALL), line_past(n, WALL)
        print(n, 'line', past, 'triangles', len(held), held)
        assert (past is None) == bool(held)
    assert wrap('A', WALL) == list('ABCDE')
    # the line of the picture through E goes one square right and one square up; all others lie right of it
    assert all(turn(WALL['E'], (3, 6), WALL[n]) < 0 for n in WALL if n != 'E')
    print('fan from A:', [[n for n in 'FG' if in_triangle(WALL[n], *(WALL[c] for c in t))] for t in ('ABC', 'ACD', 'ADE')])
    # F and G may stand on other free places, and the string stays
    for x in range(10):
        for y in range(7):
            w = WALL | {'G': (x, y)}
            if in_triangle((x, y), *(WALL[c] for c in 'ACD')):
                assert ''.join(wrap('A', w)) == 'ABCDE'
    # without E the string touches four nails, and with E and F only as the inside ones there is no third string
    assert wrap('A', {n: WALL[n] for n in 'ABCDFG'}) == list('ABCD')
    moved = WALL | {'G': (6, 3)}  # one square to the left
    assert all(turn(moved[a], moved[b], moved[c]) for a, b, c in combinations(moved, 3)) and wrap('A', moved) == list('ABCDE')
    far = WALL | {'H': (-20, 4)}  # question 2: one nail far out takes the places of A and E
    assert all(turn(far[a], far[b], far[c]) for a, b, c in combinations(far, 3))
    print('with the far nail:', wrap('H', far))
    assert wrap('H', far) == list('HBCD')
    assert turn(WALL['A'], WALL['B'], WALL['G']) == 13
    print('ok')
