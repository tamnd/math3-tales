"""Checks each number of N2 2.6: the ditch, the gap at stone two, the two ways to the gate, the stream, the puzzles and the maps of the play."""
import re
from itertools import pairwise
from math import cos, dist, hypot, pi, sin
from pathlib import Path

STONE, RACK, GATE = (1, 2.6), (2, -1), (-3, 0)  # in lengths of a hundred metres from the post
assert hypot(*STONE) < 3 and round(100*(3-hypot(*STONE))) == 21  # twenty-one metres to the fence
assert 23+17 == 40 and 17*60 == 1020

# the way of the mule: from the rack to the middle of the gap and then to the gate
over = (1, 2.7)
assert STONE[1] < over[1] < (9-1)**.5
assert round(100*dist(RACK, GATE)) == 510
assert round((100*dist(RACK, over)+100*dist(over, GATE))/10) == 87  # about 870 metres


def wet(x, y):
    """The water lies on the line x = 1, from the southern fence up to the stone."""
    return abs(x-1) < .02 and y <= STONE[1]


def walk(*places, n=4000):
    return [(a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n) for a, b in pairwise(places) for k in range(n+1)]


assert not any(wet(*p) for p in walk(RACK, over, GATE)) and all(hypot(*p) <= 3 for p in walk(RACK, over, GATE))
assert any(wet(*p) for p in walk(RACK, GATE))
start = (1, -.8)  # here the row crosses the ditch
assert dist(start, (1, 1.2)) == 2 and wet(1, 1.2)  # after two hundred steps there is still water

# the stream, in litres a second: at the stone, and lower down where it is wide
assert round(.8*.2*.5*1000) == 80 and round(4*.1*.2*1000) == 80

# puzzle 2: x*x-y*y is positive in the east and in the west, and negative in the north and in the south
q = {name: x*x-y*y for name, (x, y) in {'east': (1, 0), 'west': (-1, 0), 'north': (0, 1), 'south': (0, -1)}.items()}
assert q['east'] > 0 and q['west'] > 0 and q['north'] < 0 and q['south'] < 0


# puzzle 3: what Alice reads minus what Oliver reads changes its sign after half a round
def temp(a):
    return 3+2*cos(a-.7)+.8*sin(2*a)+.5*cos(3*a+1)


gap = [temp(a)-temp(a+pi) for a in (k*pi/1000 for k in range(1001))]
assert abs(gap[0]+gap[-1]) < 1e-9 and any(a*b <= 0 for a, b in pairwise(gap))

# the cards
assert round(124*1.609344**2, -1) == 320

# the play: the first and the third meadow have a way from M to G, the second one has none
maps = [m.split() for m in re.findall(r"'([MG.#~ ]{40,})'", Path(__file__).with_name('play.js').read_text())]
assert len(maps) == 3 and all(len(r) == 11 for m in maps for r in m) and all(len(m) == 7 for m in maps)


def way(m):
    find = {c: (i, j) for j, r in enumerate(m) for i, c in enumerate(r)}
    steps, todo = {find['M']: 0}, [find['M']]
    for i, j in todo:
        for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= a < 11 and 0 <= b < 7 and m[b][a] != '#' and (a, b) not in steps:
                steps[a, b] = steps[i, j]+1
                todo.append((a, b))
    return steps.get(find['G'])


assert [way(m) for m in maps] == [15, None, 20], [way(m) for m in maps]
print('N2 2.6: all numbers are right')
