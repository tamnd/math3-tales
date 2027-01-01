"""The things that only chapter 3 of S2 has: the apple trees, Jonas with yellow apples in his tall basket, hops under a line, small baskets in rows, pegs,
and the board with a thumb on it.

Red apples belong to the round basket and yellow ones to the tall basket, in the whole chapter.
"""
import re
from math import cos, hypot, pi, sin

import kit
from lane import CREAM, DARK, GOLD, INK, RED, RUST, WOOD, apple, basket, guest, jump, lane, ten_basket

GRASS, CLOTH = '#dce8c4', '#8fb3d9'
SKIN_EDGE = '#a9714b'


def apple_tree(x, y, k=1.0, apples=6):
    """An apple tree, about 190 k high; (x, y) is the foot of the trunk."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">'
    g += f'<path d="M-13 0 Q-6 -50 -12 -92 L-34 -120 L-26 -126 L0 -100 L26 -128 L34 -121 L11 -90 Q5 -48 14 0 Z" fill="{DARK}"/>'
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#7fa653"/>'
                 for a, b, r in ((-42, -122, 30), (42, -122, 30), (-24, -152, 32), (24, -152, 32), (0, -126, 34)))
    g += ''.join(f'<path d="M{a} {b} q7 -9 15 -3" fill="none" stroke="#a5c577" stroke-width="4" stroke-linecap="round"/>'
                 for a, b in ((-52, -140), (-14, -172), (26, -160), (40, -132), (-10, -130)))
    spots = ((-50, -112), (-26, -142), (2, -166), (10, -124), (36, -146), (52, -114))
    return g + ''.join(apple(a, b, .62) for a, b in spots[:apples]) + '</g>'


def grove(s, horizon=150, trees=((90, 1.0), (610, 1.05))):
    """The lane with apple trees in place of the houses. trees: pairs of x and size."""
    lane(s, horizon, houses=False)
    for x, k in trees:
        s.add(apple_tree(x, horizon + 26, k))


def grass(s, edge=True):
    """A quiet piece of grass for a picture in which one counts."""
    s.rect(0, 0, s.w, s.h, GRASS, r=16)
    if edge:
        for i in range(9):
            x, y = 40 + 77 * i, (14, s.h - 10)[i % 2]
            s.path(f'M{x} {y + 6} l-5 -10 M{x + 4} {y + 6} v-13 M{x + 8} {y + 6} l5 -10', stroke='#a9c286', width=2.4, opacity=0,
                   extra='stroke-linecap="round"')


def gilded(svg, n):
    """The last n red apples of a drawing turn yellow."""
    parts = svg.rsplit(f'fill="{RED}"', n) if n else [svg]
    assert len(parts) == n + 1
    return f'fill="{GOLD}"'.join(parts)


def jonas(x, y, k, look=1, labels=('', ''), apples=(3, 2), mood='smile', yellow=0, eyes='open', free=False):
    """Jonas as the lane draws him, with yellow apples in the tall basket and a hand on each handle, so that no hand is free.

    mood: smile, flat or oh. yellow: so many of the apples that look out of the round basket are yellow. eyes: open, shut or peep.
    free: without arms and baskets, for a picture that draws his hands itself."""
    g = gilded(guest('jonas', x, y, k, look, apples=(apples[0], 0), labels=(labels[0], labels[1])), yellow)
    mouth = '<path d="M4 -110 q4 3 8 0" fill="none" stroke="#fff" stroke-width="2"/>'
    change = [('L-47 -85 L-53 -107', 'L-38 -84 L-52 -95', 2), ('<circle cx="-54" cy="-110" r="5.4"', '<circle cx="-53" cy="-96" r="5.4"', 1)]
    if mood != 'smile':
        other = {'flat': '<path d="M4 -109.5 h8" fill="none" stroke="#fff" stroke-width="2"/>',
                 'oh': '<ellipse cx="8" cy="-107.5" rx="3.6" ry="4.4" fill="#5a1f14" stroke="#fff" stroke-width="1.6"/>'}[mood]
        change.append((mouth, other, 1))
    for cx in {'open': (), 'shut': (4, 12), 'peep': (4,)}[eyes]:
        change.append((f'<circle cx="{cx}" cy="-123" r="1.8" fill="{INK}"/>',
                       f'<path d="M{cx - 3} -124 q3 3.5 6 0" fill="none" stroke="{INK}" stroke-width="1.8"/>', 1))
    for old, new, times in change:
        assert g.count(old) == times, old
        g = g.replace(old, new)
    if free:
        body = g[:g.index('</g></g>') + 8]
        return re.sub(r'<path d="M-?15 -97 L[^>]*/>|<circle cx="-?5[34]" cy="-(?:96|110)"[^>]*/>', '', body)
    g += basket(x + 53 * k, y - 16 * k, .46 * k, 'tall', heaped=apples[1], label=labels[1], colour=GOLD)
    for hx, hy in ((-53, -97), (53, -110)):                 # the fingers round the handles
        g += ''.join(f'<path d="M{x + (hx + d) * k:.1f} {y + (hy - 4) * k:.1f} v{8 * k:.1f}" '
                     f'stroke="{kit.SKIN}" stroke-width="{3.6 * k:.1f}" stroke-linecap="round"/>'
                     for d in (-5, 0, 5))
    return g


MOUTHS = dict(flat='<path d="M4.5 {0} h6" fill="none" stroke="{1}" stroke-width="1.6" stroke-linecap="round"/>',
              sad='<path d="M4 {2} q4 -3.5 7 0" fill="none" stroke="{1}" stroke-width="1.6" stroke-linecap="round"/>',
              oh='<ellipse cx="7.5" cy="{2}" rx="2.8" ry="3.6" fill="#7d1f1f" stroke="{1}" stroke-width="1"/>')


def child(name, x, y, k=1.0, look=1, arm=None, mood='smile'):
    """Oliver or Alice with a face that fits the story. mood: smile, flat (thinking), sad or oh (calling, or amazed)."""
    g = kit.person(name, x, y, k, look, arm)
    if mood == 'smile':
        return g
    g, n = re.subn(r'<path d="M4 (-[0-9.]+) q4 3\.5 7 0"[^>]*/>',
                   lambda m: MOUTHS[mood].format(float(m[1]) + 1, INK, float(m[1]) + 2), g)
    assert n == 1
    return g


def on_mark(name, x, y, k=1.0, look=1, arm=None, mood='smile'):
    """The same child with both feet on the mark at x of a line at the height y."""
    return child(name, x - 3.5 * k * look, y - 2, k, look, arm, mood)


def nose(x, y, k, look=1):
    """The tip of the nose of jonas(x, y, k, look)."""
    return x + 21 * k * look, y - 119 * k


def flats(s, x, y, n, k=1.0, across=3, moved=0, gap=(8, 10), total=None):
    """n apples in small baskets of ten, in rows; (x, y) is the upper left corner. moved: the last apples are yellow.

    Returns place(i) for the apple i from 1."""
    wide, high = 162 * k + gap[0], 74 * k + gap[1]
    for i in range(total or -(-n // 10)):
        inside = min(10, max(0, n - 10 * i))
        late = max(0, min(inside, 10 * i + inside - (n - moved)))
        s.add(ten_basket(x + wide * (i % across) + 81 * k, y + high * (i // across) + 37 * k, k, inside, late))

    def place(i):
        b, j = divmod(i - 1, 10)
        return x + wide * (b % across) + 81 * k + 28 * k * (j % 5 - 2), y + high * (b // across) + 37 * k + k * (-14 + 29 * (j // 5))
    return place


def hops(s, at, places, y, colour=RUST, words=None, height=None, under=False):
    """Hops from place to place. places: the numbers under the feet. words: what is written at each hop; without it the length of the hop."""
    for i, (a, b) in enumerate(zip(places, places[1:], strict=False)):
        word = str(abs(b - a)) if words is None else words[i]
        high = height or min(64, 16 + abs(at(b) - at(a)) * .17)
        if not under:
            jump(s, at(a), at(b), y - 6, high, colour, word)
            continue
        x1, x2, side = at(a), at(b), 1 if b > a else -1
        s.path(f'M{x1} {y + 8} Q{(x1 + x2) / 2} {y + 8 + 2 * high} {x2 - 3 * side} {y + 14}', stroke=colour, width=3.6, opacity=0,
               extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
        s.poly([(x2, y + 8), (x2 - 14 * side, y + 17), (x2 - 3 * side, y + 25)], fill=colour, stroke=CREAM, width=1.5)
        s.text((x1 + x2) / 2, y + high + 30, word, colour=colour, size=18, bold=True)


def tag(s, x, y, words, size=34, wide=None):
    """A paper label with its middle at (x, y)."""
    w = wide or 30 + size * .62 * len(str(words))
    s.rect(x - w / 2, y - size * .72, w, size * 1.44, CREAM, DARK, 3, r=6)
    s.text(x, y + size * .36, words, size=size, bold=True)


def board(s, x, y, words, w=380, h=116, size=92, shift=0):
    """The board with the number of apples; (x, y) is its upper left corner. shift: how far the number stands right of the middle.

    Returns the middle of each digit."""
    s.rect(x, y, w, h, '#c99a5c', DARK, 4, r=10)
    s.rect(x + 9, y + 9, w - 18, h - 18, CREAM, DARK, 2, r=6)
    step = size * .74
    place = [(x + w / 2 + shift + step * (i - (len(words) - 1) / 2), y + h / 2) for i in range(len(words))]
    for c, (a, b) in zip(words, place, strict=True):
        s.text(a, b + size * .35, c, size=size, bold=True)
    return place


def thumb(s, x, y, k=1.0, side=1, length=100):
    """A broad thumb whose tip covers a digit at (x, y). It comes from the right (side=1) or from the left (side=-1)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * side} {k})" stroke-linejoin="round" stroke-linecap="round">'
          f'<path d="M{length} -32 L8 -36 Q-40 -34 -40 0 Q-40 34 8 36 L{length} 34 Z" fill="{kit.SKIN}" stroke="{SKIN_EDGE}" stroke-width="3"/>'
          f'<path d="M-8 -22 Q-32 -20 -32 0 Q-32 20 -8 22 Q-1 0 -8 -22 Z" fill="#f9e6d4" stroke="{SKIN_EDGE}" stroke-width="2"/>'
          f'<path d="M48 -14 q6 13 0 26 M60 -12 q5 11 0 22" fill="none" stroke="{SKIN_EDGE}" stroke-width="2.4"/></g>')


def grip(s, x, y, edge, side=1):
    """A hand that holds a board at its edge: the fingers are behind it, and the broad thumb lies on it with its tip at (x, y).

    side: 1 for the right edge, -1 for the left one."""
    e = abs(edge - x)
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({side} 1)" stroke-linejoin="round" stroke-linecap="round">'
          f'<path d="M{e - 6} -34 L8 -36 Q-40 -34 -40 0 Q-40 34 8 36 L{e - 6} 36 Q{e} 46 {e + 14} 46 '
          f'Q{e + 36} 44 {e + 37} 14 L{e + 37} -16 Q{e + 36} -44 {e + 14} -46 Q{e} -46 {e - 6} -34 Z" '
          f'fill="{kit.SKIN}" stroke="{SKIN_EDGE}" stroke-width="3"/>'
          f'<path d="M-8 -22 Q-32 -20 -32 0 Q-32 20 -8 22 Q-1 0 -8 -22 Z" fill="#f9e6d4" stroke="{SKIN_EDGE}" stroke-width="2"/>'
          f'<path d="M26 -12 q6 12 0 24 M37 -10 q5 10 0 20" fill="none" stroke="{SKIN_EDGE}" stroke-width="2.4"/></g>')


def crate(s, x, y, w=180, h=56):
    """A wooden crate on which the board stands; (x, y) is its upper left corner."""
    s.rect(x, y, w, h, '#b98a55', DARK, 3, r=3)
    for i in (1, 2):
        s.line(x + 3, y + h * i / 3, x + w - 3, y + h * i / 3, DARK, 2.4)
    for d in (16, w - 16):
        s.rect(x + d - 7, y, 14, h, '#a9713f', DARK, 2.4)


def peg(x, y, k=1.0, colour='#d9a860', turn=0):
    """A clothes peg, 18 x 52 times k, with its middle at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round">'
            f'<path d="M-8 -26 L-2 -26 L-1 -6 L-1 26 L-7 26 L-9 -4 Z M8 -26 L2 -26 L1 -6 L1 26 L7 26 L9 -4 Z" fill="{colour}"/>'
            f'<path d="M-9 -3 H9 M-9 2 H9" stroke="#7d8790" stroke-width="2.6"/></g>')


def plate(x, y, r=70, colour='#fffdf7'):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .62:.1f}" fill="{colour}" stroke="#7d8790" stroke-width="3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r * .78:.1f}" ry="{r * .46:.1f}" fill="none" stroke="#c6ccd1" stroke-width="2"/>')


def grid(s, x, y, size=44, n=10, filled=0, colour='#d9a860', late=0):
    """A paper with ten squares in two rows, and a peg in each filled one. late: how many of the last pegs are blue."""
    s.rect(x - 8, y - 8, size * 5 + 16, size * 2 * 1.35 + 16, '#fffdf7', '#9aa0a6', 2, r=5)
    for i in range(10):
        a, b = x + size * (i % 5), y + size * 1.35 * (i // 5)
        s.rect(a, b, size, size * 1.35, '#ffffff', DARK, 2)
        if i < filled:
            s.add(peg(a + size / 2, b + size * .675, size / 50, '#7fa8d8' if i >= filled - late else colour))


def table_top(s, horizon=0):
    """The kitchen table from above, for the pictures of Now you."""
    s.rect(0, horizon, s.w, s.h - horizon, '#ead2a6', r=16)
    for i in range(1, 6):
        y = horizon + (s.h - horizon) * i / 6
        s.line(14, y, s.w - 14, y, '#dcbf8d', 2)


def ribbon(s, x1, x2, y, colour='#d3302f'):
    """A broad ribbon that lies along the line."""
    s.rect(x1, y - 11, x2 - x1, 22, colour, '#7d1f1f', 2.6, r=2)
    for x in (x1, x2):
        s.line(x, y - 11, x, y + 11, '#7d1f1f', 4)


def bow(s, start, bend, end, colour=INK, width=4, head=15):
    """A bent arrow from start to end. bend: the point that pulls the curve. The head sits on the end of the line."""
    dx, dy = end[0] - bend[0], end[1] - bend[1]
    d = hypot(dx, dy)
    dx, dy = dx / d, dy / d
    a, b = end[0] - head * dx, end[1] - head * dy
    s.path(f'M{start[0]:.1f} {start[1]:.1f} Q{bend[0]:.1f} {bend[1]:.1f} {a:.1f} {b:.1f}', stroke=colour, width=width, opacity=0,
           extra='stroke-linecap="round"')
    s.poly([end, (a - dy * head * .6, b + dx * head * .6), (a + dy * head * .6, b - dx * head * .6)], fill=colour)


def puff(s, x, y, k=1.0):
    """The short lines round something that lands."""
    for i in range(5):
        a = pi * (1 + i / 4)
        s.line(x + 14 * k * cos(a), y + 10 * k * sin(a), x + 26 * k * cos(a), y + 20 * k * sin(a), INK, 3)


__all__ = ['GRASS', 'CLOTH', 'RED', 'GOLD', 'INK', 'RUST', 'WOOD', 'apple_tree', 'grove', 'grass',
           'gilded', 'jonas', 'child', 'on_mark', 'nose', 'flats', 'hops', 'tag', 'board', 'thumb', 'grip', 'crate', 'peg', 'plate', 'grid',
           'table_top', 'ribbon', 'bow', 'puff']
