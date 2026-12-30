"""The numbers of the workshop: the egg and the candle, the butler on the stairs, the eight islands, and the puzzles."""
from itertools import combinations

# The candle: the flame is 3 cm above the table and 90 cm from the wall, the egg in its cup is 9 cm high.
FLAME, WALL, EGG = 3, 90, 9
NEAR, FAR = 10, 60
TEAPOT = 21
GOALS = {33: 18.0, 13: 54.0, 43: 13.5, 27: 22.5}  # the play: the height of the thing and the right place


def shadow(d):
    """The height of the shadow if the egg stands d cm from the flame."""
    return FLAME + (EGG - FLAME) * WALL / d


def halving(goal, tries):
    """The rows of the table: from, to, the middle, its shadow."""
    a, b, rows = NEAR, FAR, []
    for _ in range(tries):
        m = (a + b) / 2
        rows.append((a, b, m, shadow(m)))
        a, b = (m, b) if shadow(m) > goal else (a, m)
    return rows


# The butler on the stairs with 120 steps: Monday up, Tuesday down.
TIMES = ('8.00', '8.15', '8.30', '8.45', '9.00')
MONDAY = (0, 40, 40, 90, 120)
TUESDAY = (120, 110, 60, 45, 0)

# The islands of the play and the places where a bridge can stand.
SEATS = dict(A=(70, 70), B=(200, 50), C=(330, 150), D=(470, 60), E=(580, 170), F=(460, 270), G=(210, 250), H=(80, 230))
BRIDGES = ('AB', 'AH', 'AG', 'BC', 'BG', 'CG', 'CF', 'CD', 'DF', 'DE', 'EF', 'GH')
BUILT = ('AB', 'BC', 'CD')


def pieces(bridges, islands='ABCDEFGH'):
    left, count = set(islands), 0
    while left:
        todo, count = [left.pop()], count + 1
        while todo:
            x = todo.pop()
            more = {y for y in left if x + y in bridges or y + x in bridges}
            left -= more
            todo += more
    return count


def weak(bridges):
    """The bridges whose loss makes one piece more."""
    return [b for b in bridges if pieces([c for c in bridges if c != b]) > pieces(bridges)]


def f(x):
    return x ** 5 + x - 1


if __name__ == '__main__':
    assert (shadow(NEAR), shadow(FAR), shadow(30)) == (57, 12, TEAPOT)
    rows = halving(TEAPOT, 9)
    assert [round(r[3], 1) for r in rows[:5]] == [18.4, 27, 21.8, 19.9, 20.8]
    assert [r[2] for r in rows[:4]] == [35, 22.5, 28.75, 31.875] and round(rows[4][2], 1) == 30.3
    assert (FAR - NEAR) / 2 ** 8 > .1 > (FAR - NEAR) / 2 ** 9
    assert all(abs(shadow(d) - h) < 1e-9 for h, d in GOALS.items()) and 501 <= 2 ** 9 - 1
    # the stairs
    gap = [m - t for m, t in zip(MONDAY, TUESDAY, strict=True)]
    assert gap == [-120, -70, -20, 45, 120]
    part = 20 / 65  # even steps between 8.30 and 8.45
    assert round(30 + 15 * part, 1) == 34.6 and round(40 + 50 * part) == round(60 - 15 * part) == 55
    # the islands: all sets of bridges
    every = [c for k in range(13) for c in combinations(BRIDGES, k)]
    assert min(len(c) for c in every if pieces(c) == 1) == 7
    safe = [c for c in every if pieces(c) == 1 and not weak(c)]
    assert min(map(len, safe)) == 9 and set('AB BC CG GH AH CD DE EF CF'.split()) in [set(c) for c in safe if len(c) == 9]
    assert all(len(weak(c)) == 7 for c in every if len(c) == 7 and pieces(c) == 1)
    assert pieces(BUILT) == 5
    without_c = [b for b in BRIDGES if 'C' not in b]
    assert pieces(without_c, 'ABDEFGH') == 2
    # the puzzles
    assert round(f(.75), 4) == -.0127 and round(f(.76), 4) == .0136
    assert .01 / 2 ** 3 > .001 > .01 / 2 ** 4
    print('ok')
