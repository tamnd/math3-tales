"""The dial of the dance school: n stones in a circle, 0 at the top, clockwise. Each figs.py of the chapter draws with it.

    Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']
    d = Dial(s, 180, 180, 130, 13)
    d.stones()
    d.way([1, 5, 12, 8, 1], ORANGE)
"""
from math import cos, hypot, pi, sin

from kit import cat
from sheet import BLUE, GREY, INK, PALE

LENNADOM = ('nell', dict(h=152, coat='#8a2f4a', hair='#2b2b2b'))  # for kit.person: tall and straight


class Dial:
    def __init__(self, s, x, y, r, n, size=15):
        self.s, self.x, self.y, self.r, self.n, self.size = s, x, y, r, n, size

    def at(self, k, r=None):
        """The middle of place k, or the point in the same direction at the distance r."""
        r = self.r if r is None else r
        a = 2 * pi * (k % self.n) / self.n
        return self.x + r * sin(a), self.y - r * cos(a)

    def stones(self, paint=None, names=None, sleeper=True, face=16):
        """paint: {place: colour} for full stones. The cat sleeps on 0 if there is a sleeper."""
        s, paint = self.s, paint or {}
        s.ring(self.x, self.y, self.r, colour=PALE, width=2, dash='')
        for k in range(self.n):
            x, y = self.at(k)
            colour = paint.get(k)
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{self.size}" fill="{colour or "#fff"}" stroke="{colour or GREY}" stroke-width="1.8"/>')
            s.text(x, y + face * .36, names[k] if names else k, '#fff' if colour in (BLUE, INK, '#d9730d') else INK, size=face, bold=True)
        if sleeper:
            x, y = self.at(0)
            s.add(cat(x, y - self.size + 1, .5))

    def step(self, a, b, colour=BLUE, width=2.5, dash='', gap=3):
        """An arrow from stone a to stone b that stops at the rims."""
        (x1, y1), (x2, y2) = self.at(a), self.at(b)
        if a % self.n == b % self.n:
            x, y = self.at(a, self.r - self.size - 12)
            return self.s.ring(x, y, 10, colour=colour, width=width, dash='')
        long = hypot(x2 - x1, y2 - y1)
        c, d, k = (x2 - x1) / long, (y2 - y1) / long, self.size + gap
        return self.s.arrow(x1 + k * c, y1 + k * d, x2 - k * c, y2 - k * d, colour, width, dash)

    def way(self, places, colour=BLUE, width=2.5, dash=''):
        for a, b in zip(places, places[1:], strict=False):
            self.step(a, b, colour, width, dash)
