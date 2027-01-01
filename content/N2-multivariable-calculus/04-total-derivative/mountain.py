"""What the tales of this chapter share: the map of the hut, a way to draw a hill in space, and contour lines that are calculated.

x counts the kilometres to the east, y those to the north, and the height is in metres. Up is orange and down is blue in the whole chapter.
"""
from math import cos, hypot, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE

SNOW, STONE, WOOD, LIGHT = '#eef3f7', '#d9dde0', '#c99b62', '#dfe9f2'


def p(t):
    return 3 * t - t ** 3


def height(x, y):
    """The height in metres at x kilometres east and y kilometres north of the hut."""
    return 1200 + 100 * (p(x) + p(y))


def arrow(x, y):
    """The slopes to the east and to the north, in metres for a kilometre."""
    return 300 * (1 - x * x), 300 * (1 - y * y)


def ratio(rise, h, k):
    """A gap divided by the distance that one has gone."""
    return abs(rise) / hypot(float(h), float(k))


# ---- contour lines
def contour(f, level, xs, ys, n=120):
    """The places with f = level in a rectangle, as a list of lines. Each cell of the net is cut in two triangles."""
    (a, b), (c, d) = xs, ys
    # the small shift keeps the corners of the net off the line
    gx = [a + (b - a) * i / n for i in range(n + 1)]
    gy = [c + (d - c) * j / n for j in range(n + 1)]
    v = [[f(x, y) - level or 1e-12 for y in gy] for x in gx]
    pieces = {}

    def cut(one, two):
        (i, j), (k, m) = sorted((one, two))
        s = v[i][j] / (v[i][j] - v[k][m])
        return (one, two) if one < two else (two, one), (gx[i] + s * (gx[k] - gx[i]), gy[j] + s * (gy[m] - gy[j]))

    places = {}
    for i in range(n):
        for j in range(n):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i, j + 1), (i + 1, j + 1))):
                ends = [cut(s, t) for s, t in zip(tri, tri[1:] + tri[:1], strict=True) if (v[s[0]][s[1]] > 0) != (v[t[0]][t[1]] > 0)]
                if len(ends) == 2:
                    for (key, place), (other, _) in (ends, ends[::-1]):
                        places[key] = place
                        pieces.setdefault(key, []).append(other)
    lines, left = [], set(pieces)
    for start in sorted(pieces, key=lambda k: len(pieces[k])):
        if start not in left:
            continue
        line, here = [start], start
        left.discard(start)
        while True:
            there = [k for k in pieces[here] if k in left]
            if not there:
                break
            here = there[0]
            left.discard(here)
            line.append(here)
        if len(pieces[start]) == 2 and start in pieces[here] and len(line) > 2:
            line.append(start)
        lines.append([places[k] for k in line])
    return lines


def thin(line, keep=3):
    """Every third point of a line, with both ends."""
    return line[:-1:keep] + line[-1:]


# ---- the map
class Map:
    """A flat map. at(x, y) is the place on the sheet. Both axes have the same scale."""

    def __init__(self, s, x0, y0, unit, xs=(-2, 2), ys=(-2, 2), fill=SNOW):
        self.s, self.x0, self.y0, self.u, self.xs, self.ys = s, x0, y0, unit, xs, ys
        x, y = self.at(xs[0], ys[1])
        s.rect(x, y, (xs[1] - xs[0]) * unit, (ys[1] - ys[0]) * unit, fill, GREY, 1)

    def at(self, x, y):
        return self.x0 + float(x) * self.u, self.y0 - float(y) * self.u

    def contours(self, f, levels, colour='#8fa3b5', width=1.5, n=72, bold=()):
        for level in levels:
            for line in contour(f, level, self.xs, self.ys, n):
                strong = level in bold
                self.s.curve([self.at(*q) for q in thin(line)], INK if strong else colour, 2.2 if strong else width)

    def middle(self, colour=INK, width=2.2):
        """The line of 1200 metres on the whole map of the hut: the line x + y = 0 and the ring x^2 - xy + y^2 = 3."""
        self.line((-2, 2), (2, -2), colour, width)
        self.s.curve([self.at(sqrt(3) * c + d, sqrt(3) * c - d) for c, d in ring(90)], colour, width)

    def line(self, a, b, colour=INK, width=2, dash=''):
        self.s.line(*self.at(*a), *self.at(*b), colour, width, dash)

    def arrow(self, a, b, colour=ORANGE, width=3, head=11, dash=''):
        self.s.arrow(*self.at(*a), *self.at(*b), colour, width, dash, head)

    def dot(self, x, y, colour=INK, r=5, label=None):
        self.s.dot(*self.at(x, y), colour, r, label)

    def text(self, x, y, words, dx=0, dy=0, **how):
        a, b = self.at(x, y)
        self.s.text(a + dx, b + dy, words, **how)

    def numbers(self, xs, ys, num=str, size=14):
        """Numbers below and at the left side of the map."""
        for i in xs:
            a, b = self.at(i, self.ys[0])
            self.s.text(a, b + 18, num(i), GREY, size=size)
        for j in ys:
            a, b = self.at(self.xs[0], j)
            self.s.text(a - 7, b + 5, num(j), GREY, at='end', size=size)


# ---- the hill in space
class Space:
    """A view from above. turn is the angle of the picture about the upright axis, and lean says how high the eye stands."""

    def __init__(self, s, x0, y0, unit, high, turn=-28, lean=32):
        self.s, self.x0, self.y0, self.u, self.v = s, x0, y0, unit, high
        self.c, self.d, self.e, self.g = cos(radians(turn)), sin(radians(turn)), sin(radians(lean)), cos(radians(lean))

    def at(self, x, y, z=0):
        x, y = float(x), float(y)
        return self.x0 + self.u * (self.c * x - self.d * y), self.y0 - self.u * self.e * (self.d * x + self.c * y) - self.v * self.g * float(z)

    def near(self, x, y):
        """A large number is far from the eye."""
        return self.d * x + self.c * y

    def hill(self, f, xs, ys, n=20, low='#a9c4dc', high='#f3d9bd', zs=None, edge='#ffffff'):
        """The hill as small pieces, from the back to the front. Low places are blue and high places are sand."""
        (a, b), (c, d) = xs, ys
        gx, gy = [a + (b - a) * i / n for i in range(n + 1)], [c + (d - c) * j / n for j in range(n + 1)]
        v = [[float(f(x, y)) for y in gy] for x in gx]
        lo, hi = zs or (min(map(min, v)), max(map(max, v)))
        cells = []
        for i in range(n):
            for j in range(n):
                z = (v[i][j] + v[i + 1][j] + v[i][j + 1] + v[i + 1][j + 1]) / 4
                tone = mix(low, high, min(1, max(0, (z - lo) / ((hi - lo) or 1))))
                # light from the left: a piece that leans away from it is darker
                lean = (v[i + 1][j] - v[i][j]) / (gx[1] - gx[0]) * self.v / self.u
                tone = mix(tone, '#3f5566', min(.32, max(0, .1 - .16 * lean)))
                corner = [(gx[i], gy[j], v[i][j]), (gx[i + 1], gy[j], v[i + 1][j]), (gx[i + 1], gy[j + 1], v[i + 1][j + 1]), (gx[i], gy[j + 1], v[i][j + 1])]
                cells.append((self.near(gx[i] + gx[i + 1], gy[j] + gy[j + 1]), tone, corner))
        for _, tone, corner in sorted(cells, key=lambda q: -q[0]):
            at = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (self.at(*q) for q in corner))
            self.s.add(f'<polygon points="{at}" fill="{tone}" stroke="{edge}" stroke-width=".6" stroke-linejoin="round"/>')

    def wall(self, f, along, base, fill=STONE, n=40):
        """The cut face below the curve over the way from a to b, down to the height base."""
        (ax, ay), (bx, by) = along
        way = [(ax + (bx - ax) * i / n, ay + (by - ay) * i / n) for i in range(n + 1)]
        top = [self.at(x, y, f(x, y)) for x, y in way]
        self.s.poly([*top, self.at(bx, by, base), self.at(ax, ay, base)], fill, '#9aa4ac', 1)

    def curve(self, points, colour=INK, width=2.5):
        self.s.curve([self.at(*q) for q in points], colour, width)

    def line(self, a, b, colour=INK, width=2, dash=''):
        self.s.line(*self.at(*a), *self.at(*b), colour, width, dash)

    def arrow(self, a, b, colour=ORANGE, width=3, head=11):
        self.s.arrow(*self.at(*a), *self.at(*b), colour, width, head=head)

    def dot(self, x, y, z, colour=INK, r=5, label=None):
        self.s.dot(*self.at(x, y, z), colour, r, label)

    def text(self, q, words, dx=0, dy=0, **how):
        a, b = self.at(*q)
        self.s.text(a + dx, b + dy, words, **how)


def mix(one, two, t):
    a, b = (([int(c[i:i + 2], 16) for i in (1, 3, 5)]) for c in (one, two))
    return '#' + ''.join(f'{round(u + (v - u) * t):02x}' for u, v in zip(a, b, strict=True))


def hut(s, x, y, k=1.0, roof='#9c4a32'):
    """A small hut. (x, y) is the middle of its floor."""
    s.rect(x - 9 * k, y - 11 * k, 18 * k, 11 * k, '#f3e3c8', INK, 1.2)
    s.poly([(x - 13 * k, y - 10 * k), (x, y - 22 * k), (x + 13 * k, y - 10 * k)], roof, INK, 1.2)
    s.rect(x - 2.5 * k, y - 7 * k, 5 * k, 7 * k, '#7a4f2b')


def compass(s, x, y, letters, r=22):
    """A small rose: up is north, right is east."""
    s.arrow(x, y + r, x, y - r, GREY, 1.5, head=7)
    s.arrow(x - r, y, x + r, y, GREY, 1.5, head=7)
    s.text(x, y - r - 5, letters['N'], size=14, bold=True)
    s.text(x + r + 5, y + 5, letters['E'], at='start', size=14, bold=True)


def ring(n=72):
    return [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n + 1)]


if __name__ == '__main__':
    assert [height(x, y) for x, y in ((0, 0), (1, 1), (-1, -1), (1, -1), (1, 0), (0, 1))] == [1200, 1600, 800, 1200, 1400, 1400]
    for line in contour(height, 1400, (-2, 2), (-2, 2), 60):
        assert all(abs(height(x, y) - 1400) < 12 for x, y in line)
    assert all(abs(height(sqrt(3) * c + d, sqrt(3) * c - d) - 1200) < 1e-9 for c, d in ring())
    assert mix('#000000', '#ffffff', .5) == '#808080' and BLUE != ORANGE
