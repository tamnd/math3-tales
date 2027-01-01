"""Maps and space pictures for N2 Chapter 7. Each line and each patch is calculated from a height function f(x, y).

Blue is low and orange is high, on the map and in space. The other tales of the chapter load this file with runpy.
"""
from math import cos, hypot, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE

LOW, MID, HIGH = (42, 111, 187), (245, 241, 232), (217, 115, 13)


def tone(t, soft=.6):
    """The colour of a height: t = 0 is the lowest and t = 1 the highest. soft = 0 gives the full colours."""
    t = min(max(t, 0), 1)
    a, b, k = (LOW, MID, 2 * t) if t < .5 else (MID, HIGH, 2 * t - 1)
    c = [u + (v - u) * k for u, v in zip(a, b, strict=True)]
    return '#' + ''.join(f'{round(v + (255 - v) * soft * abs(2 * t - 1) * .5):02x}' for v in c)


def contour(f, level, box, n=80):
    """The places of the box (a, b, c, d) with f = level, as chains of points. Marching squares, with a straight line in each small triangle."""
    a, b, c, d = box
    xs, ys = [a + (b - a) * i / n for i in range(n + 1)], [c + (d - c) * j / n for j in range(n + 1)]
    v = [[f(x, y) - level or 1e-12 for y in ys] for x in xs]
    ends = {}

    def cut(p, q):
        (i, j), (k, m) = sorted((p, q))
        u, w = v[i][j], v[k][m]
        t = u / (u - w)
        return (i, j, k, m), (xs[i] + t * (xs[k] - xs[i]), ys[j] + t * (ys[m] - ys[j]))
    at = {}
    for i in range(n):
        for j in range(n):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i, j + 1), (i + 1, j + 1))):
                hit = [cut(p, q) for p, q in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[0], tri[2])) if v[p[0]][p[1]] * v[q[0]][q[1]] < 0]
                if len(hit) == 2:
                    (k1, p1), (k2, p2) = hit
                    at[k1], at[k2] = p1, p2
                    ends.setdefault(k1, []).append(k2)
                    ends.setdefault(k2, []).append(k1)
    chains = []
    while ends:
        start = next((k for k in ends if len(ends[k]) == 1), next(iter(ends)))
        chain = [start]
        while ends.get(chain[-1]):
            k = chain[-1]
            m = ends[k].pop()
            ends[m].remove(k)
            if not ends[k]:
                del ends[k]
            chain.append(m)
        for k in chain:
            if k in ends and not ends[k]:
                del ends[k]
        chains.append([at[k] for k in chain])
    return chains


def lines(s, f, levels, p, box, low, high, n=80, width=1.8, colour=None):
    """Draw contour lines on the plane p."""
    for level in levels:
        for chain in contour(f, level, box, n):
            s.curve([p(*q) for q in chain[::2] + chain[-1:]], colour or tone((level - low) / (high - low), 0), width)


class Space:
    """A view from the south and from above. space(x, y, z) is a place on the sheet. East is to the right and north goes away from us."""

    def __init__(self, cx, cy, unit, up, turn=-24, tilt=32):
        a, e = radians(turn), radians(tilt)
        self.cx, self.cy, self.u, self.up = cx, cy, unit, up
        self.ca, self.sa, self.se, self.ce = cos(a), sin(a), sin(e), cos(e)

    def depth(self, x, y):
        return x * self.sa + y * self.ca

    def __call__(self, x, y, z=0):
        return (self.cx + self.u * (x * self.ca - y * self.sa), self.cy - self.u * self.se * self.depth(x, y) - self.up * self.ce * z)

    def surface(self, s, f, box, n=20, low=0, high=1, keep=None, edge='#9a958a'):
        """Patches from the far ones to the near ones, so the near ground hides the far ground. keep(x, y) says which patches are drawn."""
        a, b, c, d = box
        xs, ys = [a + (b - a) * i / n for i in range(n + 1)], [c + (d - c) * j / n for j in range(n + 1)]
        todo = []
        for i in range(n):
            for j in range(n):
                mx, my = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
                if keep is None or keep(mx, my):
                    todo.append((-self.depth(mx, my), i, j, mx, my))
        for _, i, j, mx, my in sorted(todo):
            corners = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            s.poly([self(x, y, f(x, y)) for x, y in corners], tone((f(mx, my) - low) / (high - low)), edge, .6)

    def path(self, s, f, points, colour, width=3):
        s.curve([self(x, y, f(x, y)) for x, y in points], colour, width)


def dish(s, f, cx, cy, unit, up, low, high, size=1, turn=-28, tilt=30, n=18, rings=6, bare=0):
    """The ground over a disc, in patches along circles and spokes. The first rings, as many as bare says, get no lines."""
    sp = Space(cx, cy, unit, up, turn, tilt)
    todo = []
    for i in range(rings):
        for j in range(2 * n):
            r, u = [size * (i + k) / rings for k in (0, 1)], [pi * (j + k) / n for k in (0, 1)]
            m = ((r[0] + r[1]) / 2, (u[0] + u[1]) / 2)
            todo.append((-sp.depth(m[0] * cos(m[1]), m[0] * sin(m[1])), m, i < bare, [(r[0], u[0]), (r[1], u[0]), (r[1], u[1]), (r[0], u[1])]))
    for _, (r, u), plain, ring in sorted(todo):
        colour = tone((f(r * cos(u), r * sin(u)) - low) / (high - low))
        s.poly([sp(a * cos(b), a * sin(b), f(a * cos(b), a * sin(b))) for a, b in ring], colour, colour if plain else '#9a958a', .6)
    return sp


def disc(s, f, cx, cy, radius, size, levels, zero, nought=INK):
    """A round map with contour lines: orange above the height zero and blue below it. nought is the colour of the lines at the height zero."""
    for level in levels:
        for chain in contour(f, level + 1e-9, (-size, size, -size, size), 80):
            piece = []
            for q in [*chain[::2], chain[-1], None]:
                if q and hypot(*q) <= size:
                    piece.append((cx + q[0] * radius / size, cy - q[1] * radius / size))
                elif piece:
                    if len(piece) > 1:
                        s.curve(piece, nought if level == zero else ORANGE if level > zero else BLUE, 1.8)
                    piece = []
    s.ring(cx, cy, radius, colour=GREY, dash='')
    s.dot(cx, cy, INK, 4)
