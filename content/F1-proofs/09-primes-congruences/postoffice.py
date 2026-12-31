"""What the tales of this chapter share: the pieces of the pictures of the post office. A clock with n hours starts with 0 at the top and goes clockwise."""
import os
import sys
from math import cos, hypot, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND  # noqa: E402

SOFT, BRASS = '#555', '#c9a24a'


def parcel(s, x, y, size=30, colour=BLUE, opacity=.3):
    """A parcel with a string. (x, y) is its upper left corner."""
    s.rect(x, y, size, size, colour, colour, 1.5, 3, opacity)
    s.line(x + size / 2, y + 2, x + size / 2, y + size - 2, colour, 1.2)
    s.line(x + 2, y + size / 2, x + size - 2, y + size / 2, colour, 1.2)


def rows(s, x, y, n, wide, size=26, gap=5, colour=BLUE, opacity=.3):
    """n parcels in rows of `wide`. The last row can be short."""
    for k in range(n):
        parcel(s, x + (k % wide) * (size + gap), y + (k // wide) * (size + gap), size, colour, opacity)


def stamp(s, x, y, words, w=62, h=50, colour=BLUE, opacity=.18, size=20):
    """A stamp with a number and a toothed edge. (x, y) is its upper left corner."""
    s.rect(x, y, w, h, colour, opacity=opacity)
    s.rect(x, y, w, h, 'none', colour, 2)
    for i in range(int(w // 8) + 1):
        for yy in (y, y + h):
            s.dot(x + (w % 8) / 2 + 8 * i, yy, '#fff', 2.4)
    for i in range(1, int(h // 8) + 1):
        for xx in (x, x + w):
            s.dot(xx, y + (h % 8) / 2 + 8 * i - 1, '#fff', 2.4)
    s.text(x + w / 2, y + h / 2 + size * .36, words, size=size, bold=True)


def place(cx, cy, r, n, k):
    """The place of the hour k on a clock with n hours."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def clock(s, cx, cy, r, n, hand=None, mark=(), colour=ORANGE, size=16, every=1, label=None):
    """The face of a clock with the hours 0 to n - 1. The hours in `mark` have a coloured disc."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{BRASS}" stroke-width="5"/>')
    for k in range(n):
        x, y = place(cx, cy, r - 21, n, k)
        if k in mark:
            s.dot(x, y, colour, 13)
        if k % every == 0:
            s.text(x, y + size * .35, k, '#fff' if k in mark else INK, size=size, bold=k in mark)
    if hand is not None:
        x, y = place(cx, cy, r - 40, n, hand)
        s.arrow(cx, cy, x, y, INK, 4, head=12)
        s.dot(cx, cy, INK, 6)
    if label:
        s.text(cx, cy + r + 26, label, size=15, bold=True)


def hop(s, cx, cy, r, n, a, b, colour=ORANGE, width=2.5, bend=.25):
    """A bent arrow inside the face from the hour a to the hour b."""
    x1, y1 = place(cx, cy, r, n, a)
    x2, y2 = place(cx, cy, r, n, b)
    mx, my = (x1 + x2) / 2 + (cx - (x1 + x2) / 2) * bend, (y1 + y2) / 2 + (cy - (y1 + y2) / 2) * bend
    d = hypot(x2 - mx, y2 - my) or 1
    ex, ey = x2 - (x2 - mx) / d * 9, y2 - (y2 - my) / d * 9
    s.path(f'M{x1:.1f} {y1:.1f}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}', stroke=colour, width=width)
    s.arrow(ex - (x2 - mx) / d * 3, ey - (y2 - my) / d * 3, x2, y2, colour, width, head=11)


def padlock(s, x, y, w=60, colour=BLUE, open_=False, words=''):
    """A padlock. (x, y) is the middle of the top of its body."""
    r = w * .3
    left, lift = x - r, r * .9
    if open_:
        s.path(f'M{left} {y - 2}V{y - lift - 8}a{r} {r} 0 0 1 {2 * r} 0v6', stroke=INK, width=6)
    else:
        s.path(f'M{left} {y}V{y - lift}a{r} {r} 0 0 1 {2 * r} 0V{y}', stroke=INK, width=6)
    s.rect(x - w / 2, y, w, w * .75, colour, INK, 2, 6)
    if words:
        s.text(x, y + w * .375 + 6, words, '#fff', size=16, bold=True)


def lying_cat(s, x, y, k=1.0):
    """The cat Euclid, curled up on a table and seen from above. (x, y) is the middle."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" fill="{INK}"><ellipse cx="0" cy="3" rx="20" ry="16"/><circle cx="-11" cy="-7" r="9"/>'
          f'<path d="M-20 -8L-21 -20L-12 -14ZM-10 -14L-4 -22L-2 -10Z"/><path d="M14 10C10 22 -8 22 -14 13" fill="none" stroke="#fff" stroke-width="1.6"/>'
          f'<path d="M-15 -7q2 2 4 0M-8 -7q2 2 4 0" fill="none" stroke="#fff" stroke-width="1.3"/></g>')


def chart(s, boxes, arrows, w=196, h=62):
    """A map of what lies on what. boxes: name -> (x, y, title, line, colour). An arrow (a, b) goes from the lower edge of a to the upper edge of b,
    and (a, b, 'side') from the side of a to the side of b."""
    for x, y, title, line, colour in boxes.values():
        s.rect(x, y, w, h, colour or SAND, INK, r=9, opacity=.25 if colour else 1)
        s.text(x + w / 2, y + 26, title, bold=True, size=15)
        s.text(x + w / 2, y + 47, line, size=14)
    for a, b, *side in arrows:
        (xa, ya), (xb, yb) = boxes[a][:2], boxes[b][:2]
        if side:
            s.arrow(xa + (w + 3 if xb > xa else -3), ya + h / 2, xb + (-3 if xb > xa else w + 3), yb + h / 2, INK, 2)
        else:
            s.arrow(xa + w / 2 + (xb - xa) * .12, ya + h + 3, xb + w / 2 - (xb - xa) * .12, yb - 3, INK, 2)


__all__ = ['BLUE', 'BRASS', 'GREY', 'INK', 'ORANGE', 'PALE', 'SAND', 'SOFT', 'chart', 'clock', 'hop', 'lying_cat', 'padlock',
           'parcel', 'place', 'rows', 'stamp']
