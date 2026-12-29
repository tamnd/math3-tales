"""The drawing sheet of form 2: white ground, large labels, and one picture for each language.

A program figs.py of a tale imports it and draws each picture from the numbers of the tale:

    from sheet import BLUE, ORANGE, Sheet, both

    TEXT = {"en": dict(boat="boat"), "vi": dict(boat="thuyền")}

    def draw(lang, t, num):
        s = Sheet(700, 300)
        s.arrow(80, 240, 380, 80, ORANGE)
        s.text(240, 140, t["boat"], bold=True)
        s.text(400, 80, num(2.5))
        s.save("01", lang, "An arrow that shows where the boat goes")

    both(draw, TEXT)

A sheet is 700 wide, and the smallest label is 14, so a phone can show it. Text has the colour of ink and never the colour of a line.
`num` writes a number with a decimal comma in Vietnamese and with a real minus sign.
"""
import os
import sys
from math import cos, hypot, radians, sin
from xml.parsers import expat
from xml.sax.saxutils import escape

INK, GREY, PALE, SAND = '#2b2b2b', '#8a8a8a', '#e6e6e6', '#f5f1e8'
BLUE, ORANGE = '#2a6fbb', '#d9730d'  # the pair passes the checks for colour blindness; a third colour needs a label beside it
FONT = 'Helvetica, Arial, Liberation Sans, sans-serif'


def number(lang):
    def num(value, digits=None, sign=False):
        """num(2.5) is "2,5" in Vietnamese and num(3.0) is "3". With digits the number has exactly that many: num(3.0, 1) is "3.0"."""
        s = f'{value:.2f}'.rstrip('0').rstrip('.') if digits is None else f'{value:.{digits}f}'
        if float(s) == 0:
            s = s.lstrip('-')
        if sign and float(s) > 0:
            s = '+' + s
        return s.replace('-', '\u2212').replace('.', ',' if lang == 'vi' else '.')
    return num


def both(draw, text):
    """Call draw(lang, words, num) for English and for Vietnamese."""
    if set(text['en']) != set(text['vi']):
        raise ValueError(f"the words of the two languages differ: {sorted(set(text['en']) ^ set(text['vi']))}")
    for lang in ('en', 'vi'):
        draw(lang, text[lang], number(lang))


def f(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.') if isinstance(x, float) else str(x)


class Plane:
    """Two axes. plane(x, y) gives the place on the sheet of the point (x, y)."""

    def __init__(self, x0, y0, unit, unit_y=None):
        self.x0, self.y0, self.u, self.v = x0, y0, unit, unit_y or unit

    def __call__(self, x, y):
        return self.x0 + x * self.u, self.y0 - y * self.v


class Sheet:
    def __init__(self, width=700, height=300):
        self.w, self.h, self.body = width, height, []

    def add(self, *svg):
        """Raw SVG, for example s.add(kit.person("alice", 80, 260), kit.cat(200, 260))."""
        self.body.extend(svg)

    # ---- marks
    def line(self, x1, y1, x2, y2, colour=INK, width=2, dash=''):
        self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"'
                 + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')

    def arrow(self, x1, y1, x2, y2, colour=INK, width=2.5, dash='', head=11):
        """An arrow whose tip is exactly at (x2, y2)."""
        length = hypot(x2 - x1, y2 - y1)
        if length < 1:
            return self.dot(x2, y2, colour, width + 1)
        head = min(head, length * .6)
        c, s = (x2 - x1) / length, (y2 - y1) / length
        bx, by, half = x2 - head * c, y2 - head * s, head * .45
        self.line(x1, y1, bx + 1 * c, by + 1 * s, colour, width, dash)
        self.poly([(x2, y2), (bx - half * s, by + half * c), (bx + half * s, by - half * c)], fill=colour)
        return None

    def rect(self, x, y, w, h, fill='none', stroke=None, width=1.5, r=0, opacity=1):
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{fill}" fill-opacity="{f(opacity)}"'
                 + (f' stroke="{stroke}" stroke-width="{width}"' if stroke else '') + '/>')

    def poly(self, points, fill='none', stroke=None, width=2, opacity=1, closed=True):
        tag = 'polygon' if closed else 'polyline'
        at = ' '.join(f'{f(float(x))},{f(float(y))}' for x, y in points)
        self.add(f'<{tag} points="{at}" fill="{fill}" fill-opacity="{f(opacity)}"'
                 + (f' stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"' if stroke else '') + '/>')

    def curve(self, points, colour=BLUE, width=2.5):
        """A line through many points, for the graph of a function."""
        self.poly(points, stroke=colour, width=width, closed=False)

    def dot(self, x, y, colour=ORANGE, r=6, label=None):
        """A filled point. A short label, one or two letters, goes in it when r is 11 or more."""
        self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{colour}"/>')
        if label is not None:
            self.text(x, y + 5.5, label, '#fff', bold=True)

    def ring(self, x, y, rx, ry=None, colour=GREY, width=1.5, dash='6 5', turn=0):
        """An empty circle or ellipse, for example round a group of points. turn is in degrees, against the clock."""
        self.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry or rx)}" fill="none" stroke="{colour}" stroke-width="{width}"'
                 + (f' stroke-dasharray="{dash}"' if dash else '') + (f' transform="rotate({f(-turn)} {f(x)} {f(y)})"' if turn else '') + '/>')

    def arc(self, x, y, r, start, end, colour=INK, width=1.5):
        """The arc of an angle, in degrees against the clock from the direction to the right."""
        a, b = radians(start), radians(end)
        self.path(f'M{x + r * cos(a):.1f} {y - r * sin(a):.1f}A{r} {r} 0 {int(abs(end - start) > 180)} {int(end < start)} {x + r * cos(b):.1f} {y - r * sin(b):.1f}',
                  stroke=colour, width=width)

    def path(self, d, fill='none', stroke=None, width=2, opacity=1, extra=''):
        self.add(f'<path d="{d}" fill="{fill}" fill-opacity="{f(opacity)}"' + (f' stroke="{stroke}" stroke-width="{width}"' if stroke else '') + f' {extra}/>')

    # ---- words
    def text(self, x, y, words, colour=INK, at='middle', size=16, bold=False, italic=False):
        """at: middle, start or end. y is the line on which the letters stand."""
        style = (' font-weight="600"' if bold else '') + (' font-style="italic"' if italic else '')
        self.add(f'<text x="{f(x)}" y="{f(y)}" fill="{colour}" text-anchor="{at}" font-size="{size}"{style}>{escape(str(words))}</text>')

    def size(self, x1, y1, x2, y2, words='', gap=10, at=None):
        """The line of a measure with two end marks, and its words beside it."""
        self.line(x1, y1, x2, y2, INK, 1.5)
        length = hypot(x2 - x1, y2 - y1) or 1
        nx, ny = -(y2 - y1) / length * 6, (x2 - x1) / length * 6
        for x, y in ((x1, y1), (x2, y2)):
            self.line(x - nx, y - ny, x + nx, y + ny, INK, 1.5)
        if words != '':
            upright = abs(x1 - x2) < abs(y1 - y2)
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.text(mx + gap if upright else mx, my + 5 if upright else my + gap + 14, words, at=at or ('start' if upright else 'middle'), size=15)

    # ---- numbers in boxes
    def cell(self, x, y, w, h, words, fill=BLUE, opacity=.15, colour=INK, bold=False):
        self.rect(x, y, w, h, fill, r=4, opacity=opacity)
        self.text(x + w / 2, y + h / 2 + 6, words, colour, bold=bold)

    def matrix(self, x, y, rows, w=56, h=38, fill=None, brackets=True):
        """A matrix whose first cell has its corner at (x, y). rows has the words of the cells. fill(i, j) gives (colour, opacity).
        It returns the width and the height."""
        gap = 5
        for i, row in enumerate(rows):
            for j, words in enumerate(row):
                colour, opacity = fill(i, j) if fill else (SAND, 1)
                self.cell(x + j * (w + gap), y + i * (h + gap), w, h, words, colour, opacity)
        wide, high = len(rows[0]) * (w + gap) - gap, len(rows) * (h + gap) - gap
        if brackets:
            for side, turn in ((x - 7, 7), (x + wide + 7, -7)):
                self.path(f'M{side + turn} {y - 5}H{side}V{y + high + 5}H{side + turn}', stroke=INK, width=2)
        return wide, high

    def bar(self, x, y, length, h=14, colour=BLUE, opacity=1):
        """A bar that starts at the line x and has round corners at its end."""
        length = max(float(length), 3.0)
        self.path(f'M{f(x)} {f(y)}h{f(length - 3)}q3 0 3 3v{h - 6}q0 3 -3 3h{f(3 - length)}z', fill=colour, opacity=opacity)

    # ---- axes
    def plane(self, x0, y0, unit, xs=(0, 6), ys=(0, 4), grid=True, step=1, unit_y=None, names=('', ''), numbers=True, num=str):
        """Two axes through the origin, which is at (x0, y0) on the sheet. It returns the plane, and plane(x, y) is a place on the sheet."""
        p = Plane(x0, y0, unit, unit_y)
        (a, b), (c, d) = xs, ys
        for i in range(a, b + 1, step):
            if grid and i:
                self.line(*p(i, c), *p(i, d), PALE, 1)
            if numbers and i:
                self.text(p(i, 0)[0], y0 + 20, num(i), GREY, size=14)
        for j in range(c, d + 1, step):
            if grid and j:
                self.line(*p(a, j), *p(b, j), PALE, 1)
            if numbers and j:
                self.text(x0 - 10, p(0, j)[1] + 5, num(j), GREY, at='end', size=14)
        self.arrow(p(a, 0)[0], y0, p(b, 0)[0] + 18, y0, GREY, 1.5, head=8)
        self.arrow(x0, p(0, c)[1], x0, p(0, d)[1] - 18, GREY, 1.5, head=8)
        if numbers:
            self.text(x0 - 10, y0 + 20, '0', GREY, at='end', size=14)
        if names[0]:
            self.text(p(b, 0)[0] + 24, y0 + 5, names[0], at='start', size=15)
        if names[1]:
            self.text(x0, p(0, d)[1] - 26, names[1], size=15)
        return p

    # ---- the road so far
    def road(self, steps, each=3, w=196, h=68, y=14):
        """The map of the steps: boxes with a title and a short line, and arrows between them. The second row goes back to the left."""
        gap, down = (self.w - 24 - each * w) / max(each - 1, 1), h + 50
        for i, (title, line) in enumerate(steps):
            row, k = divmod(i, each)
            k = each - 1 - k if row % 2 else k
            x, top = 12 + k * (w + gap), y + row * down
            self.rect(x, top, w, h, SAND, INK, r=9)
            self.text(x + w / 2, top + 29, title, bold=True)
            self.text(x + w / 2, top + 51, line, size=14)
            if i + 1 < len(steps):
                if (i + 1) % each == 0:
                    self.arrow(x + w / 2, top + h + 4, x + w / 2, top + down - 4, INK, 2)
                elif row % 2:
                    self.arrow(x - 4, top + h / 2, x - gap + 4, top + h / 2, INK, 2)
                else:
                    self.arrow(x + w + 4, top + h / 2, x + w + gap - 4, top + h / 2, INK, 2)

    # ---- the file
    def save(self, name, lang, title):
        """Write figs/<name>-<lang>.svg. The title says in words what the picture shows, in the language of the picture."""
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" '
               f'font-family="{FONT}"><title>{escape(title)}</title><rect width="{self.w}" height="{self.h}" fill="#fff"/>{"".join(self.body)}</svg>\n')
        expat.ParserCreate().Parse(svg, True)  # a picture that is not correct XML must fail here, not in the reader's browser
        folder = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'figs')
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, f'{name}-{lang}.svg'), 'w', encoding='utf-8') as out:
            out.write(svg)
