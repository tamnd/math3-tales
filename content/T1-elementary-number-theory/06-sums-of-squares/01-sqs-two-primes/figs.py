"""The pictures of T1 6.1: the green with the loads, the floor in blocks of four, the tray, and the sixteen pairs."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, person, save, text

SKY, GRASS, GRASS2, TILE, TILE2, SAIL = '#dcebf0', '#9dbb7d', '#86a868', '#d98a5b', '#7fa8c4', '#e9e0c8'
BOLD = 'font-weight="700"'


def renna(x, y, s=1.0, look=1, arm=-40, up=False):
    """Rennagrun: about sixty, round shoulders, a blue apron, a flat cap, a grey moustache, patches on his knees. up: he stands."""
    a = radians(arm)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if up: g += '<path d="M-7 -44 V-3 H1 M9 -44 V-3 H17" fill="none" stroke="#5a5148" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'+''.join(f'<rect x="{u}" y="-32" width="12" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>' for u in (-12, 4))
    else: g += f'<g transform="translate(0 34)"><path d="M-2 -66 L12 -40 M-9 -66 L2 -40" stroke="#5a5148" stroke-width="13" stroke-linecap="round"/><path d="M12 -39 H-26 L-31 -46" fill="none" stroke="#5a5148" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M-27 -39 L-34 -48" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><rect x="5" y="-49" width="14" height="13" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-14 -108 C-18 -96 -18 -70 -15 -48 H15 C18 -72 17 -96 11 -108 Z" fill="#c9b27c" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><path d="M0 -96 H13 C17 -76 16 -58 17 -42 H-3 Z" fill="#456a8a" stroke="{INK}" stroke-width="1"/>'
    ax, ay = 7+42*cos(a), -98-42*sin(a)
    g += f'<line x1="7" y1="-98" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="12.5" stroke-linecap="round"/><line x1="7" y1="-98" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#c9b27c" stroke-width="9.5" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="2" cy="-125" r="16" fill="{SKIN}"/><path d="M-14 -122 C-19 -132 -14 -138 -6 -138 L-8 -126 Z" fill="#b9b4a8"/><path d="M-15 -132 C-16 -148 16 -150 17 -134 L27 -131 L25 -128 L-15 -130 Z" fill="#7d6f8a" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>'
    g += f'<circle cx="7" cy="-126" r="1.7" fill="{INK}"/><circle cx="13" cy="-126" r="1.7" fill="{INK}"/><path d="M2 -115 C6 -121 14 -121 19 -114 C13 -112 8 -112 2 -115 Z" fill="#b9b4a8" stroke="{INK}" stroke-width=".7"/></g>'
    return g+('' if up else '</g>')


def grid(a, b, u, c, x=0, y=0, w=1.3):
    """a by b tiles of side u, flat; (x, y) is the upper left corner."""
    return ''.join(f'<rect x="{x+i*u:.1f}" y="{y+j*u:.1f}" width="{u}" height="{u}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>' for i in range(a) for j in range(b))


def lying(x, y, inner, s=1.0):
    """Something flat that lies in the grass; (x, y) is its upper left corner."""
    return f'<g transform="translate({x} {y}) scale({s}) matrix(1 0 -.62 .5 0 0)">{inner}</g>'


def heap(x, y, n, s=1.0, c=TILE):
    """A heap of n tiles with its board; (x, y) is the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -20 V-86" stroke="{WOOD}" stroke-width="5"/><rect x="-22" y="-116" width="44" height="34" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(0, -90, n, 26, INK, 'middle', BOLD)
    h = min(3+n//4, 9)
    return g+''.join(f'<rect x="{-22+(j*5+k*3) % 7-3+k*22:.0f}" y="{-7*(j+1)}" width="21" height="7" fill="{c}" stroke="{INK}" stroke-width="1"/>' for k in (0, 1) for j in range(h-k))+'</g>'


def green(w, h, top):
    return [f'<rect width="{w}" height="{h}" fill="{SKY}"/><path d="M0 {top} C{w*.16} {top-62} {w*.3} {top-70} {w*.46} {top-14} C{w*.6} {top-86} {w*.82} {top-104} {w} {top-34} V{h} H0 Z" fill="{GRASS2}"/><rect y="{top}" width="{w}" height="{h-top}" fill="{GRASS}"/>']


def fence(x0, x1, y, n):
    d = (x1-x0)/n
    return f'<path d="M{x0} {y-34} H{x1} M{x0} {y-18} H{x1}" stroke="{WOOD}" stroke-width="4"/>'+''.join(f'<path d="M{x0+i*d:.1f} {y} V{y-44}" stroke="{WOOD}" stroke-width="6"/>' for i in range(n+1))


if __name__ == '__main__':
    LOADS = [5, 7, 10, 11, 13, 15, 17, 21, 28]
    # ---- 1: the green
    b = [*green(760, 420, 170), fence(0, 760, 214, 12)]
    b += [heap(62+i*68, 232, n, .74, '#c97a4c' if i % 2 else TILE) for i, n in enumerate(LOADS)]
    b += [f'<path d="M664 238 q34 -56 70 -4 l22 6 l-6 -34 q-40 -52 -84 -2 Z" fill="{SAIL}" stroke="{INK}" stroke-width="1.6"/><path d="M688 206 q10 14 2 32 M722 204 q8 18 4 34" fill="none" stroke="{SOFT}" stroke-width="2"/>']
    b += [lying(404, 292, grid(3, 3, 46, TILE)), lying(558, 300, grid(1, 1, 46, TILE)), lying(572, 346, grid(1, 1, 46, TILE))]
    b += [renna(336, 372, 1.08, 1, -52), cat(636, 392, .74), person('alice', 214, 396, 1.02, 1, 10), person('oliver', 146, 400, 1.02, 1, -40), person('abel', 72, 402, .98, 1, -50)]
    b += [f'<rect x="250" y="292" width="34" height="26" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.4"/><rect x="256" y="297" width="13" height="13" fill="none" stroke="{RED}" stroke-width="2"/><rect x="271" y="303" width="7" height="7" fill="none" stroke="{RED}" stroke-width="2"/>']
    save('1-green.svg', 760, 420, b, 'A green below hills; nine heaps of tiles with boards from 5 to 28 stand along a fence; an old man with a flat cap kneels before a square of nine tiles, two tiles lie beside it, and the cat sits there; Alice holds out a paper, Oliver and the professor stand behind her')

    # ---- 2: a floor in blocks
    u, COL = 38, ['#d98a5b', '#7fa8c4', '#9dbb7d', '#e0b53f']
    b = [text(178, 40, '16 = 4 · 4', 26, INK, 'middle', BOLD), text(558, 40, '25 = 4 · 6 + 1', 26, INK, 'middle', BOLD)]
    b += [grid(2, 2, u, COL[(i+2*j) % 4], 102+2*u*i+(4 if i else -4), 92+2*u*j+(4 if j else -4)) for i in (0, 1) for j in (0, 1)]
    x0, y0, d = 463, 68, 5
    b += [grid(3, 2, u, COL[0], x0-d, y0-d), grid(2, 3, u, COL[1], x0+3*u+d, y0-d), grid(3, 2, u, COL[2], x0+2*u+d, y0+3*u+d), grid(2, 3, u, COL[3], x0-d, y0+2*u+d)]
    b += [grid(1, 1, u, '#fff', x0+2*u, y0+2*u, 2.6)]
    save('2-floors.svg', 760, 290, b, 'Left a floor of four by four tiles in four blocks of four; right a floor of five by five, with one white tile in the middle and four blocks of two by three around it like the sails of a mill')

    # ---- 3: the tray
    b = [*green(760, 380, 130), fence(0, 760, 170, 12), heap(664, 200, 11, 1.12)]
    b += [lying(150, 236, grid(4, 4, 34, TILE)), lying(328, 236, grid(1, 1, 34, TILE2))]
    b += [person('alice', 470, 352, 1.3, -1, 14)]
    b += [f'<g transform="translate(374 262)"><path d="M0 8 h84 l-8 9 h-68 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>'+''.join(f'<rect x="{8+i*23}" y="-3" width="22" height="10" fill="{TILE}" stroke="{INK}" stroke-width="1.2"/>' for i in range(3))+'<rect x="77" y="-3" width="0" height="10"/></g>', text(416, 246, '3', 30, RED, 'middle', BOLD)]
    b += [renna(108, 346, 1.2, 1, -12), person('oliver', 572, 356, 1.2, -1, -60), person('abel', 700, 356, 1.04, -1, -60), cat(300, 356, .8)]
    save('3-tray.svg', 760, 380, b, 'A floor of sixteen tiles and a floor of one lie in the grass; Alice holds a tray for four with three tiles on it; the floor layer kneels and looks at the tray; Oliver, the professor and the heap with the board 11 are behind them')

    # ---- 4: sixteen pairs, thirteen chairs
    b = []
    X, Y, U = 74, 52, 72
    for a in range(4):
        b += [text(X+a*U+U/2, 36, a, 24, BLUE, 'middle', BOLD), text(48, Y+a*U+U/2+8, a, 24, RED, 'middle', BOLD)]
        for v in range(4):
            k = (5*a-v) % 13
            b += [f'<rect x="{X+a*U}" y="{Y+v*U}" width="{U}" height="{U}" fill="{GOLD if k == 0 else "#fff"}" stroke="{INK}" stroke-width="1.6"/>', text(X+a*U+U/2, Y+v*U+U/2+10, k, 29, INK, 'middle', BOLD)]
    b += [text(28, 36, 'v', 24, RED, 'middle', 'font-style="italic"'), text(60, 24, 'u', 24, BLUE, 'middle', 'font-style="italic"')]
    cx, cy, R = 560, 196, 122
    b += [f'<circle cx="{cx}" cy="{cy}" r="82" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', text(cx, cy+10, '5u - v', 29, PAPER, 'middle', BOLD)]
    for k in range(13):
        x, y = cx+R*sin(2*pi*k/13), cy-R*cos(2*pi*k/13)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{24 if k == 0 else 20}" fill="{GOLD if k == 0 else "#fff"}" stroke="{INK}" stroke-width="{2.6 if k == 0 else 1.5}"/>', text(x, y+8, k, 23, INK, 'middle', BOLD)]
    b += [text(cx, 28, '(0,0)   (3,2)', 24, RED, 'middle', BOLD)]
    save('4-chairs.svg', 760, 360, b, 'Left a square of sixteen boxes for u and v from 0 to 3 with the numbers 5u - v counted by thirteen; the 0 stands in the box (0,0) and in the box (3,2); right a round table with thirteen chairs, and both pairs want chair 0')

    # ---- the still picture of the play
    b = [grid(4, 4, 30, TILE, 40, 52), grid(2, 2, 30, TILE2, 178, 112), text(284, 92, '21', 50, INK, 'middle', BOLD), grid(1, 1, 30, '#fff', 268, 118, 2.6), text(180, 34, '21 = 16 + 4 + 1', 24, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 196, b, 'A floor of sixteen tiles, a floor of four tiles, and one tile that is left over from 21')
