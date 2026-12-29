"""The pictures of T1 6.5: seven tiles as four floors on the edge of the well, the five loads that lie down, and the four dances."""
from math import cos, radians, sin

from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, person, save, text

SKY, TILE, TILE2, STONE = '#dcebf0', '#d98a5b', '#7fa8c4', '#d3cabb'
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


def board(x, y, n, s=1.0):
    return f'<rect x="{x-24*s:.1f}" y="{y-18*s:.1f}" width="{48*s:.1f}" height="{36*s:.1f}" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x, y+9*s, n, 27*s, INK, 'middle', BOLD)


def shoes(x, y):
    """Two dancing shoes, the sign for the first floor."""
    return ''.join(f'<g transform="translate({x+d} {y}) rotate({r})"><path d="M-7 -20 C-9 -8 -9 8 0 20 C9 8 9 -8 7 -20 C3 -26 -3 -26 -7 -20 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-12" rx="4" ry="7" fill="{PAPER}"/></g>' for d, r in ((-12, -10), (12, 12)))


def note(x, y):
    """A note, the sign for the band."""
    return f'<path d="M{x-8} {y+16} V{y-20} L{x+16} {y-26} V{y+10}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><ellipse cx="{x-15}" cy="{y+17}" rx="8.5" ry="6.5" fill="{INK}"/><ellipse cx="{x+9}" cy="{y+11}" rx="8.5" ry="6.5" fill="{INK}"/>'


def cake(x, y):
    return f'<path d="M{x-22} {y+16} V{y-6} H{x+22} V{y+16} Z" fill="#b9784a" stroke="{INK}" stroke-width="1.6"/><path d="M{x-23} {y-6} C{x-23} {y-18} {x+23} {y-18} {x+23} {y-6} q-6 9 -11 0 q-6 9 -12 0 q-6 9 -12 0 q-5 9 -11 0" fill="#fff" stroke="{INK}" stroke-width="1.5"/><circle cx="{x}" cy="{y-20}" r="5" fill="{RED}" stroke="{INK}"/>'


def chair(x, y):
    return f'<path d="M{x-14} {y+20} V{y-24} M{x-14} {y} H{x+14} V{y+20}" fill="none" stroke="{WOOD}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x-14} {y-18} h2 M{x-14} {y-10} h2" stroke="{INK}"/>'


def plan(x, y, sides, u, cols, g=8):
    """The first floor on top, the others in a row below; (x, y) is the upper middle."""
    a, rest = sides[0], [t for t in sides[1:] if t]
    b = grid(a, a, u, cols[0], x-a*u/2, y)
    x0 = x-(sum(rest)*u+g*(len(rest)-1))/2
    for t, c in zip(rest, cols[1:], strict=False): b += grid(t, t, u, c, x0, y+a*u+g); x0 += t*u+g
    return b


if __name__ == '__main__':
    # ---- 1: seven tiles on the edge of the well
    b = [f'<rect width="760" height="430" fill="{SKY}"/><rect y="150" width="760" height="280" fill="#cfc3aa"/>']
    for x, w, h, c in ((0, 120, 118, '#e6cdb0'), (120, 96, 142, '#dfe3d6'), (216, 118, 110, '#efe2c4'), (334, 100, 134, '#e6cdb0'), (434, 120, 114, '#dfe3d6'), (554, 92, 140, '#f0d7c0'), (646, 114, 112, '#efe2c4')):
        b += [f'<rect x="{x}" y="{152-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'+''.join(f'<rect x="{x+w*k-10:.0f}" y="{152-h+26}" width="20" height="28" fill="#9db4bd" stroke="{INK}"/>' for k in (.28, .72))]
    b += [person(('alice', dict(coat='#c9566b', hair='#4b3425')), 262, 326, 1.42, -1, -30), renna(424, 330, 1.34, -1, -64, up=True), person('oliver', 560, 322, 1.36, -1, -34), person('alice', 652, 322, 1.36, -1, 10)]
    b += [f'<rect x="0" y="236" width="760" height="104" fill="{STONE}" stroke="{INK}" stroke-width="2"/><rect x="0" y="340" width="760" height="90" fill="#b7ad9d" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M{x} 340 V430" stroke="{INK}" stroke-width="1"/>' for x in (292, 456, 610)]
    b += [grid(2, 2, 43, TILE, 100, 245)]+[grid(1, 1, 43, c, x-21.5, 267) for x, c in ((374, TILE2), (533, CORN), (686, LEAF))]
    b += [shoes(143, 384), note(374, 386), cake(533, 392), chair(686, 386)]
    save('1-seven.svg', 760, 430, b, 'On the broad edge of the well lie seven tiles as one floor of two by two and three single tiles; below them on the stone the signs of a pair of shoes, a note, a cake and a chair; behind the edge the girl in the red dress, the floor layer, Oliver and Alice')

    # ---- 2: the five loads lie down
    b = [f'<rect width="760" height="420" fill="#cfc3aa"/><rect width="760" height="150" fill="{SKY}"/><path d="M560 150 V20 H752 V150 Z" fill="#a56a50" stroke="{INK}" stroke-width="2"/><path d="M596 150 V84 C596 40 716 40 716 84 V150 Z" fill="#4a352c" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{x}" y="{150-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'+''.join(f'<rect x="{x+w*k-10:.0f}" y="{150-h+22}" width="20" height="28" fill="#9db4bd" stroke="{INK}"/>' for k in (.28, .72)) for x, w, h, c in ((0, 140, 96, '#e6cdb0'), (140, 128, 120, '#dfe3d6'), (268, 150, 92, '#efe2c4'), (418, 142, 112, '#f0d7c0'))]
    P = [TILE, TILE2, CORN, LEAF]
    for x, n, s in ((62, 7, (2, 1, 1, 1)), (160, 11, (3, 1, 1, 0)), (270, 15, (3, 2, 1, 1)), (388, 21, (4, 2, 1, 0)), (524, 28, (4, 2, 2, 2))): b += [board(x, 196, n, .96), plan(x, 230, s, 21, P)]
    b += [f'<g transform="translate(700 398)"><path d="M-74 -44 H-10 L-20 -14 H-62 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -42 L18 -60" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/><circle cx="-56" cy="-8" r="11" fill="none" stroke="{INK}" stroke-width="4"/><path d="M-20 -16 V2" stroke="{WOOD}" stroke-width="5"/></g>']
    b += [person(('clara', dict(coat='#8a4b3a', hair='#5a3a28')), 722, 400, 1.42, -1, 30)]
    save('2-loads.svg', 760, 420, b, 'The market place in the morning; the loads 7, 11, 15, 21 and 28 lie as four square floors each, 11 and 21 have one empty floor; the tile maker with an empty barrow stands in front of the gate of the kiln')

    # ---- 3: the four dances
    b = ['<rect width="760" height="592" fill="#efe7d3"/>']
    up, low = ('10', '5', '2', '0'), ('1', '−1', '−1', '0')
    D = [((0, 1), (1, 1), (2, 1), (3, 1)), ((1, 1), (0, -1), (3, 1), (2, -1)), ((2, 1), (3, -1), (0, -1), (1, 1)), ((3, 1), (2, 1), (1, -1), (0, -1))]
    for k, (d, r) in enumerate(zip(D, ('3', '−15', '−12', '−3'), strict=False)):
        x, y = 14+(k % 2)*372, 14+(k//2)*204
        b += [f'<rect x="{x}" y="{y}" width="360" height="192" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
        b += [f'<line x1="{x+38+i*64}" y1="{y+42}" x2="{x+38+j*64}" y2="{y+150}" stroke="{RED if s < 0 else INK}" stroke-width="{5}"/>' for i, (j, s) in enumerate(d)]
        for i in range(4):
            b += [f'<circle cx="{x+38+i*64}" cy="{y+42}" r="25" fill="{TILE}" stroke="{INK}" stroke-width="1.8"/>', text(x+38+i*64, y+51, up[i], 27, INK, 'middle', BOLD)]
            b += [f'<circle cx="{x+38+i*64}" cy="{y+150}" r="25" fill="{TILE2}" stroke="{INK}" stroke-width="1.8"/>', text(x+38+i*64, y+159, low[i], 27, INK, 'middle', BOLD)]
        b += [f'<rect x="{x+276}" y="{y+68}" width="74" height="54" rx="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>', text(x+313, y+106, r, 31, INK, 'middle', BOLD)]
    for x, n, c in ((90, 1, TILE), (258, 5, TILE2), (462, 4, CORN), (650, 1, LEAF)): b += [grid(n, n, 25, c, x-n*12.5, 578-n*25), text(x-n*12.5-18, 578, n, 30, INK, 'middle', BOLD)]
    save('3-dance.svg', 760, 592, b, 'Four dances; in each one the numbers 10, 5, 2 and 0 are joined to 1, minus 1, minus 1 and 0 in another way, with black lines for plus and red lines for minus; the results are 3, minus 15, minus 12 and minus 3; below are the floors with the sides 1, 5, 4 and 1')

    # ---- the still picture of the play
    b = [grid(3, 3, 34, TILE, 10, 50), grid(3, 3, 34, TILE2, 122, 50), grid(2, 2, 34, CORN, 234, 84), grid(1, 1, 34, LEAF, 312, 118), board(180, 24, 23, .95)]
    save('play-still.svg', 360, 170, b, 'The load of 23 as four floors: two of three by three, one of two by two and a single tile')
