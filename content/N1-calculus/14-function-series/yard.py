"""What the pictures of N1 Chapter 14 share: a small graph with its axes, and the last picture of a tale as a fork.

A figs.py of the chapter loads it with runpy, because it is not a part of the common kit.
"""
from sheet import GREY, INK, PALE, SAND


def frame(s, box, xs, ys, xname='', yname='', num=str):
    """A small graph in the box (left, top, width, height). xs and ys are the numbers on the axes. It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (float(xs[0]), float(xs[-1])), (float(ys[0]), float(ys[-1]))

    def at(x, y):
        return x0 + (float(x) - a) / (b - a) * w, y0 + h - (float(y) - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 9, at(a, v)[1] + 5, num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 6, GREY, 1.5)
    if xname:
        s.text(x0 + w / 2, y0 + h + 42, xname, size=15)
    if yname:
        s.text(x0 - 30, y0 - 16, yname, at='start', size=15)
    return at


def hole(s, x, y, colour, r=6):
    """An empty ring: this point does not belong to the curve."""
    s.dot(x, y, '#fff', r)
    s.ring(x, y, r, colour=colour, width=2.5, dash='')


def fork(s, boxes, arrows, w=204, h=66, top=12, down=92):
    """The road so far as a map that divides. boxes: (column, row, title, line) with columns 0 to 2; rows may be halves. arrows: pairs of numbers of boxes.
    An arrow with a third entry ends at the lower or upper edge of its box."""
    gap = (s.w - 24 - 3 * w) / 2

    def corner(i):
        return 12 + boxes[i][0] * (w + gap), top + boxes[i][1] * down
    for i, (_, _, title, line) in enumerate(boxes):
        x, y = corner(i)
        s.rect(x, y, w, h, SAND, INK, r=9)
        s.text(x + w / 2, y + 28, title, bold=True, size=15)
        s.text(x + w / 2, y + 50, line, size=14)
    for i, j, *foot in arrows:
        (x, y), (u, v) = corner(i), corner(j)
        if foot:
            s.arrow(x + (w + 3 if u > x else -3), y + h / 2, u + w / 2, v + (h + 4 if v < y else -4), INK, 2)
        elif abs(x - u) < 1:
            s.arrow(x + w / 2, y + (h + 4 if v > y else -4), u + w / 2, v + (-4 if v > y else h + 4), INK, 2)
        elif u > x:
            s.arrow(x + w + 3, y + h / 2, u - 3, v + h / 2, INK, 2)
        else:
            s.arrow(x - 3, y + h / 2, u + w + 3, v + h / 2, INK, 2)


def key(s, x, y, rows, step=22):
    """The names of the curves, one below the other, each with a short line in its colour."""
    for i, (words, colour) in enumerate(rows):
        s.line(x, y + step * i, x + 24, y + step * i, colour, 4)
        s.text(x + 34, y + step * i + 5, words, at='start', size=15)
