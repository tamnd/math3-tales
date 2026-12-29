"""The pictures of D1 3.1. The numbers on the stones and the ways down to them are computed."""
from itertools import product
from math import comb

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

STONE, EDGE, SEA, SKY = '#ded5c2', '#8c8274', '#a9cfdd', '#e6f1f5'


def xabrisk(x, y, s=1.0, look=1, arm=20):
    """The skipper of the tug: a red coat with brass buttons, a flat cap and a black moustache."""
    g = person(('officer', dict(h=142, coat='#a63d2f', hair='#2b2a2e', legs='#3b3a36')), 0, 0, 1, 1, arm)
    beard = '<path d="M1 -116 C4 -121 8 -120 10 -117 C12 -120 17 -120 20 -114 C14 -112 6 -112 1 -116 Z" fill="#2b2a2e"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{beard}</g>'


def pelandrisk(x, y, s=1.0, look=1, broom=True):
    """She has the broom boat: a green dress, an apron, a straw hat and a long broom."""
    g = person(('nell', dict(h=130, coat='#5b7a6a', hair='#b9b3a8', legs='#3b3a36')), 0, 0, 1, 1, -28)
    hat = f'<ellipse cx="0" cy="-123" rx="27" ry="6" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -124 C-14 -144 14 -144 14 -124 Z" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -127 H14" stroke="{GREEN}" stroke-width="4"/>'
    stick = broom*f'<path d="M40 -128 L48 -16" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><path d="M41 -20 H55 L64 0 H36 Z" fill="#d9b25a" stroke="#8a6a2c" stroke-width="1.6"/><path d="M45 -18 L43 -1 M50 -18 L52 -1" stroke="#8a6a2c" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{stick}{g}{hat}</g>'


def clerk(x, y, s=1.0, look=1, arm=(32, -66)):
    """The clerk of the town hall, who signs for the mayor."""
    (ax, ay), c, skin = arm, '#2b2a2e', '#f0cba8'
    g = f'<path d="M-7 -20 V-3 H0 M7 -20 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -89 H10 L13 -18 H-13 Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    g += f'<path d="M2 -94 L10 -94 L6 -77 Z" fill="#fff"/><path d="M-13 -85 L12 -34" stroke="{GOLD}" stroke-width="4"/><path d="M6 -84 L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 -84 L{ax} {ay}" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{skin}"/>'
    g += f'<circle cx="0" cy="-111" r="15" fill="{skin}"/><path d="M-15 -106 C-19 -115 -16 -121 -9 -121 C-8 -115 -9 -109 -15 -106 Z" fill="#b9a27a"/><path d="M-9 -123 q8 -5 16 -1" fill="none" stroke="#b9a27a" stroke-width="2"/>'
    g += f'<circle cx="5" cy="-112" r="1.7" fill="{INK}"/><circle cx="11" cy="-112" r="1.7" fill="{INK}"/><path d="M4 -105 q4 1 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def child(x, y, c, hair, s=.62, look=1, arm=60):
    return person(('oliver', dict(h=92, coat=c, hair=hair, legs='#4a4a55')), x, y, s, look, arm)


def stone(x, y, w, h, s='', size=20, fill=STONE, c=INK, edge=EDGE):
    """One stone of a drawn stair; (x, y) is its middle."""
    g = f'<rect x="{x-w/2+2:.1f}" y="{y-h/2+2:.1f}" width="{w-4:.1f}" height="{h-4:.1f}" rx="7" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>'
    return g + (text(x, y+size*.35, s, size, c) if s != '' else '')


def at(n, k, x0, y0, w, h):
    return x0+(k-n/2)*w, y0+n*h


def spots(m):
    """The stones of the first m steps, each as (step, stone)."""
    return [(n, k) for n in range(m) for k in range(n+1)]


def ways(n, k):
    """All ways down to stone k of step n, as rows of 0 (left) and 1 (right)."""
    return [p for p in product((0, 1), repeat=n) if sum(p) == k]


def trail(p, *a):
    k, pts = 0, [at(0, 0, *a)]
    for n, d in enumerate(p, 1):
        k += d; pts.append(at(n, k, *a))
    return pts


def path(pts, c=RED, w=4):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


# the crew of Figure 4, in the order of the list: 1 = in the boat, a hop to the right
CREW = (0, 1, 0, 1, 0, 0, 1, 0, 0, 1)

if __name__ == '__main__':
    # ---- 1: the great stair, seen from the water
    b = [f'<rect width="800" height="540" fill="{SKY}"/><path d="M0 150 C120 120 250 118 330 128 H470 C560 116 690 122 800 150 V540 H0 Z" fill="#c9d3ac"/>']
    b += [f'<rect x="{x}" y="{y}" width="{w}" height="{126-y}" fill="{c}" stroke="{EDGE}"/><path d="M{x-6} {y} L{x+w/2} {y-r} L{x+w+6} {y} Z" fill="{t}" stroke="{EDGE}"/>' for x, y, w, r, c, t in ((40, 70, 62, 26, '#efe3cd', '#a5563b'), (112, 84, 70, 24, '#e3d3bd', '#8d6a52'), (620, 80, 74, 26, '#efe3cd', '#8d6a52'), (704, 66, 60, 28, '#e3d3bd', '#a5563b'))]
    b += [f'<rect x="262" y="36" width="276" height="92" fill="#f3ead6" stroke="{EDGE}" stroke-width="2"/><path d="M250 36 L400 4 L550 36 Z" fill="#a5563b" stroke="{EDGE}" stroke-width="2"/><rect x="378" y="66" width="44" height="62" fill="#6d4f30"/><circle cx="414" cy="98" r="3" fill="{GOLD}"/>']
    b += [f'<rect x="{x}" y="58" width="26" height="38" fill="#cfe0e8" stroke="{EDGE}" stroke-width="2"/><path d="M{x+13} 58 V96 M{x} 77 H{x+26}" stroke="{EDGE}"/>' for x in (282, 328, 446, 492)]
    y, rows = 128, []
    for n in range(10):
        h = 23+2.2*n; rows.append((y, h)); y += h+8
    b += [f'<rect y="{rows[9][0]-4:.1f}" width="800" height="200" fill="{SEA}"/>']
    for n, (y, h) in enumerate(rows):
        for k in range(n+1):
            x, w = 400+(k-n/2)*76, 76
            wet = n == 9
            b += [f'<g opacity="{.45 if wet else 1}"><rect x="{x-w/2+1.5:.1f}" y="{y:.1f}" width="{w-3}" height="{h:.1f}" rx="5" fill="{"#8fb3bd" if wet else STONE}" stroke="{EDGE}" stroke-width="1.3"/><rect x="{x-w/2+1.5:.1f}" y="{y+h:.1f}" width="{w-3}" height="8" fill="#a89c86" stroke="{EDGE}" stroke-width="1"/></g>']
            if n < 5: b += [text(x, y+h*.5+7, comb(n, k), 19, '#5a5348')]
    def on(n, k, d=0): return 400+(k-n/2)*76+d, rows[n][0]+rows[n][1]*.8
    b += [pelandrisk(*on(0, 0, -44), .5, 1), person('abel', *on(1, 1, 60), .52, -1)]
    b += [child(*on(3, 0, -2), '#7a9a4a', '#5a3a22', .56, -1), child(*on(4, 4, 14), '#8a5a9a', '#c79a2b', .56, 1), child(*on(6, 1), '#c2703a', '#2f2320', .6, 1, 80), child(*on(7, 6), '#3b7f8f', '#a8492e', .6, -1, 80)]
    x, y = on(5, 2)
    b += [f'<g transform="translate({x+4:.0f} {y-2:.0f}) rotate(24)">{clerk(0, 0, .58, 1, (40, -44))}</g>', person('oliver', *on(5, 3, 10), .66, -1, 70), person('alice', *on(6, 5), .7, -1), cat(*on(7, 3), .7)]
    b += [f'<path d="M{x} {y} q8 -6 16 0 t16 0" fill="none" stroke="#fff" stroke-width="2.4"/>' for x, y in ((20, 516), (150, 528), (330, 522), (520, 530), (700, 514), (30, 486), (748, 490))]
    save('1-stair.svg', 800, 540, b, 'A wide stair in the shape of a triangle behind the town hall. Each step has one stone more than the step above it, and the last one is in the water. The first five steps have numbers, and the others are smooth. Children hop, and the clerk of the town hall looks at a stone')

    # ---- 2: the six ways to the middle of step four
    b = []
    for i, p in enumerate(ways(4, 2)):
        a = (68+132*i, 30, 24, 34)
        b += [stone(*at(n, k, *a), 24, 28, comb(n, k) if (n, k) == (4, 2) else '', 16, '#f3dfa6' if (n, k) == (4, 2) else STONE) for n in range(5) for k in range(n+1)]
        pts = trail(p, *a); b += [path(pts[:-1]+[(pts[-1][0], pts[-1][1]-12)]), f'<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="5" fill="{RED}"/>']
        b += [arrow(*((u-6, 194, u+6, 210) if d else (u+6, 194, u-6, 210)), BLUE if d else GREEN, 3, 8) for u, d in ((a[0]+(j-1.5)*24, d) for j, d in enumerate(p))]
    save('1-six.svg', 804, 222, b, 'Six small stairs with five steps. On each one a red line goes from the top stone to the middle stone of the last step, and each time in another way. Below each one are four arrows, two to the left and two to the right')

    # ---- 3: the last hop
    b, a = [], (258, 34, 84, 62)
    for n, k in spots(6):
        f = {(5, 2): '#f3dfa6', (4, 1): '#cfe3d2', (4, 2): '#cfdcf5'}.get((n, k), STONE)
        b += [stone(*at(n, k, *a), 84, 56, comb(n, k) if n < 5 else '', 26, f)]
    (x1, y1), (x2, y2), (x, y) = at(4, 1, *a), at(4, 2, *a), at(5, 2, *a)
    b += [arrow(x1+14, y1+14, x-12, y-18, GREEN, 5, 14), arrow(x2-14, y2+14, x+12, y-18, BLUE, 5, 14), cat(x, y+25, .72)]
    b += [text(590, 160, '4', 60, GREEN), text(654, 156, '+', 44), text(718, 160, '6', 60, BLUE), line(560, 186, 748, 186, INK, 2.5), text(654, 252, '10', 64)]
    save('1-last-hop.svg', 810, 384, b, 'A stair with six steps. The cat lies on the third stone of the last step. A green arrow comes to it from the stone with the 4, and a blue one from the stone with the 6. Beside it stand a 4, a 6 and their sum 10')

    # ---- 4: a crew is a way
    b, a = [], (500, 28, 56, 45)
    on = {(n, sum(CREW[:n])) for n in range(11)}
    for n, k in spots(11):
        f = '#f3dfa6' if (n, k) == (10, 4) else '#f4d3c4' if (n, k) in on else '#cfe0f5' if (n, k) in ((9, 3), (9, 4)) else STONE
        b += [stone(*at(n, k, *a), 56, 41, '', 18, f)]
    b += [f'<g opacity=".5">{path(trail(CREW, *a), RED, 5)}</g>'] + [text(*(u+v for u, v in zip(at(n, k, *a), (0, 6.3), strict=True)), comb(n, k), 18) for n in range(11) for k in range(n+1)]
    for n, d in enumerate(CREW, 1):
        y = 28+45*n-18; b += [f'<circle cx="40" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', text(40, y+5.5, n, 16), arrow(*((66, y-8, 90, y+8) if d else (90, y-8, 66, y+8)), BLUE if d else GREEN, 4, 11)]
        if d: b += [f'<path d="M108 {y-2} H164 L154 {y+11} H118 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="136" cy="{y-9}" r="6" fill="#f0cba8" stroke="{INK}" stroke-width="1"/>']
    save('1-crew.svg', 810, 506, b, 'The stair down to step ten with all its numbers. On the left stand the numbers 1 to 10 for the ten people. Each one has an arrow, and the numbers 2, 4, 7 and 10 have an arrow to the right and a boat. The red way of this crew goes over the 84 to the stone with the 210')

    # ---- the play, before it starts
    b, a = [f'<rect width="418" height="250" fill="{SKY}"/>'], (209, 30, 62, 47)
    for n, k in spots(5):
        b += [stone(*at(n, k, *a), 62, 43, '', 18, '#f3dfa6' if (n, k) == (4, 2) else STONE)]
    b += [path(trail((0, 1, 1), *a), RED, 5), cat(209, 234, .62), f'<circle cx="{at(3, 2, *a)[0]}" cy="{at(3, 2, *a)[1]}" r="9" fill="{RED}"/>', text(60, 60, '?', 44, RED)]
    save('play-still.svg', 418, 250, b, 'A stair with five steps. A red line has come down three steps, and the cat lies in the middle of the last one')
