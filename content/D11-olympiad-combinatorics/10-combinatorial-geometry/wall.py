"""The wall with the seven nails of D11 Chapter 10, the test for left and right, and the drawing of a board with squares."""
from itertools import combinations

from sheet import GREY, INK, SAND

HADRISK = ('clara', dict(coat='#3f6f63', hair='#b9b2a6'))
LOOP = '#b5452c'     # the string
IRON = '#9a4a2f'     # iron nails are squares, and they rust
COPPER = '#1f7a70'   # copper nails are circles, and they go green
SIDE = dict(A=(-20, 6), B=(0, 26), C=(20, 6), D=(16, -12), E=(-16, -12), F=(0, -16), G=(0, -16))

# place of each nail on the squared wall: squares from the left, squares from the bottom
WALL = dict(A=(0, 1), B=(3, 0), C=(9, 1), D=(7, 6), E=(2, 5), F=(4, 3), G=(7, 3))


def turn(p, q, r):
    """More than 0 if r lies left of the line from p to q, less than 0 if it lies right, 0 if it lies on it. No length, no angle."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def general(points):
    """No three points in one line."""
    return all(turn(*t) for t in combinations(points, 3))


def hull(points):
    """The corners of the tight string, against the clock, from the lowest of the points farthest to the left."""
    points = sorted(points)
    way = [points[0]]
    while True:
        here = way[-1]
        step = next(p for p in points if p != here and all(turn(here, p, o) > 0 for o in points if o not in (here, p)))
        if step == way[0]:
            return way
        way.append(step)


class Wall:
    """A squared board on a sheet. (x0, y0) is the place of the corner with the numbers 0 and 0."""

    def __init__(self, s, x0, y0, unit, grid=True, places=WALL, cols=9, rows=6):
        self.s, self.x0, self.y0, self.u, self.places = s, x0, y0, unit, places
        if grid:
            s.rect(x0 - .7 * unit, y0 - (rows + .7) * unit, (cols + 1.4) * unit, (rows + 1.4) * unit, SAND, GREY, 1.2, r=4)
            for i in range(cols + 1):
                s.line(x0 + i * unit, y0 - (rows + .5) * unit, x0 + i * unit, y0 + .5 * unit, '#dcd5c4', 1)
            for j in range(rows + 1):
                s.line(x0 - .5 * unit, y0 - j * unit, x0 + (cols + .5) * unit, y0 - j * unit, '#dcd5c4', 1)

    def __call__(self, p):
        x, y = self.places[p] if isinstance(p, str) else p
        return self.x0 + x * self.u, self.y0 - y * self.u

    def nails(self, names='ABCDEFG', colour=INK, r=6, shift=None, iron='', size=17):
        """Black nails, or with iron names: rusty squares for these, green circles for the others."""
        for n in names:
            x, y = self(n)
            c = colour if not iron else IRON if n in iron else COPPER
            if n in iron:
                self.s.rect(x - r, y - r, 2 * r, 2 * r, c, INK, 1)
            else:
                self.s.dot(x, y, c, r)
            dx, dy = (shift or {}).get(n, SIDE.get(n, (0, -16)))
            self.s.text(x + dx, y + dy, n, INK if iron else colour, size=size, bold=True)

    def loop(self, names, colour=LOOP, width=3.5, fill='none', opacity=1):
        self.s.poly([self(n) for n in names], fill=fill, stroke=colour, width=width, opacity=opacity)

    def through(self, p, q, colour=INK, width=3, dash='', box=(-.7, 9.7, -.7, 6.7), shift=0):
        """The whole straight line through p and q, from edge to edge of the board, moved by shift to its left (in squares)."""
        (x1, y1), (x2, y2) = (self.places[n] if isinstance(n, str) else n for n in (p, q))
        dx, dy = x2 - x1, y2 - y1
        long = (dx * dx + dy * dy) ** .5
        x1, y1 = x1 - shift * dy / long, y1 + shift * dx / long
        low, high = -99, 99
        for a, d, lo, hi in ((x1, dx, box[0], box[1]), (y1, dy, box[2], box[3])):
            if d:
                u, v = sorted(((lo - a) / d, (hi - a) / d))
                low, high = max(low, u), min(high, v)
        ends = (x1 + low * dx, y1 + low * dy), (x1 + high * dx, y1 + high * dy)
        self.s.line(*self(ends[0]), *self(ends[1]), colour, width, dash)
        return ends
