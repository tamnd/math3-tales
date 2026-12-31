"""The drawings that the tales of F1 Chapter 3 share: Ponver, the gorge, and the stacks that show which plank lies on which."""
from math import cos, radians, sin

from kit import SKIN
from sheet import GREY, INK, ORANGE

PLANK, EDGE, STONE, DARK = '#ecd9b6', '#9a7443', '#d3cec5', '#a59e92'
LOOK = dict(wood=(PLANK, EDGE, 2), rock=(STONE, DARK, 2), hot=(PLANK, ORANGE, 4), top=('#dfe9f5', '#2a6fbb', 3), gone=('#fff', GREY, 2))


def ponver(x, y, s=1.0, look=1, arm=-50):
    """Ponver, the bridge builder: as broad as a door, an apron of sailcloth, and a pencil in his beard. (x, y) is between his feet."""
    a = radians(arm)
    ax, ay = 14+40*cos(a), -96-40*sin(a)
    ends = 'stroke-linecap="round" stroke-linejoin="round"'
    return ''.join([
        f'<g transform="translate({x} {y}) scale({s*look} {s})">',
        f'<path d="M-12 -50 L-12 -4 L-4 -4 M12 -50 L12 -4 L20 -4" fill="none" stroke="#4a4a55" stroke-width="11" {ends}/>',
        '<path d="M-24 -106 L24 -106 L22 -44 L-22 -44 Z" fill="#7d5a3c" stroke="#7d5a3c" stroke-width="7" stroke-linejoin="round"/>',
        '<path d="M-8 -84 L24 -84 L26 -36 L-10 -36 Z" fill="#efe7d3" stroke="#b9ad92" stroke-width="1.2"/>',
        f'<line x1="14" y1="-98" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#6b4a30" stroke-width="12" stroke-linecap="round"/>',
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="6.5" fill="{SKIN}"/><circle cx="2" cy="-126" r="17" fill="{SKIN}"/>',
        '<path d="M-15 -128 C-18 -152 16 -152 18 -131 C8 -135 -6 -135 -15 -128 Z" fill="#5b4a3a"/>',
        '<path d="M-14 -124 C-14 -104 -4 -94 6 -94 C17 -95 21 -108 18 -122 C10 -116 -4 -116 -14 -124 Z" fill="#5b4a3a"/>',
        f'<line x1="-2" y1="-101" x2="24" y2="-114" stroke="{ORANGE}" stroke-width="4.5"/><path d="M24 -116.500 L30.500 -117.200 L26 -112 Z" fill="{INK}"/>',
        f'<circle cx="6" cy="-127" r="1.8" fill="{INK}"/><circle cx="14" cy="-127" r="1.8" fill="{INK}"/></g>'])


class Stack:
    """Planks that lie on planks. put() names a plank and gives its middle and its top, on() says what it lies on, draw() draws the posts first."""

    def __init__(self, sheet):
        self.s, self.at, self.posts = sheet, {}, []

    def put(self, key, x, y, w, words, sub=None, kind='wood', h=None, size=16):
        self.at[key] = (x, y, w, h or (56 if sub else 40), words, sub, kind, size)

    def on(self, key, *lower, **more):
        self.posts += [(key, low, more) for low in lower]

    def draw(self):
        for key, low, more in self.posts:
            (x, y, w, h, *_), (x2, y2, w2, *_) = self.at[key], self.at[low]
            left, right = max(x-w/2, x2-w2/2), min(x+w/2, x2+w2/2)
            if right-left >= 24:
                a = b = more.get('x', (left+right)/2)
            else:
                a, b = (x-w/2+16, x2+w2/2-16) if x2 < x else (x+w/2-16, x2-w2/2+16)
            colour = more.get('colour', EDGE)
            self.s.line(a, y+h, b, y2, colour, more.get('width', 6), more.get('dash', ''))
        for x, y, w, h, words, sub, kind, size in self.at.values():
            fill, stroke, wide = LOOK[kind]
            if kind == 'gone':
                self.s.add(f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="5" fill="#fff" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>')
            else:
                self.s.rect(x-w/2, y, w, h, fill, stroke, wide, r=0 if kind == 'rock' else 5)
            self.s.text(x, y+(25 if sub else h/2+6), words, bold=True, size=size)
            if sub:
                self.s.text(x, y+45, sub, size=14)


def cliff(s, x, y, w, h, side=1):
    """One wall of the gorge. Its upper edge is at y, and its broken side looks right (side 1) or left (side -1)."""
    a, b = (x, x+w) if side > 0 else (x+w, x)
    d = side
    s.poly([(a, y), (b, y), (b-6*d, y+h*.2), (b+4*d, y+h*.36), (b-14*d, y+h*.6), (b-4*d, y+h*.78), (b-22*d, y+h), (a, y+h)], STONE, DARK, 2)


def grass(s, x1, x2, y):
    s.line(x1, y, x2, y, '#7d9a5e', 5)
