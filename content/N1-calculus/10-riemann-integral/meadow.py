"""What the tales of this chapter share: the meadow with its numbers, and the pieces from which their pictures are made.

The road is the axis x, in metres from the gate. The depth is the way from the road to the river at a right angle, in metres.
Boards from inside are orange, and sheets from outside are blue with a broken line, in every picture of the chapter.
"""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, SAND

GRASS, WATER, DARK, RUST = '#dbe7c6', '#c9dff0', '#1f4e79', '#a85000'
TENS = [10 * k for k in range(11)]


def depth(x):
    """The depth of the meadow, x metres from the gate."""
    return 20 + F(x) ** 2 / 100


def garden(x):
    """The depth of the garden on the other side of the road, from 0 to 60 metres."""
    return F(x) * (60 - F(x)) / 100


def equal(n, a=0, b=100):
    """The posts of n equal strips from a to b."""
    return [F(a) + F(b - a) * k / n for k in range(n + 1)]


def inside(posts, f=depth):
    """The sum of the boards when the depth only grows from left to right."""
    return sum(f(a) * (b - a) for a, b in zip(posts, posts[1:], strict=False))


def outside(posts, f=depth):
    """The sum of the sheets when the depth only grows from left to right."""
    return sum(f(b) * (b - a) for a, b in zip(posts, posts[1:], strict=False))


def whole(a, b):
    """The area of the meadow from a to b: a strip of 20 metres and the crooked corner."""
    return 20 * (F(b) - a) + (F(b) ** 3 - F(a) ** 3) / 300


def big(value, lang, digits=None):
    """A number from ten thousand up with its mark for the thousands, and a decimal comma in Vietnamese."""
    s = f'{float(value):.{digits}f}' if digits is not None else f'{float(value):.4f}'.rstrip('0').rstrip('.')
    head, _, tail = s.partition('.')
    sign, head = ('\u2212', head[1:]) if head.startswith('-') else ('', head)
    if len(head) > 4:
        head = f'{int(head):,}'.replace(',', '\u2009' if lang == 'vi' else ',')
    return sign + head + ((',' if lang == 'vi' else '.') + tail if tail else '')


# ---- pictures
class Field:
    """A piece of land over the road. at(x, y) is the place on the sheet of the point x metres along the road and y metres deep."""

    def __init__(self, s, x0, y0, sx, sy, f=depth, a=0, b=100, top=None, river=True, colour=GRASS):
        self.s, self.x0, self.y0, self.sx, self.sy, self.f, self.a, self.b = s, x0, y0, sx, sy, f, a, b
        shore = self.shore()
        if river and top is not None:
            s.poly([self.at(a, top), *shore, self.at(b, top)], fill=WATER)
        s.poly([self.at(a, 0), *shore, self.at(b, 0)], fill=colour)

    def at(self, x, y):
        return self.x0 + float(x - self.a) * self.sx, self.y0 - float(y) * self.sy

    def shore(self, a=None, b=None, n=120):
        a, b = self.a if a is None else a, self.b if b is None else b
        return [self.at(x, self.f(x)) for x in (a + F(b - a) * k / n for k in range(n + 1))]

    def edge(self, colour=DARK, width=3):
        self.s.curve(self.shore(), colour, width)

    def road(self, width=4):
        self.s.line(*self.at(self.a, 0), *self.at(self.b, 0), INK, width)

    def marks(self, posts, names=None, size=15, dy=22, colour=INK):
        for i, x in enumerate(posts):
            px, py = self.at(x, 0)
            self.s.line(px, py - 4, px, py + 6, INK, 2)
            self.s.text(px, py + dy, names[i] if names else x, colour, size=size)

    def box(self, a, b, y, kind):
        """One board or one sheet from the road to the depth y."""
        x, top = self.at(a, y)
        w, h = float(b - a) * self.sx, float(y) * self.sy
        if kind == 'board':
            self.s.rect(x, top, w, h, ORANGE, RUST, 1.5, opacity=.42)
        else:
            self.s.rect(x, top, w, h, BLUE, opacity=.13)
            self.s.path(f'M{x:.1f} {top + h:.1f}V{top:.1f}H{x + w:.1f}V{top + h:.1f}', stroke=BLUE, width=2, extra='stroke-dasharray="6 4"')

    def boards(self, posts, lows=None):
        for i, (a, b) in enumerate(zip(posts, posts[1:], strict=False)):
            self.box(a, b, lows[i] if lows else self.f(a), 'board')

    def sheets(self, posts, highs=None):
        for i, (a, b) in enumerate(zip(posts, posts[1:], strict=False)):
            self.box(a, b, highs[i] if highs else self.f(b), 'sheet')


def key(s, x, y, board, sheet):
    """What the two colours mean."""
    s.rect(x, y, 26, 16, ORANGE, RUST, 1.5, opacity=.42)
    s.text(x + 34, y + 14, board, at='start', size=15)
    s.path(f'M{x} {y + 44}V{y + 28}H{x + 26}V{y + 44}Z', stroke=BLUE, width=2, extra='stroke-dasharray="6 4"', fill=BLUE, opacity=.13)
    s.text(x + 34, y + 42, sheet, at='start', size=15)


def flow(s, boxes, arrows, w=196, h=66):
    """The road so far with its real shape. boxes is {name: (x of the middle, y of the top, title, line)}, arrows is [(from, to)].
    An arrow leaves at the side that looks towards the other box."""
    for x, y, title, line in boxes.values():
        s.rect(x - w / 2, y, w, h, SAND, INK, r=9)
        s.text(x, y + 28, title, bold=True)
        s.text(x, y + 50, line, size=14)
    for one, two in arrows:
        (x, y), (u, v) = boxes[one][:2], boxes[two][:2]
        if abs(v - y) < h:
            side = 1 if u > x else -1
            s.arrow(x + side * (w / 2 + 4), y + h / 2, u - side * (w / 2 + 5), v + h / 2, INK, 2)
        else:
            shift = max(-w * .3, min(w * .3, (u - x) * .3))
            low = y + h + 4 if v > y else y - 4
            s.arrow(x + shift, low, u - shift, v - 5 if v > y else v + h + 5, INK, 2)


__all__ = ['BLUE', 'DARK', 'F', 'GRASS', 'GREY', 'INK', 'ORANGE', 'RUST', 'SAND', 'TENS', 'WATER', 'Field',
           'big', 'depth', 'equal', 'flow', 'garden', 'inside', 'key', 'outside', 'whole']
