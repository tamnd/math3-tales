"""What the tales of this chapter share: the river of March with its two books, and the pieces from which their pictures are made.

Time is in days after the first midnight of March. The flow is in million cubic metres a day, the amount in million cubic metres.
How Fast is blue and How Much is orange in every picture of the chapter.
"""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND

SOFT = '#555'


def flow(t):
    """The book How Fast: four warm days, four cold days, and one day on which the water comes back."""
    t = F(t)
    return 1 + t / 2 if t <= 4 else 3 - (t - 4) / 2 if t < 8 else F(-1)


def amount(x):
    """The book How Much: the water that has gone by from day 0 to day x."""
    x = F(x)
    if x <= 4:
        return x + x * x / 4
    if x <= 8:
        return 8 + 3 * (x - 4) - (x - 4) ** 2 / 4
    return 16 - (x - 8)


def area(f, a, b, n=2000):
    """The sum of n strips with the height in the middle. It is exact for a straight line."""
    h = (b - a) / n
    return sum(f(a + (k + .5) * h) for k in range(n)) * h


# ---- pictures
def span(a, b, n=80):
    """n + 1 places from a to b."""
    return [a + (b - a) * k / n for k in range(n + 1)]


class Graph:
    """Two axes with their numbers and names. at(x, y) is the place on the sheet."""

    def __init__(self, s, x0, y0, ux, uy, xs, ys, names, num, marks_x=(), marks_y=(), grid=True):
        self.s, self.x0, self.y0, self.ux, self.uy = s, x0, y0, ux, uy
        (a, b), (c, d) = xs, ys
        for y in marks_y:
            if grid and y:
                s.line(*self.at(a, y), *self.at(b, y), PALE, 1)
            s.text(self.at(a, y)[0] - 10, self.at(0, y)[1] + 5, num(float(y)), SOFT, at='end', size=14)
        for x in marks_x:
            s.line(*self.at(x, 0), self.at(x, 0)[0], y0 + 5, GREY, 1.2)
            s.text(self.at(x, 0)[0], self.at(x, min(c, 0))[1] + 21, num(float(x)), SOFT, size=14)
        s.arrow(self.at(a, 0)[0], y0, self.at(b, 0)[0] + 20, y0, GREY, 1.5, head=8)
        s.arrow(self.at(a, 0)[0], self.at(a, c)[1], self.at(a, 0)[0], self.at(a, d)[1] - 16, GREY, 1.5, head=8)
        s.text(self.at(b, 0)[0] + 20, y0 - 9, names[0], at='end', size=15)
        s.text(self.at(a, 0)[0] + 10, self.at(a, d)[1] - 8, names[1], at='start', size=15)

    def at(self, x, y):
        return self.x0 + float(x) * self.ux, self.y0 - float(y) * self.uy

    def curve(self, f, a, b, colour=BLUE, width=3.2, n=80):
        self.s.curve([self.at(x, f(x)) for x in span(a, b, n)], colour, width)

    def land(self, f, a, b, colour=BLUE, opacity=.2, n=60):
        """The land between the axis and the curve."""
        self.s.poly([self.at(a, 0)] + [self.at(x, f(x)) for x in span(a, b, n)] + [self.at(b, 0)], fill=colour, opacity=opacity)

    def dot(self, x, y, colour=ORANGE, r=6):
        self.s.dot(*self.at(x, y), colour, r)

    def ring(self, x, y, colour=BLUE):
        self.s.add(f'<circle cx="{self.at(x, y)[0]:.1f}" cy="{self.at(x, y)[1]:.1f}" r="5" fill="#fff" stroke="{colour}" stroke-width="2.4"/>')


def forked(s, boxes, arrows, w=204, h=66):
    """The map of a tale whose ideas fork. boxes has (x of the middle, y of the top, title, line). arrows has (from, to), and it goes from the side that is nearer."""
    for x, y, title, line in boxes:
        s.rect(x - w / 2, y, w, h, SAND, INK, r=9)
        s.text(x, y + 28, title, bold=True)
        s.text(x, y + 50, line, size=14)
    for a, b in arrows:
        (x1, y1), (x2, y2) = boxes[a][:2], boxes[b][:2]
        if abs(y1 - y2) < 10:
            d = 1 if x2 > x1 else -1
            s.arrow(x1 + d * (w / 2 + 4), y1 + h / 2, x2 - d * (w / 2 + 4), y2 + h / 2, INK, 2)
        else:
            shift = max(-60, min(60, (x2 - x1) * .3))
            s.arrow(x1 + shift, y1 + h + 4, x2 - shift, y2 - 4, INK, 2)
