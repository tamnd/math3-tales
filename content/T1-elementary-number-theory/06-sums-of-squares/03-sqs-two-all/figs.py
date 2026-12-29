"""The pictures of T1 6.3: the piper and the trumpet, four squares corner to corner in two ways, and five wagons that drive away."""
from math import cos, pi, radians, sin

from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, arrow, cat, person, save, text

SKY, GRASS, GRASS2, TILE, TILE2, SAIL = '#dcebf0', '#9dbb7d', '#86a868', '#d98a5b', '#7fa8c4', '#e9e0c8'
LEAF, CORN = '#a9c48a', '#e8c25a'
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


def green(w, h, top):
    return [f'<rect width="{w}" height="{h}" fill="{SKY}"/><path d="M0 {top} C{w*.16} {top-62} {w*.3} {top-70} {w*.46} {top-14} C{w*.6} {top-86} {w*.82} {top-104} {w} {top-34} V{h} H0 Z" fill="{GRASS2}"/><rect y="{top}" width="{w}" height="{h-top}" fill="{GRASS}"/>']


def fence(x0, x1, y, n):
    d = (x1-x0)/n
    return f'<path d="M{x0} {y-34} H{x1} M{x0} {y-18} H{x1}" stroke="{WOOD}" stroke-width="4"/>'+''.join(f'<path d="M{x0+i*d:.1f} {y} V{y-44}" stroke="{WOOD}" stroke-width="6"/>' for i in range(n+1))


def wagon(x, y, n, s=1.0, c=TILE, look=1, girl=False):
    """A wagon with tiles, a board and a horse; (x, y) is the ground under its middle. look: the way it drives."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += ''.join(f'<rect x="{-46+i*19}" y="{-52-j*8}" width="18" height="8" fill="{c}" stroke="{INK}" stroke-width="1"/>' for i in range(4) for j in range(min(4, 1+(n+2*i) % 5)))
    g += f'<rect x="-56" y="-44" width="104" height="20" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/><path d="M48 -30 H92" stroke="{WOOD}" stroke-width="4"/>'
    for u in (-34, 28): g += f'<circle cx="{u}" cy="-15" r="15" fill="none" stroke="{INK}" stroke-width="3.4"/>'+''.join(f'<path d="M{u} -15 l{13*cos(k*pi/3):.1f} {13*sin(k*pi/3):.1f}" stroke="{INK}" stroke-width="1.6"/>' for k in range(6))
    g += f'<g fill="#7a5a43" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"><path d="M84 -24 V0 H90 L92 -22 M120 -24 L122 0 H128 L128 -26"/><path d="M80 -44 C92 -52 112 -50 124 -46 L136 -68 L142 -76 L144 -68 L158 -56 L154 -49 L144 -54 L132 -26 C116 -20 96 -20 84 -24 C78 -30 76 -38 80 -44 Z"/></g><path d="M80 -42 q-8 10 -4 22 M134 -66 L124 -46" stroke="{INK}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
    if girl: g += f'<path d="M-56 -46 h-8 v18" stroke="#4a5b7d" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-60 -76 L-68 -44 H-46 L-50 -76 Z" fill="#c9566b" stroke="{INK}"/><circle cx="-56" cy="-86" r="10" fill="{SKIN}"/><path d="M-67 -84 C-70 -102 -44 -102 -45 -84 L-42 -70 L-48 -74 C-46 -92 -58 -92 -62 -92 Z" fill="#4b3425"/><circle cx="-61" cy="-85" r="1.4" fill="{INK}"/>'
    t = f'<g transform="translate({x-4*s*look:.1f} {y-34*s:.1f})"><rect x="{-17*s:.1f}" y="{-15*s:.1f}" width="{34*s:.1f}" height="{25*s:.1f}" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>{text(0, 6*s, n, 21*s, INK, "middle", BOLD)}</g>'
    return g+'</g>'+t


if __name__ == '__main__':
    # ---- 1: the quarrel
    b = [*green(760, 400, 150), fence(0, 760, 188, 12)]
    b += [wagon(176, 238, 13, 1.0, TILE, 1), wagon(560, 238, 13, 1.0, TILE2, -1)]
    b += [person(('bernard', dict(coat='#3f6b52', hair='#a5552f')), 262, 378, 1.36, 1, -34)]
    b += [f'<g transform="translate(276 268)"><path d="M-2 -16 L-26 -64 M6 -18 L-6 -72 M12 -18 L14 -66" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M-2 -16 L-26 -64 M6 -18 L-6 -72 M12 -18 L14 -66" stroke="{WOOD}" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="8" cy="2" rx="27" ry="20" fill="#b0413e" stroke="{INK}" stroke-width="1.6"/><path d="M-8 -14 L4 20 M10 -18 L20 17 M-16 6 L32 -6" stroke="{GOLD}" stroke-width="2"/><path d="M28 12 L46 44" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>']
    b += [person(('clara', dict(coat='#4b5b8c', hair='#3c2e26')), 498, 378, 1.36, -1, 20)]
    b += [f'<g transform="translate(436 262) rotate(-8)"><path d="M-46 -17 C-34 -8 -28 -5 -14 -4 H36 V4 H-14 C-28 5 -34 8 -46 17 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><rect x="-8" y="-12" width="28" height="24" rx="10" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M-2 -12 v-7 M6 -12 v-7 M14 -12 v-7" stroke="{INK}" stroke-width="3"/></g>']
    b += [f'<path d="M296 108 h54 v42 h-34 l-16 16 v-16 h-4 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(323, 140, 1, 32, RED, 'middle', BOLD), f'<path d="M466 104 h-62 v46 h40 l18 16 v-16 h4 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(435, 138, 16, 32, RED, 'middle', BOLD)]
    b += [renna(620, 386, 1.0, -1, -50), person('oliver', 98, 392, 1.1, 1, -40), person('alice', 166, 396, 1.1, 1, -60), cat(380, 388, .9)]
    save('1-band.svg', 760, 400, b, 'A man with a bagpipe and a woman with a trumpet quarrel; over him stands a 1, over her a 16; behind them two wagons with the board 13; the floor layer kneels at the side, Oliver, Alice and the cat listen')

    # ---- 2: corner to corner
    u, b = 21, []
    C = {6: TILE, 4: TILE2, 3: LEAF, 2: CORN}
    for (p, q), (r, s), y in (((6, 2), (4, 3), 44), ((4, 3), (6, 2), 292)):
        w = p+q
        x0, x1, x2 = 28, 28+w*u+34, 494
        b += [f'<rect x="{x0}" y="{y}" width="{w*u}" height="{w*u}" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 4"/>', grid(p, p, u, C[p], x0, y), grid(q, q, u, C[q], x0+p*u, y+p*u)]
        b += [text(x0+(p+q/2)*u, y+p*u/2+9, p*q, 27, RED, 'middle', BOLD), text(x0+p*u/2, y+(p+q/2)*u+9, p*q, 27, RED, 'middle', BOLD)]
        b += [grid(r, r, u, C[r], x1, y), grid(s, s, u, C[s], x1+(r-s)*u if r == 4 else x1+r*u+12, y+r*u+12 if r == 4 else y)]
        b += [arrow(408, y+62, 470, y+62, RED, 5, 16)]
        # the gaps are filled with the tiles of the other two squares; those of the smaller square go last
        cells = [(p+i, j) for j in range(p) for i in range(q)]+[(i, p+j) for j in range(q) for i in range(p)]
        colour = [C[s]]*(s*s)+[C[r]]*(r*r) if r == 6 else [C[r]]*(r*r)+[C[s]]*(s*s)
        b += [grid(p, p, u, C[p], x2, y), grid(q, q, u, C[q], x2+p*u, y+p*u)]+[grid(1, 1, u, c, x2+i*u, y+j*u) for (i, j), c in zip(cells, colour, strict=False)]
        k = r-s
        b += [grid(k, k, u, colour[-1], x2+w*u+10, y+(w-k)*u)]
        b += [text(x0+w*u/2, y-12, f'{p} + {q} = {w}', 24, INK, 'middle', BOLD), text(x2+w*u/2, y-12, f'65 = {w*w} + {k*k}', 24, INK, 'middle', BOLD)]
    save('2-corners.svg', 760, 456, b, 'Above: the squares of six and two stand corner to corner in a square of eight, two white gaps of twelve tiles are filled from the squares of four and three, and one tile is left. Below: the squares of four and three stand corner to corner in a square of seven, the gaps are twelve tiles again, and a square of four is left')

    # ---- 3: the wagons leave
    b = ['<rect width="760" height="400" fill="#39466b"/><rect y="90" width="760" height="70" fill="#8a6a7e" opacity=".55"/><rect y="130" width="760" height="40" fill="#d08a63" opacity=".6"/>']
    b += ['<path d="M0 170 C120 104 230 98 350 158 C460 84 620 70 760 138 V400 H0 Z" fill="#3f5546"/>', '<rect y="250" width="760" height="150" fill="#56704f"/>']
    b += ['<path d="M800 326 C640 300 540 284 420 254 C330 230 250 226 160 200 C100 184 60 180 -20 176" fill="none" stroke="#a08e72" stroke-width="22" stroke-linecap="round"/>']
    for n, x, y, s, c in ((28, 74, 184, .32, TILE), (21, 150, 202, .4, TILE2), (15, 246, 226, .5, TILE), (11, 372, 256, .66, TILE2), (7, 548, 304, .92, TILE)):
        b += [wagon(x, y, n, s, c, -1, girl=n == 7)]
    b += [fence(0, 330, 372, 5), f'<g transform="translate(196 334)"><ellipse cx="0" cy="2" rx="42" ry="9" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-32 0 V-24 C-32 -32 32 -32 32 -24 V0 C32 9 -32 9 -32 0 Z" fill="#f3e3c2" stroke="{INK}" stroke-width="1.4"/><path d="M-32 -22 C-28 -10 -22 -10 -18 -18 C-12 -6 -4 -6 0 -16 C6 -4 14 -6 18 -17 C24 -8 30 -12 32 -22 C32 -32 -32 -32 -32 -22 Z" fill="#c9566b"/></g>']
    b += [person('alice', 634, 394, 1.0, -1, -60), person('oliver', 688, 392, 1.0, -1, -62), renna(738, 390, 1.0, -1, -70, up=True), cat(86, 390, .85)]
    save('3-wagons.svg', 760, 400, b, 'Dusk; five wagons with the boards 7, 11, 15, 21 and 28 drive away on a road to the hills, a girl sits on the back of the last one; a cake stands on the fence, and Alice, Oliver and the floor layer look after the wagons')

    # ---- the still picture of the play
    u = 19
    b = [f'<rect x="20" y="22" width="{8*u}" height="{8*u}" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 4"/>', grid(6, 6, u, TILE, 20, 22), grid(2, 2, u, CORN, 20+6*u, 22+6*u), grid(4, 4, u, TILE2, 200, 22), grid(3, 3, u, LEAF, 288, 22), text(268, 150, '13 × 5 = 65', 25, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 194, b, 'A square of six and a square of two stand corner to corner with two white gaps; beside them a square of four and a square of three')
