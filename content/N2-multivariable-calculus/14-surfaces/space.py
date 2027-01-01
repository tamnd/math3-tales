"""Cloth in space for the pictures of this chapter: one view, small patches from the back to the front, and a shade that follows the lean of each patch.

The first number is east, the second north, the third up. The eye stands in the south, turned by `turn` degrees to the east, and looks down by `down` degrees.
"""
from math import cos, hypot, radians, sin

from sheet import INK


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q, strict=True))


def add(p, q, c=1.0):
    return tuple(a + c * b for a, b in zip(p, q, strict=True))


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def steps(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def mix(colour, white):
    """The colour with a share of white between 0 and 1."""
    parts = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(c + (255 - c) * min(max(white, 0), 1)):02x}' for c in parts)


def small(sheet, x, y, letter, index, size=17, colour=INK):
    """A bold letter with a small one below it, such as the velocity r_u."""
    sheet.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="middle" font-size="{size}" font-weight="600">{letter}'
              f'<tspan dy="5" font-size="{size - 4}" font-style="italic">{index}</tspan></text>')


class Space:
    def __init__(self, sheet, x0, y0, unit, turn=28, down=24):
        self.s, self.x0, self.y0, self.unit = sheet, x0, y0, unit
        a, b = radians(turn), radians(down)
        self.right = (cos(a), sin(a), 0)
        self.up = (-sin(a) * sin(b), cos(a) * sin(b), cos(b))
        self.eye = (sin(a) * cos(b), -cos(a) * cos(b), sin(b))

    def __call__(self, x, y, z):
        q = (x, y, z)
        return self.x0 + self.unit * dot(q, self.right), self.y0 - self.unit * dot(q, self.up)

    def line(self, p, q, colour=INK, width=2, dash=''):
        self.s.line(*self(*p), *self(*q), colour, width, dash)

    def arrow(self, p, q, colour=INK, width=3, head=12):
        self.s.arrow(*self(*p), *self(*q), colour, width, head=head)

    def curve(self, points, colour=INK, width=2):
        self.s.poly([self(*p) for p in points], stroke=colour, width=width, closed=False)

    def dot(self, p, colour=INK, r=5):
        self.s.dot(*self(*p), colour, r)

    def text(self, p, words, dx=0, dy=0, **more):
        x, y = self(*p)
        self.s.text(x + dx, y + dy, words, **more)

    def axes(self, lengths, names=('', '', ''), colour='#8a8a8a'):
        """Three arrows from the origin. The names stand beside the tips."""
        for i, (length, name) in enumerate(zip(lengths, names, strict=True)):
            tip = tuple(length if i == j else 0 for j in range(3))
            self.arrow((0, 0, 0), tip, colour, 1.8, head=9)
            x, y = self(*tip)
            self.s.text(x + (0 if i == 2 else 8), y - 8 if i == 2 else y + (14 if i == 0 else 0), name, at='middle' if i == 2 else 'start', size=15)

    def faces(self, faces, colour, edge=INK, width=.7, opacity=1, shade=.55):
        """Flat pieces, each a list of points in space, from the back to the front. A piece that looks at the eye is light."""
        def far(points):
            return sum(dot(p, self.eye) for p in points) / len(points)
        for points in sorted(faces, key=far):
            n = cross(sub(points[1], points[0]), sub(points[-1], points[0]))
            size = hypot(*n)
            if size < 1e-9:
                n = cross(sub(points[2], points[1]), sub(points[-1], points[1]))
                size = hypot(*n) or 1
            light = abs(dot(n, self.eye)) / size
            self.s.poly([tuple(round(c, 1) for c in self(*p)) for p in points], mix(colour, .25 + shade * light), edge, width, opacity)

    def cloth(self, rule, us, vs, colour, **more):
        """The cloth of a rule (u, v) -> place, cut along the threads us and vs."""
        self.faces(patches(rule, us, vs), colour, **more)


def patches(rule, us, vs):
    return [[rule(a, c), rule(b, c), rule(b, d), rule(a, d)] for a, b in zip(us, us[1:], strict=False) for c, d in zip(vs, vs[1:], strict=False)]
