"""The drawings that the tales of T1 Chapter 3 share: the goatherd, the goats, the gates and the dial."""
from math import cos, pi, radians, sin

from kit import SKIN, WOOD
from sheet import BLUE, INK

ROCK, DARK, BARN = '#8f867b', '#3a3532', '#b98a5b'


def gunn(x, y, s=1.0, look=1, arm=-50):
    """Gunnakarr: long and thin, a brown smock, and a scarf that goes around his neck many times. (x, y) is between his feet."""
    a = radians(arm)
    ax, ay = 5+44*cos(a), -112-44*sin(a)
    ends = 'stroke-linecap="round" stroke-linejoin="round"'
    wool, seam = ['#f1ead9', '#e2d6bd'], 'stroke="#a89a7c" stroke-width="1"'
    scarf = [f'<rect x="{-17-i*1.4:.1f}" y="{-144+i*7}" width="{34+i*2.8:.1f}" height="8" rx="4" fill="{wool[i % 2]}" {seam}/>' for i in range(5)]
    return ''.join([
        f'<g transform="translate({x} {y}) scale({s*look} {s})">',
        f'<path d="M-5 -62 L-5 -3 L2 -3 M6 -62 L7 -3 L14 -3" fill="none" stroke="#4f5a44" stroke-width="7" {ends}/>',
        '<path d="M-9 -122 L9 -122 L12 -56 L-12 -56 Z" fill="#8a6b45" stroke="#8a6b45" stroke-width="5" stroke-linejoin="round"/>',
        f'<path d="M-13 -78 H13" stroke="{INK}" stroke-width="3"/>',
        f'<line x1="5" y1="-112" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#6f5436" stroke-width="7.5" stroke-linecap="round"/>',
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.4" fill="{SKIN}"/><ellipse cx="1" cy="-154" rx="12" ry="15" fill="{SKIN}"/>',
        '<path d="M-12 -152 C-17 -176 12 -180 14 -160 C6 -163 -4 -163 -12 -152 Z" fill="#b5722e"/>',
        '<path d="M-6 -170 l-3 -9 l8 6 l2 -9 l5 8" fill="#b5722e"/>', *scarf,
        f'<path d="M-15 -112 L-20 -80 L-10 -79 L-7 -110 Z" fill="#e2d6bd" {seam}/>',
        f'<circle cx="5" cy="-156" r="1.6" fill="{INK}"/><circle cx="11" cy="-156" r="1.6" fill="{INK}"/>',
        f'<path d="M5 -148 q3 -2 5 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g>'])


def goat(x, y, s=1.0, look=1, c='#f4efe3', old=False):
    """A goat from the side, looking to the right; (x, y) is between its hooves."""
    beard = ('#d8d2c2', -22) if old else (c, -35)
    body = ('M-24 -40 C-14 -46 8 -45 18 -42 L25 -58 L38 -52 L41 -46 L32 -43 C28 -32 26 -22 20 -19 '
            'C4 -15 -12 -16 -23 -20 C-29 -26 -28 -36 -24 -40 Z')
    return ''.join([
        f'<g transform="translate({x} {y}) scale({s*look} {s})">',
        f'<path d="M-20 -22 V0 M-13 -22 V0 M12 -22 V0 M19 -22 V0" stroke="{INK}" stroke-width="5.4"/>',
        f'<path d="M-20 -22 V-3 M-13 -22 V-3 M12 -22 V-3 M19 -22 V-3" stroke="{c}" stroke-width="3.4"/>',
        f'<path d="{body}" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>',
        f'<path d="M26 -57 C24 -68 18 -72 12 -72 M30 -56 C29 -67 24 -74 19 -77" fill="none" stroke="{WOOD}" stroke-width="3.4" stroke-linecap="round"/>',
        f'<path d="M24 -54 l-9 3 l7 4 Z M-26 -38 l-7 -7 l8 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>',
        f'<circle cx="32" cy="-51" r="1.7" fill="{INK}"/>',
        f'<path d="M35 -45 L36 {beard[1]} L31 -43 Z" fill="{beard[0]}" stroke="{INK}" stroke-width="1"/></g>'])


def gate(s, x, y, n, is_open, w=46, h=62):
    """A gate with its number above it; (x, y) is the corner at the top left. An open gate has its leaf aside, a shut one has a cross."""
    s.text(x+w/2, y-8, n, bold=True, size=17)
    if is_open:
        s.rect(x, y, w, h, '#fff', INK, 2)
        s.poly([(x, y), (x+w*.3, y+7), (x+w*.3, y+h+7), (x, y+h)], BARN, INK, 1.5)
    else:
        s.rect(x, y, w, h, BARN, INK, 2)
        s.line(x+4, y+5, x+w-4, y+h-5, DARK, 3.5)
        s.line(x+w-4, y+5, x+4, y+h-5, DARK, 3.5)


def spot(cx, cy, r, k, n):
    """The place of k on a dial with n places: 0 at the top, and then clockwise."""
    a = 2*pi*k/n
    return cx+r*sin(a), cy-r*cos(a)


def chip(s, x, y, words, is_open=True, r=15, size=None):
    """A number in a circle: blue and full for an open gate, white with a line for a shut one."""
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE if is_open else "#fff"}" stroke="{BLUE if is_open else INK}" stroke-width="1.8"/>')
    s.text(x, y+5.5, words, '#fff' if is_open else INK, bold=is_open, size=size or (16 if r >= 14 else 14))


def cavern(s, x, y, w, h):
    """The mouth of a hall in the rock."""
    curve = [(.03, .05, .2, .03, .36, .04), (.5, -.06, .7, -.03, .82, .06), (.95, .1, 1, .25, 1, .4)]
    d = f'M{x} {y+h}V{y+h*.35:.1f}'+''.join('C'+' '.join(f'{x+w*q:.1f} {y+h*r:.1f}' for q, r in zip(c[::2], c[1::2], strict=True)) for c in curve)
    s.path(f'{d}V{y+h}Z', ROCK, INK, 2, .35)


def legend(s, x, y, open_words, shut_words, gap=170):
    chip(s, x, y, '', True, 9)
    s.text(x+16, y+5, open_words, at='start', size=15)
    chip(s, x+gap, y, '', False, 9)
    s.text(x+gap+16, y+5, shut_words, at='start', size=15)


