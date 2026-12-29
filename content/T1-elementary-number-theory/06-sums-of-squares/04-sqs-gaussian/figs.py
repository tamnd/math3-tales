"""The pictures of T1 6.4: the town with its house numbers, the slanting horse that comes to five, and the well with the five villages."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, arrow, cat, person, save, text

SKY, GRASS, GRASS2, TILE, TILE2, SAIL = '#dcebf0', '#9dbb7d', '#86a868', '#d98a5b', '#7fa8c4', '#e9e0c8'
BOLD = 'font-weight="700"'
HOUSES = ['#efe2c4', '#e6cdb0', '#dfe3d6', '#f0d7c0']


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


def horse(x, y, s=1.0, look=1, man=False, c='#7a5a43'):
    """A short, wide horse; (x, y) is the ground under its middle. man: the postman sits on it."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><g fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"><path d="M-30 -26 V0 H-22 L-19 -24 M20 -26 L22 0 H30 L29 -28"/><path d="M-36 -52 C-24 -62 10 -60 24 -54 L38 -78 L45 -88 L48 -78 L64 -64 L60 -55 L48 -61 L34 -30 C16 -20 -18 -20 -32 -28 C-40 -34 -42 -46 -36 -52 Z"/></g>'
    g += f'<path d="M-37 -50 q-11 12 -6 30 M37 -78 L24 -54" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="50" cy="-71" r="1.8" fill="{INK}"/>'
    if man: g += f'<path d="M-2 -60 L6 -28 L14 -24" stroke="#3d4a63" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-12 -118 L-14 -56 H10 L8 -118 Z" fill="#3d5f8a" stroke="{INK}" stroke-width="1.3"/><path d="M4 -106 L30 -76" stroke="#3d5f8a" stroke-width="8" stroke-linecap="round"/><circle cx="31" cy="-75" r="4.6" fill="{SKIN}"/><path d="M-10 -112 L-22 -72" stroke="{WOOD}" stroke-width="3"/><rect x="-36" y="-76" width="26" height="20" rx="3" fill="{WOOD}" stroke="{INK}"/><circle cx="0" cy="-133" r="14" fill="{SKIN}"/><path d="M-15 -138 C-14 -152 14 -152 15 -140 L24 -137 V-134 H-15 Z" fill="#3d5f8a" stroke="{INK}"/><circle cx="5" cy="-133" r="1.6" fill="{INK}"/><circle cx="11" cy="-133" r="1.6" fill="{INK}"/><path d="M4 -125 h8" stroke="{INK}" stroke-width="1.6"/>'
    return g+'</g>'


def shoe(x, y, r=11, turn=0):
    """A horseshoe, the mark where the horse stops."""
    return f'<path transform="translate({x} {y}) rotate({turn})" d="M{-r*.7:.1f} {r*.8:.1f} C{-r*1.3:.1f} {-r*.4:.1f} {-r*.7:.1f} {-r} 0 {-r} C{r*.7:.1f} {-r} {r*1.3:.1f} {-r*.4:.1f} {r*.7:.1f} {r*.8:.1f}" fill="none" stroke="{RED}" stroke-width="{r*.42:.1f}" stroke-linecap="round"/>'


def stack(x, y, n, s=1.0, c=TILE):
    """A clean stack of n tiles in columns of seven with a board; (x, y) is the middle of its base."""
    k = -(-n//7)
    g = f'<g transform="translate({x} {y}) scale({s})">'+''.join(f'<rect x="{(i//7-k/2)*24:.1f}" y="{-8*(i % 7+1)}" width="23" height="8" fill="{c}" stroke="{INK}" stroke-width="1"/>' for i in range(n))
    return g+f'<rect x="-18" y="-86" width="36" height="25" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>{text(0, -66, n, 21, INK, "middle", BOLD)}</g>'


if __name__ == '__main__':
    # ---- 1: the town from above
    u, X, Y = 74, 380, 266
    b = ['<rect width="760" height="532" fill="#cfc3aa"/>']
    for a in range(-5, 6):
        for c in range(-3, 4):
            n = a*a+c*c
            if n: b += [f'<rect x="{X+a*u-29}" y="{Y-c*u-29}" width="58" height="58" rx="4" fill="{GOLD if n == 5 else HOUSES[(a+2*c) % 4]}" stroke="{INK}" stroke-width="{2.6 if n == 5 else 1.2}"/>', text(X+a*u, Y-c*u+10, n, 28, INK, 'middle', BOLD)]
    b += [f'<circle cx="{X}" cy="{Y}" r="28" fill="{BLUE}" stroke="{INK}" stroke-width="2"/><circle cx="{X}" cy="{Y}" r="20" fill="#cfe3ec" stroke="{INK}"/>', text(X, Y+10, 0, 28, INK, 'middle', BOLD)]
    save('1-town.svg', 760, 532, b, 'A town of straight streets and lanes from above, with a well in the middle that has the number 0; each house has the number street times street plus lane times lane; the eight houses with the number 5 are yellow')

    # ---- 2: the horse comes to five
    u, X, Y = 104, 92, 262
    b = ['<rect width="760" height="506" fill="#efe7d3"/>']
    b += [f'<path d="M{X+a*u} 20 V486" stroke="#cbbd9f" stroke-width="8"/>' for a in range(6)]+[f'<path d="M20 {Y-c*u} H740" stroke="{GOLD if c == 0 else "#cbbd9f"}" stroke-width="{16 if c == 0 else 8}"/>' for c in (-2, -1, 0, 1, 2)]
    P = [(0, 0), (2, 1), (4, 2), (5, 0)]
    b += [arrow(X+p[0]*u+(q[0]-p[0])*18, Y-p[1]*u-(q[1]-p[1])*18, X+q[0]*u-(q[0]-p[0])*18, Y-q[1]*u+(q[1]-p[1])*18, c, 7, 20) for p, q, c in ((P[0], P[1], RED), (P[1], P[2], RED), (P[2], P[3], BLUE))]
    b += [f'<circle cx="{X}" cy="{Y}" r="21" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>', text(X, Y+9, 0, 25, '#fff', 'middle', BOLD)]
    b += [f'<rect x="{X+x*u-23}" y="{Y-y*u-23}" width="46" height="46" rx="5" fill="{GOLD if y == 0 else "#fff"}" stroke="{INK}" stroke-width="2"/>'+text(X+x*u, Y-y*u+9, n, 25, INK, 'middle', BOLD) for (x, y), n in ((P[1], 5), (P[2], 20), (P[3], 25))]
    b += [text(X+a*u, Y+42, a, 25, INK, 'middle', BOLD) for a in range(1, 6)]
    b += [horse(236, 484, 1.16, 1, True), f'<g transform="translate({X+5*u+66} {Y-6})"><path d="M-14 0 L-10 24 H14 L18 0 Z" fill="{TILE}" stroke="{INK}" stroke-width="1.4"/><path d="M-6 0 V-16 M2 0 V-26 M10 0 V-14" stroke="#5d7a49" stroke-width="3"/><circle cx="-6" cy="-20" r="7" fill="{RED}"/><circle cx="2" cy="-31" r="8" fill="#c9566b"/><circle cx="11" cy="-18" r="7" fill="{RED}"/></g>']
    b += [person('alice', 392, 474, 1.1, -1, 20), person('oliver', 456, 476, 1.1, -1, -50)]
    save('2-five.svg', 760, 506, b, 'The main street with the blocks 1 to 5; two red slanting steps lead from the well to house 5 and to house 20, and a blue step after a quarter turn to the right leads down to block 5 of the main street; the postman on his short, wide horse, Alice and Oliver stand below')

    # ---- 3: the well in the evening
    b = ['<rect width="760" height="420" fill="#5d6a90"/><rect y="110" width="760" height="110" fill="#b98a86" opacity=".6"/>']
    for x, w, h, c in ((0, 104, 150, '#8c7f86'), (104, 88, 186, '#9d8b84'), (192, 110, 138, '#847b8a'), (302, 92, 172, '#94868a'), (394, 104, 146, '#8a7d80')):
        b += [f'<rect x="{x}" y="{252-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x-4} {252-h} L{x+w/2} {252-h-34} L{x+w+4} {252-h} Z" fill="#7a4f45" stroke="{INK}" stroke-width="1.4"/>']
        b += [f'<rect x="{x+w*k-11:.0f}" y="{252-h+28}" width="22" height="26" fill="#5f6e63" stroke="{INK}"/><path d="M{x+w*k:.0f} {252-h+28} v26" stroke="{INK}"/>' for k in (.28, .72)]
    b += ['<rect y="252" width="760" height="168" fill="#9c917f"/>', f'<path d="M520 252 V84 H750 V252 Z" fill="#a56a50" stroke="{INK}" stroke-width="2"/><path d="M572 252 V150 C572 112 698 112 698 150 V252 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M635 122 V252" stroke="{INK}" stroke-width="2"/><path d="M700 84 V26 H734 V84" fill="#8d5843" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="602" y="160" width="66" height="36" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(635, 187, 8, 27, INK, 'middle', BOLD)]
    b += [stack(x, 300, n, .74, c) for n, x, c in ((7, 487, TILE), (11, 527, TILE2), (15, 583, TILE), (21, 648, TILE2), (28, 717, TILE))]
    b += [f'<g transform="translate(330 352)"><path d="M-52 -50 V-126 M52 -50 V-126" stroke="{WOOD}" stroke-width="7"/><path d="M-70 -122 L0 -166 L70 -122 Z" fill="#7a4f45" stroke="{INK}" stroke-width="1.8"/><path d="M-58 -50 C-58 -34 58 -34 58 -50 L54 0 C40 14 -40 14 -54 0 Z" fill="#c9c1b2" stroke="{INK}" stroke-width="1.8"/><ellipse cx="0" cy="-50" rx="58" ry="14" fill="{BLUE}" stroke="{INK}" stroke-width="1.8"/><rect x="-22" y="-28" width="44" height="32" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>{text(0, -3, 0, 28, INK, "middle", BOLD)}</g>']
    b += [person('alice', 176, 396, 1.12, 1, -30), person('oliver', 112, 398, 1.12, 1, -70), renna(52, 398, 1.02, 1, -70, up=True)]
    b += [person(('alice', dict(coat='#c9566b', hair='#4b3425')), 452, 396, 1.06, -1, 40), f'<circle cx="418" cy="318" r="7" fill="{RED}" stroke="{INK}"/>', cat(256, 402, .9)]
    save('3-well.svg', 760, 420, b, 'Evening on the market place; a well with the board 0, behind it closed shutters and the gate of a kiln with the number 8; five stacks of tiles with the boards 7, 11, 15, 21 and 28; a girl in a red dress holds an apple and talks to Alice, Oliver and the floor layer')

    # ---- the still picture of the play
    u, X, Y = 44, 40, 142
    b = [f'<path d="M{X+a*u} 14 V186" stroke="#cbbd9f" stroke-width="4"/>' for a in range(7)]+[f'<path d="M14 {Y-c*u} H346" stroke="{GOLD if c == 0 else "#cbbd9f"}" stroke-width="{8 if c == 0 else 4}"/>' for c in (-1, 0, 1, 2)]
    b += [arrow(X, Y, X+2*u-8, Y-u+4, RED, 5, 14), arrow(X+2*u, Y-u, X+4*u-8, Y-2*u+4, RED, 5, 14), arrow(X+4*u, Y-2*u, X+5*u-4, Y-10, BLUE, 5, 14)]
    b += [shoe(X, Y, 11), shoe(X+2*u, Y-u, 11), shoe(X+4*u, Y-2*u, 11), shoe(X+5*u, Y+2, 11), text(X+5*u+26, Y+34, 5, 28, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 200, b, 'Two slanting steps of two and one, and a third step turned to the right, lead back to the main street at block 5')
