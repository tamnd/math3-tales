"""The numbers of the workshop of D11 Chapter 10. It borrows the counting programs of the tales."""
import os
import sys
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from wall import WALL, general, hull, turn

CHAPTER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def tale(folder):
    """The sums.py of another tale of the chapter."""
    spec = spec_from_file_location('sums_' + folder[:2], os.path.join(CHAPTER, folder, 'sums.py'))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lines, bells, rooms, lattice = tale('02-cgeo-lines'), tale('03-cgeo-rotating'), tale('04-cgeo-triangulations'), tale('05-cgeo-lattice')

# first experiment: five pins, and the band touches five, four or three of them; then the four that remain
FIVE = {5: [(0, 1), (2, 0), (5, 1), (4, 4), (1, 5)], 4: [(0, 0), (5, 1), (4, 5), (1, 4), (3, 2)], 3: [(0, 0), (6, 1), (2, 5), (2, 2), (3, 2)]}
KEEP = {5: [0, 1, 2, 3], 4: [0, 1, 2, 3], 3: [0, 1, 3, 4]}

# second experiment: iron pins and copper pins on the places of the wall, and one cut through two places where there is one
BOARDS = [('AE', 'BCD'), ('BD', 'ACE'), ('CG', 'ABD'), ('CF', 'ABD'), ('FG', 'ACD')]
CUTS = {1: ((1.2, -.5), (2.8, 6.5)), 3: ((3.95, -.5), (8.6, 6.5))}

# third experiment: the example with three fields, and four patches with four fields
SHOWN = [(0, 0), (3, 0), (0, 2)]
FOURS = [[(0, 1), (2, 0), (4, 1), (2, 2)], [(0, 0), (4, 0), (1, 2)], [(0, 0), (2, 0), (2, 2), (0, 2)], [(0, 0), (4, 0), (4, 1), (0, 1)]]

SIX = [(0, 0), (2, 3), (3, 1), (5, 4), (6, 0), (1, 6)]                      # puzzle 1
ELL = [(0, 0), (5, 0), (5, 2), (2, 2), (2, 5), (0, 5)]                      # puzzle 2
TEETH = [(0, 0), (6, 0), (5, 5), (4, 1), (2, 1), (1, 5)]                    # puzzle 5
SNAKE = [(0, 0), (8, 0), (8, 5), (2, 5), (2, 7), (8, 7), (8, 9), (0, 9), (0, 3), (6, 3), (6, 2), (0, 2)]   # Alice's second room
SNAKE_LAMPS = (1, 5, 10)
FIRST_PINS = [(0, 0), (1, 0), (3, 1), (1, 3), (0, 1)]                       # puzzle 8: the pin at (3, 1) moves to (2, 2)
MOVED_PINS = [(0, 0), (1, 0), (2, 2), (1, 3), (0, 1)]
SIXBELLS = {n: WALL[n] for n in 'ABCDEF'}                                   # puzzle 7


def touched(points):
    return len(hull(points))


def meet(iron, copper):
    """The areas in the band round the iron pins and in the band round the copper pins have a point in common."""
    def holds(p, rim):
        return len(rim) > 2 and all(turn(rim[k - 1], rim[k], p) > 0 for k in range(len(rim)))

    def sides(points):
        rim = hull(points) if len(points) > 2 else list(points)
        return rim, [(rim[k - 1], rim[k]) for k in range(len(rim))]

    (a, aa), (b, bb) = sides(iron), sides(copper)
    return any(holds(p, b) for p in a) or any(holds(p, a) for p in b) or any(
        turn(p, q, r) * turn(p, q, s) < 0 and turn(r, s, p) * turn(r, s, q) < 0 for p, q in aa for r, s in bb)


if __name__ == '__main__':
    for n, pins in FIVE.items():
        assert general(pins) and touched(pins) == n
        assert touched([pins[k] for k in KEEP[n]]) == 4
    assert [touched([p for p in FIVE[3] if p != q]) for q in FIVE[3]].count(4) == 1     # with three on the band only one pin may go here
    assert set(hull([FIVE[3][k] for k in (0, 1, 2)])).isdisjoint({(2, 2), (3, 2)})
    # five pins on a field of 5 by 5 crossings: four of them are always touched
    tried = 0
    for pins in combinations(product(range(5), repeat=2), 5):
        if general(pins):
            tried += 1
            assert any(touched(four) == 4 for four in combinations(pins, 4))
    print('sets of five pins on 25 crossings:', tried)

    for k, (iron, copper) in enumerate(BOARDS, 1):
        i, c = [WALL[n] for n in iron], [WALL[n] for n in copper]
        print('board', k, 'changes', lines.changes(i, c), 'cuts', lines.fewest(i, c), 'areas meet', meet(i, c))
        assert (lines.fewest(i, c) == 2) == meet(i, c) == (k not in CUTS)
        if k in CUTS:
            assert lines.parted(i, c, [CUTS[k]])
    assert [lines.changes([WALL[n] for n in i], [WALL[n] for n in c]) for i, c in BOARDS] == [2, 4, 2, 2, 0]
    for five in combinations(product(range(4), repeat=2), 5):
        if general(five):
            for i in combinations(five, 2):
                c = [p for p in five if p not in i]
                assert meet(i, c) == (lines.fewest(i, c) == 2)

    assert lattice.count(SHOWN) == (1, 6, 3)
    assert [lattice.count(p) for p in FOURS] == [(3, 4, 4), (2, 6, 4), (1, 8, 4), (0, 10, 4)]

    assert hull(SIX) == [(0, 0), (6, 0), (5, 4), (1, 6)]
    assert all(turn((0, 0), (6, 0), p) > 0 and turn((6, 0), (1, 6), p) > 0 and turn((1, 6), (0, 0), p) > 0 for p in ((2, 3), (3, 1)))
    assert lattice.count(ELL) == (7, 20, 16) and 5 * 2 + 2 * 3 == 16
    assert 180 * 10 == 1800
    table = rooms.lit(TEETH)
    assert all(rooms.dark(table, [k]) for k in range(1, 7)) and not rooms.dark(table, [1, 4])
    assert len(rooms.triangulations(TEETH)[0]) == 4
    left = {n: bells.counts(n, SIXBELLS) for n in SIXBELLS}
    print('six bells, pins on the left while the string turns round each:', {n: (min(v), max(v)) for n, v in left.items()})
    assert all(2 in v and 3 in v for v in left.values())
    for start in SIXBELLS:
        for u in ((1, 1), (1, -3), (-2, 1), (-1, -4)):
            here = bells.sides(start, u, SIXBELLS)
            rung = {step[4] for step in bells.run((start, u), SIXBELLS, 60)}
            if len(here[0]) in (2, 3):
                assert rung == set('ABCDEF')
            if len(here[0]) in (0, 5):
                assert rung == set('ABCDE')
    snake = rooms.lit(SNAKE)
    assert all(rooms.dark(snake, p) for p in combinations(range(1, 13), 2)) and not rooms.dark(snake, SNAKE_LAMPS)
    # board 5: the iron pins lie inside the triangle of the copper pins, so the bands do not touch
    a, b, c = hull([WALL[n] for n in 'ACD'])
    assert all(turn(a, b, WALL[n]) > 0 and turn(b, c, WALL[n]) > 0 and turn(c, a, WALL[n]) > 0 for n in 'FG')
    # puzzle 8: pins of the same kind, first neighbours, and after the move not neighbours
    alike = [[(p, q) for p, q in combinations(h, 2) if (p[0] - q[0]) % 2 == 0 == (p[1] - q[1]) % 2] for h in (FIRST_PINS, MOVED_PINS)]
    assert alike == [[((3, 1), (1, 3))], [((0, 0), (2, 2))]]
    assert touched(FIRST_PINS) == touched(MOVED_PINS) == 5
    assert (1, 1) in lattice.nails(MOVED_PINS)[0] and lattice.squares(MOVED_PINS) < lattice.squares(FIRST_PINS)
    # each set of five crossings that a band touches has a crossing inside: all such sets on 5 by 5 crossings
    for pins in combinations(product(range(5), repeat=2), 5):
        if general(pins) and touched(pins) == 5:
            assert lattice.count(hull(pins))[0] > 0
    print('ok')
