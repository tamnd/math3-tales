"""Drawing in space for the tales of the snow store: a room seen from the south-east, its snow, its boxes and its slices.

East goes to the lower right and north to the upper right, so the corner (0, 0) is at the left and the corner that is farthest
to the east and the north is at the right. All lengths along one axis keep their scale, and nothing gets smaller with the distance.
"""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE

SNOW, SIDE, EDGE = '#e4eef8', '#b9d0e8', '#7f9fc2'


def mix(a, b, t):
    """The colour that is t of the way from a to b."""
    p, q = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return '#' + ''.join(f'{round(u + (v - u) * t):02x}' for u, v in zip(p, q, strict=True))


class Room:
    """room(x, y, z) is the place on the sheet of a point in space. unit is the length of 1 along the floor and up the length of 1 in height."""

    def __init__(self, sheet, x0, y0, unit, up=None, tilt=28):
        self.s, self.x0, self.y0, self.u, self.v = sheet, x0, y0, unit, up or unit
        self.c, self.d = cos(radians(tilt)), sin(radians(tilt))

    def __call__(self, x, y, z=0):
        return float(self.x0 + (x + y) * self.u * self.c), float(self.y0 + (x - y) * self.u * self.d - z * self.v)

    def floor(self, x1, y1, nx=0, ny=0, colour=GREY, width=1.2, fill='none', opacity=1, x0=0, y0=0):
        s = self.s
        s.poly([self(x0, y0), self(x1, y0), self(x1, y1), self(x0, y1)], fill, colour, width, opacity)
        for i in range(1, nx):
            x = x0 + (x1 - x0) * i / nx
            s.line(*self(x, y0), *self(x, y1), colour, .8)
        for j in range(1, ny):
            y = y0 + (y1 - y0) * j / ny
            s.line(*self(x0, y), *self(x1, y), colour, .8)

    def names(self, x1, y1, east, north, size=15):
        """The words of the two directions, along the two near edges of the floor."""
        a, b = self(x1 / 2, 0), self(x1, y1 / 2)
        self.s.text(a[0] - 14, a[1] + 24, east, at='end' if size else 'middle', size=size)
        self.s.text(b[0] + 14, b[1] + 24, north, at='start', size=size)

    def box(self, x0, y0, x1, y1, z1, z0=0, colour=BLUE, strength=.35, edge=INK, width=1.1, opacity=1):
        """A box on the field from (x0, y0) to (x1, y1). One sees its top, its south side and its east side."""
        s = self.s
        faces = [([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], strength + .12),
                 ([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], strength + .28),
                 ([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], strength)]
        for points, t in faces:
            if z1 > z0 or points[0][2] == points[2][2]:
                s.poly([self(*p) for p in points], mix('#ffffff', colour, min(t, 1)), edge, width, opacity)

    def boxes(self, cells, **how):
        """cells is a list of (x0, y0, x1, y1, height). The far ones are drawn first."""
        for x0, y0, x1, y1, z in sorted(cells, key=lambda c: c[0] - c[1]):
            self.box(x0, y0, x1, y1, z, **how)

    def snow(self, f, x1, y1, n=20, x0=0, y0=0, inside=None, net=4, m=None):
        """The snow under the height f, with its top, its south side and its east side. net draws every n/net-th line of the top."""
        s, m = self.s, m or n
        dx, dy = (x1 - x0) / n, (y1 - y0) / m
        quads = []
        for i in range(n):
            for j in range(m):
                a, b, c, d = x0 + i * dx, y0 + j * dy, x0 + (i + 1) * dx, y0 + (j + 1) * dy
                if inside and not inside((a + c) / 2, (b + d) / 2):
                    continue
                slope = (f(c, (b + d) / 2) - f(a, (b + d) / 2)) / dx - (f((a + c) / 2, d) - f((a + c) / 2, b)) / dy
                shade = mix(SNOW, EDGE, min(.75, max(0, .22 + .16 * slope)))
                quads.append((a - b, [(a, b, f(a, b)), (c, b, f(c, b)), (c, d, f(c, d)), (a, d, f(a, d))], shade))
        for _, points, shade in sorted(quads, key=lambda q: q[0]):
            s.poly([self(*p) for p in points], shade, shade, .8)
        if inside:
            return
        xs, ys = [x0 + i * dx for i in range(n + 1)], [y0 + j * dy for j in range(m + 1)]
        s.poly([self(x0, y0), *(self(x, y0, f(x, y0)) for x in xs), self(x1, y0)], SIDE, EDGE, 1)
        s.poly([self(x1, y0), *(self(x1, y, f(x1, y)) for y in ys), self(x1, y1)], mix(SIDE, EDGE, .45), EDGE, 1)
        for k in range(net + 1):
            x, y = x0 + (x1 - x0) * k / net, y0 + (y1 - y0) * k / net
            s.curve([self(x, v, f(x, v)) for v in ys], EDGE, 1)
            s.curve([self(u, y, f(u, y)) for u in xs], EDGE, 1)

    def slice(self, points, colour=ORANGE, opacity=.75, width=1.8):
        """A flat piece in space through the given points."""
        self.s.poly([self(*p) for p in points], colour, INK, width, opacity)


class Map:
    """A flat map. map(x, y) is a place on the sheet, and both directions have the same scale."""

    def __init__(self, sheet, x0, y0, unit):
        self.s, self.x0, self.y0, self.u = sheet, x0, y0, unit

    def __call__(self, x, y):
        return float(self.x0 + x * self.u), float(self.y0 - y * self.u)

    def field(self, a, b, c, d, fill=BLUE, opacity=.2, stroke=None, width=1.2):
        x, y = self(a, d)
        self.s.rect(x, y, float((c - a) * self.u), float((d - b) * self.u), fill, stroke, width, opacity=opacity)

    def net(self, x1, y1, nx, ny, colour=GREY, width=1, x0=0, y0=0):
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            self.s.line(*self(x, y0), *self(x, y1), colour, width)
        for j in range(ny + 1):
            y = y0 + (y1 - y0) * j / ny
            self.s.line(*self(x0, y), *self(x1, y), colour, width)

    def marks(self, xs, ys, num, x0=0, y0=0, size=14):
        """The numbers along the lower and the left edge."""
        for x in xs:
            self.s.text(self(x, y0)[0], self(x, y0)[1] + 19, num(float(x)), GREY, size=size)
        for y in ys:
            self.s.text(self(x0, y)[0] - 8, self(x0, y)[1] + 5, num(float(y)), GREY, at='end', size=size)
