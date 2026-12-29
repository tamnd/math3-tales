"""The pictures of T1 3.6: the leaps, the gallery, gate 13 and the circle."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, cat, person, save, text

HILL, HILL2, ROCK, ROCK2, DARK, FLOOR = '#7f9a76', '#8fa888', '#9a9084', '#857b70', '#3a3532', '#b8ac98'


def gunn(x, y, s=1.0, look=1, arm=-50, sit=False):
    """Gunnakarr: long and thin, a brown smock, and a scarf of goat wool that goes around his neck many times."""
    a = radians(arm)
    ax, ay = 5+44*cos(a), -112-44*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if sit:
        g += f'<path d="M-16 -34 H20 M-10 -34 L-15 0 M14 -34 L19 0" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><g transform="translate(0 22)"><path d="M-2 -62 L28 -60 L30 -26 L38 -24" fill="none" stroke="#4f5a44" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        g += '<g><path d="M-5 -62 L-5 -3 L2 -3 M6 -62 L7 -3 L14 -3" fill="none" stroke="#4f5a44" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -122 L9 -122 L12 -56 L-12 -56 Z" fill="#8a6b45" stroke="#8a6b45" stroke-width="5" stroke-linejoin="round"/><path d="M-13 -78 H13" stroke="{INK}" stroke-width="3"/>'
    g += f'<line x1="5" y1="-112" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="10" stroke-linecap="round"/><line x1="5" y1="-112" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#8a6b45" stroke-width="7.5" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.4" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-154" rx="12" ry="15" fill="{SKIN}"/><path d="M-12 -152 C-17 -176 12 -180 14 -160 C6 -163 -4 -163 -12 -152 Z" fill="#b5722e"/><path d="M-6 -170 l-3 -9 l8 6 l2 -9 l5 8" fill="#b5722e"/>'
    g += ''.join(f'<rect x="{-17-i*1.4:.1f}" y="{-144+i*7}" width="{34+i*2.8:.1f}" height="8" rx="4" fill="{["#f1ead9", "#e2d6bd"][i % 2]}" stroke="#a89a7c" stroke-width="1"/>' for i in range(5))
    g += '<path d="M-15 -112 L-20 -80 L-10 -79 L-7 -110 Z" fill="#e2d6bd" stroke="#a89a7c" stroke-width="1"/>'
    return g+f'<circle cx="5" cy="-156" r="1.6" fill="{INK}"/><circle cx="11" cy="-156" r="1.6" fill="{INK}"/><path d="M5 -148 q3 -2 5 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g></g>'


def goat(x, y, s=1.0, look=1, c='#f4efe3', old=False):
    """A goat from the side, looking to the right; (x, y) is between its hooves."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-20 -22 V0 M-13 -22 V0 M12 -22 V0 M19 -22 V0" stroke="{INK}" stroke-width="5.4"/><path d="M-20 -22 V-3 M-13 -22 V-3 M12 -22 V-3 M19 -22 V-3" stroke="{c}" stroke-width="3.4"/>'
    g += f'<path d="M-24 -40 C-14 -46 8 -45 18 -42 L25 -58 L38 -52 L41 -46 L32 -43 C28 -32 26 -22 20 -19 C4 -15 -12 -16 -23 -20 C-29 -26 -28 -36 -24 -40 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
    g += f'<path d="M26 -57 C24 -68 18 -72 12 -72 M30 -56 C29 -67 24 -74 19 -77" fill="none" stroke="#8c7a5c" stroke-width="3.4" stroke-linecap="round"/><path d="M24 -54 l-9 3 l7 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M-26 -38 l-7 -7 l8 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="32" cy="-51" r="1.7" fill="{INK}"/>'
    return g+(f'<path d="M35 -45 L36 {-26 if old else -35} L31 -43 Z" fill="{"#d8d2c2" if old else c}" stroke="{INK}" stroke-width="1"/></g>')


def go(p, q, c=BLUE, r=14, w=2.6):
    """An arrow between two circles of radius r."""
    d = ((q[0]-p[0])**2+(q[1]-p[1])**2)**.5
    ux, uy = (q[0]-p[0])/d, (q[1]-p[1])/d
    return f'<path d="M{p[0]+ux*(r+1):.1f} {p[1]+uy*(r+1):.1f} L{q[0]-ux*(r+3):.1f} {q[1]-uy*(r+3):.1f}" stroke="{c}" stroke-width="{w}" fill="none" marker-end="url(#h{c[1:]})"/>'


def stone_gate(x, y, k, is_open=False, s=1.0, size=30):
    """A gate of grey stone with its number; (x, y) is the middle of its sill."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-62 C-30 -96 30 -96 30 -62 V0 Z" fill="{DARK if is_open else "#c9c2b4"}" stroke="{INK}" stroke-width="2"/>'
    if is_open: g += f'<path d="M-30 0 V-62 C-30 -80 -22 -87 -13 -87 L-17 5 Z" fill="#c9c2b4" stroke="{INK}" stroke-width="1.6"/><path d="M-18 6 l13 0 l-13 -8 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    g += f'<circle cx="0" cy="-104" r="17" fill="{GOLD if is_open else PAPER}" stroke="{INK}" stroke-width="1.8"/></g>'
    return g+text(x, y-104*s+size*.34*s, k, size*.8*s, INK, 'middle', 'font-weight="700"')


def label(x, y, s, size=20, c=INK):
    return text(x, y, s, size, c, 'middle', 'font-weight="700"')


if __name__ == '__main__':
    WATER, FOAM = '#5b8fb0', '#cfe3ee'
    RES71, RES101 = {x*x % 71 for x in range(1, 71)}, {x*x % 101 for x in range(1, 101)}

    # ---- 1: leaps in the hall of 71
    def bar(y0, n, col):
        cell, g, m = 8.6, [], 71//n+1
        def cx(k): return 40+cell*k
        g.append(f'<path d="M{cx(71)} {y0-52} V{y0+22}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>')
        for k in range(1, 82):
            real = k if k < 71 else k-71
            if real == 0: continue
            g.append(f'<rect x="{cx(k)-3.4:.1f}" y="{y0-9}" width="6.8" height="18" rx="2" fill="{"#e9c86a" if real in RES71 else "#5a5650"}" stroke="{INK}" stroke-width=".6" opacity="{1 if k < 71 else .55}"/>')
        for i in range(m): g.append(f'<path d="M{cx(i*n):.1f} {y0-12} Q{cx(i*n+n/2):.1f} {y0-22-n*4} {cx(i*n+n):.1f} {y0-12}" fill="none" stroke="{col}" stroke-width="2.8"/>')
        g += [label(round(cx(m*n), 1), y0+36, m*n-71, 26, col), label(round(cx(n), 1), y0+36, n, 26, col), label(730, y0-30, f'{m} x', 24, col)]
        return g
    b = [*bar(100, 10, RED), *bar(238, 7, BLUE), label(650, 28, 71, 30)]
    save('1-leaps.svg', 780, 290, b, 'Two rows of 70 small gates, light for open and dark for never; above, leaps of ten pass the arch 71 after eight leaps and land on 9; below, leaps of seven land on 6 after eleven')

    def drops(x, y, n): return ''.join(f'<circle cx="{x+(i*47) % 90-45}" cy="{y+(i*31) % 40-20}" r="{3+i % 3}" fill="{FOAM}" stroke="{WATER}" stroke-width="1"/>' for i in range(n))

    def gate(x, k, is_open, s=1.55, y=262): return f'<rect x="{x-40*s}" y="{y}" width="{80*s}" height="70" fill="#a8a294" stroke="{INK}" stroke-width="2"/>'+stone_gate(x, y, k, is_open, s)

    def jet(x, y=262, s=1.55, low=352): return f'<path d="M{x-26*s} {y-40*s} C{x-20*s} {y-56*s} {x+20*s} {y-56*s} {x+27*s} {y-40*s} L{x+34*s} {y+6} L{x+40*s} {low} H{x-42*s} L{x-34*s} {y+6} Z" fill="{WATER}" stroke="{INK}" stroke-width="1.6"/><path d="M{x-14*s} {y-30} V{low-14} M{x} {y-44} V{low-22} M{x+15*s} {y-30} V{low-12}" stroke="{FOAM}" stroke-width="4" stroke-linecap="round"/>'+drops(x, low-8, 12)

    ground = [f'<rect width="760" height="420" fill="{ROCK2}"/><path d="M0 0 H760 V30 C600 60 500 24 360 40 S120 24 0 46 Z" fill="{DARK}"/>']
    rope = '<path d="M0 52 C200 62 420 46 760 56" fill="none" stroke="#d9c08a" stroke-width="7"/>'

    def flood(y): return f'<path d="M0 {y} q30 -10 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 V420 H0 Z" fill="{WATER}" opacity=".82"/><path d="M20 {y+24} q24 -8 48 0 M210 {y+34} q24 -8 48 0 M420 {y+22} q24 -8 48 0 M620 {y+36} q24 -8 48 0" fill="none" stroke="{FOAM}" stroke-width="3" stroke-linecap="round"/>'

    # ---- 2: the great gallery
    b = [*ground, rope, *(gate(x, k, True) for x, k in ((82, 1), (236, 2), (390, 3), (544, 4), (698, 5))), jet(82), jet(236), jet(390), jet(544), jet(698)]
    b += [person('abel', 66, 404, 1.02, 1, -30), gunn(168, 404, 1.04, 1, -30), person('alice', 300, 404, 1.16, 1, 14), goat(334, 366, .62, 1, '#f4efe3'), person('oliver', 560, 402, 1.16, 1, -20), flood(372)]
    b += [f'<g transform="translate(690 28)"><path d="M-66 -24 H38 L62 0 L38 24 H-66 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/></g>', label(680, 38, 478, 30, RED)]
    save('2-gallery.svg', 760, 420, b, 'Water shoots out of the gates 1 to 5 on to the gallery; Alice holds the small kid in her arms, Gunnakarr holds the professor, and Oliver runs to the right after a sign with 478')

    # ---- 3: gate 13
    b = [*ground, rope, gate(110, 12, True, 1.9, 272), gate(380, 13, False, 1.9, 272), gate(650, 14, True, 1.9, 272), f'<rect x="246" y="272" width="268" height="100" fill="#b8b2a4" stroke="{INK}" stroke-width="2.2"/>', jet(110, 272, 1.9, 384), jet(650, 272, 1.9, 384)]
    b += [gunn(280, 276, .98, 1, -60), person('alice', 338, 276, 1.02, 1, 14), goat(368, 243, .56, 1, '#f4efe3'), person('oliver', 432, 276, 1.04, -1, -10), person('abel', 484, 276, .94, -1, 30), cat(404, 276, .62, '#1f1c1a', -1), flood(384)]
    save('3-thirteen.svg', 760, 420, b, 'Between gate 12 and gate 14, out of which rivers fall, the shut gate 13 stands dry; on its high sill stand Gunnakarr, Alice with the kid, Oliver, the professor and the cat')

    # ---- 4: the bars of 101 and the circle modulo 13
    b = [f'<rect x="{24+7*k:.0f}" y="22" width="5" height="62" fill="{RED if 19 <= k <= 25 else INK}"/>' for k in range(1, 101) if k in RES101]
    b += [label(24+7*k+2, 110, k, 18, RED if k in (19, 25) else INK) for k in (1, 19, 25, 50, 100)]
    x0, y0, c = 236, 134, 22
    b += [f'<path d="M{x0+c*i} {y0} V{y0+c*12} M{x0} {y0+c*i} H{x0+c*12}" stroke="#d9d3c5" stroke-width="1.2"/>' for i in range(13)]
    b += [f'<circle cx="{x0+c*u}" cy="{y0+c*(12-v)}" r="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/>' for u in range(13) for v in range(13) if (u*u+v*v) % 13 == 1]
    b += [label(x0+c*i, y0+c*12+26, i, 17) for i in (0, 6, 12)]+[label(x0-20, y0+c*(12-i)+6, i, 17) for i in (0, 6, 12)]
    save('4-circle.svg', 760, 430, b, 'Above, black bars at the quadratic residues from 1 to 100, with a red run from 19 to 25; below, twelve blue points in a grid of 13 by 13, symmetric to both diagonals')

    # ---- the still picture of the play
    b = []
    res = {x*x % 23 for x in range(1, 23)}
    for k in range(1, 23):
        x, y = 30+((k-1) % 11)*30, 40+(k-1)//11*52
        b.append(f'<rect x="{x-12}" y="{y-16}" width="24" height="34" rx="9" fill="{"#e9c86a" if k in res and k < 5 else "#c2410c" if k == 5 else "#c9c2b4"}" stroke="{INK}" stroke-width="1.6"/>'+label(x, y+7, k, 16, '#ffffff' if k == 5 else INK))
    b += [f'<path d="M{20+i*64} 156 Q{52+i*64} 112 {84+i*64} 156" fill="none" stroke="{RED}" stroke-width="3"/>' for i in range(5)]+[f'<path d="M314 124 V176" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>', label(314, 196, 23, 18), label(341, 180, 2, 20, RED)]
    save('play-still.svg', 360, 204, b, 'The 22 gates of the hall of 23; gates 1 to 4 are light, gate 5 is red; under them five leaps of five go past the arch 23 and land on 2')
