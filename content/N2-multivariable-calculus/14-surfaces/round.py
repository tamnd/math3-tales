"""The round tent of this chapter in space: height 4.5 - (x² + y²)/2 over the grass, edge at the distance 3 from the mast."""
from math import atan2, cos, hypot, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE
from space import Space, steps

LINEN = '#cfc3a5'


def tent(u, v):
    return u, v, 4.5 - (u * u + v * v) / 2


def cap(r, t):
    return tent(r * cos(t), r * sin(t))


class RoundTent(Space):
    """East comes towards the eye and a little to the left, north goes to the right, so the place (2, 2) is in front."""

    def __init__(self, sheet, x0, y0, unit, turn=112, down=24):
        super().__init__(sheet, x0, y0, unit, turn, down)

    def seen(self, u, v):
        return u * self.eye[0] + v * self.eye[1] + self.eye[2] > 0

    def skin(self, colour=LINEN, rings=7, rays=32, **more):
        self.faces([[cap(a, c), cap(b, c), cap(b, d), cap(a, d)] for a, b in zip(steps(0, 3, rings), steps(0, 3, rings)[1:], strict=False)
                    for c, d in zip(steps(0, 2 * pi, rays), steps(0, 2 * pi, rays)[1:], strict=False)], colour, **({'edge': 'none', 'width': 0} | more))

    def outline(self):
        """The near part of the edge on the grass and the line where the cloth turns away from the eye."""
        ex, ey, ez = self.eye
        flat = hypot(ex, ey)
        far = ez / flat                       # the cloth is seen where the step towards the eye is more than -far
        half = sqrt(max(9 - far * far, 0))
        ends = [(-far * ex / flat + s * -ey / flat, -far * ey / flat + s * ex / flat) for s in steps(-half, half, 40)]
        self.curve([tent(*q) for q in ends], INK, 2)
        a, b = atan2(ends[0][1], ends[0][0]), atan2(ends[-1][1], ends[-1][0])
        while b < a:
            b += 2 * pi
        self.curve([cap(3, t) for t in steps(a, b, 50)], INK, 2)

    def rim(self):
        """The whole edge on the grass, as a thin line."""
        self.curve([cap(3, t) for t in steps(0, 2 * pi, 70)], GREY, 1.3)

    def on(self, rule, a, b, colour, width=2, n=80):
        """A curve on the cloth, s -> (u, v), and only the parts that one sees."""
        part = []
        for s in steps(a, b, n):
            q = rule(s)
            if self.seen(*q):
                part.append(tent(*q))
            if (not self.seen(*q) or s == steps(a, b, n)[-1]) and part:
                if len(part) > 1:
                    self.curve(part, colour, width)
                part = []

    def threads(self, ks=range(-2, 3), width=1.6):
        """Blue: u is the same. Orange: v is the same."""
        for k in ks:
            half = sqrt(9 - k * k)
            self.on(lambda s, k=k: (k, s), -half, half, BLUE, width)
            self.on(lambda s, k=k: (s, k), -half, half, ORANGE, width)
