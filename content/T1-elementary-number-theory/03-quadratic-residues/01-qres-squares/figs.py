"""The pictures of T1 3.1: the cave with the goatherd, the dial of the calls with its mirror, and the way of the Two."""
from itertools import pairwise
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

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


def spot(cx, cy, r, i, n=12):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-r*cos(a)


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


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


def bell_sound(x, y, s=1.0, c='#c79a2b'):
    return f'<path d="M{x-14*s} {y-16*s} q{-10*s} {16*s} 0 {32*s} M{x+14*s} {y-16*s} q{10*s} {16*s} 0 {32*s} M{x-24*s} {y-24*s} q{-16*s} {24*s} 0 {48*s} M{x+24*s} {y-24*s} q{16*s} {24*s} 0 {48*s}" fill="none" stroke="{c}" stroke-width="{2.4*s}" stroke-linecap="round"/>'


OPEN = sorted({x*x % 13 for x in range(1, 13)})

if __name__ == '__main__':
    # ---- 1: the mouth of the cave
    b = [f'<rect width="760" height="420" fill="#cfe0e6"/><path d="M0 170 C90 120 190 140 260 176 S420 120 520 60 S700 20 760 40 V420 H0 Z" fill="{HILL2}"/><path d="M0 296 C180 270 420 288 760 280 V420 H0 Z" fill="{HILL}"/>']
    b += [f'<path d="M352 330 C340 180 420 96 540 92 C668 90 734 170 728 330 Z" fill="{ROCK}" stroke="{INK}" stroke-width="2"/><path d="M420 330 C408 220 460 168 540 166 C620 166 668 216 660 330 Z" fill="{DARK}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M{x} {y} l{d} {e}" stroke="{ROCK2}" stroke-width="3" stroke-linecap="round"/>' for x, y, d, e in ((380, 250, 14, -20), (400, 190, 18, -14), (690, 220, 8, 22), (700, 270, -6, 20), (610, 124, 24, 6), (452, 128, 22, -8))]
    b += [f'<g transform="translate(540 126) rotate(-2)"><rect x="-76" y="-24" width="152" height="44" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', f'<g stroke="{PAPER}" stroke-width="3.4" stroke-linecap="round"><path d="M-62 -11 h26 M-28 -11 h40 M20 -11 h42 M-54 1 h50 M4 1 h48"/></g><path d="M-44 13 h22 m6 0 h40" stroke="#fff" stroke-width="2" opacity=".7"/></g>']
    b += [goat(566, 322, .8, -1, '#6f665c'), f'<path d="M524 268 q16 -20 -2 -38 M508 262 q12 -13 -1 -26" fill="none" stroke="{PAPER}" stroke-width="3" stroke-linecap="round" opacity=".8"/>', text(476, 262, 12, 40, PAPER, 'middle', 'font-weight="700"')]
    b += [person('oliver', 356, 388, 1.12, 1, 62), text(318, 224, 5, 40, BLUE, 'middle', 'font-weight="700"'), person('alice', 268, 392, 1.1, 1, 12), person('abel', 156, 392, 1.06, 1, -30), cat(98, 394, .72)]
    b += [gunn(690, 392, 1.06, -1, -34, True), ''.join(f'<path d="M{x} {y} h20 l-20 -9 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>' for x, y in ((606, 396), (622, 390), (596, 402), (628, 400), (612, 384)))]
    save('1-cave.svg', 760, 420, b, 'The mouth of a cave in a green hill with a board over it; Oliver calls 5 into it and from the dark comes a 12; Alice, the professor and the cat stand behind him; a long thin man with a thick scarf sits on a milk stool beside a heap of wooden wedges, and in the dark stands a goat')

    # ---- 2: the dial of the calls and its mirror
    cx, cy, R = 240, 226, 162
    COL = ['#c2410c', '#1d4ed8', '#4d7c5a', '#7c3aed', '#8a6b1f', '#be185d']
    b = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{SOFT}" stroke-width="2"/>', line(cx, 20, cx, 412, '#a9a294', 2, 'stroke-dasharray="7 7"')]
    for x in range(1, 7):
        (x1, y1), (x2, y2) = spot(cx, cy, R, x, 13), spot(cx, cy, R, 13-x, 13)
        ym = (y1+y2)/2
        b += [line(x1, y1, x2, y2, COL[x-1], 3), f'<rect x="{cx-17}" y="{ym-15:.1f}" width="34" height="30" rx="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', text(cx, ym+7, x*x % 13, 20, INK, 'middle', 'font-weight="700"')]
    for x in range(13):
        px, py = spot(cx, cy, R, x, 13) if x else (cx, 34)
        c = COL[min(x, 13-x)-1] if x else SOFT
        b += [f'<circle cx="{px:.1f}" cy="{py:.1f}" r="17" fill="#fff" stroke="{c}" stroke-width="3"/>', text(px, py+7, x or 13, 19, INK if x else '#8c8779', 'middle', 'font-weight="700"')]
    for i, (k, is_open) in enumerate((a, a in OPEN) for a in range(1, 13)):
        b.append(stone_gate(486+i % 4*76, 146+i//4*126, k, is_open, .84, 27))
    save('2-mirror.svg', 760, 420, b, 'Left a dial with the calls 1 to 12 and 13 at the top; 1 and 12, 2 and 11, 3 and 10, 4 and 9, 5 and 8, 6 and 7 are joined by lines, and on the lines stand the echoes 1, 4, 9, 3, 12 and 10; right the twelve gates, of which 1, 3, 4, 9, 10 and 12 are open')

    # ---- 3: the way of the Two
    w = [1]
    while (n := w[-1]*2 % 13) != 1: w.append(n)
    b = [heads(BLUE), f'<rect width="760" height="250" fill="{FLOOR}" opacity=".45"/>']
    pos = [(70+i*124, 74) for i in range(6)]+[(690-i*124, 176) for i in range(6)]
    b += [go(p, q, BLUE, 27, 3) for p, q in pairwise(pos)]
    for i, (k, (x, y)) in enumerate(zip(w, pos, strict=True)):
        o = k in OPEN
        assert o == (i % 2 == 0)
        b += [f'<path d="M{x-30} {y+25} h60 v-28 a30 22 0 0 0 -60 0 Z" fill="{GOLD if o else "#d9d3c6"}" stroke="{INK}" stroke-width="1.8"/>', text(x, y+18, k, 29, INK if o else '#7d766a', 'middle', 'font-weight="700"')]
        if o: b.append(f'<circle cx="{x+25}" cy="{y-20}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    b += [text(133, 52, '× 2', 19, BLUE, 'middle', 'font-weight="700"')]
    save('3-walk.svg', 760, 250, b, 'The numbers 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7 in a row that turns at the end; each second one, that is 1, 4, 3, 12, 9 and 10, is gold and has a pebble')

    # ---- 4: the long gallery
    b = [f'<rect width="760" height="380" fill="{DARK}"/><path d="M0 40 L760 128 V262 L0 340 Z" fill="{ROCK2}"/><path d="M0 340 L760 262 V380 H0 Z" fill="#6d6459"/>']
    for i in range(18):
        t = 1-.93**i
        x, s = 78+t*880, 1.06*(1-t)
        y0 = 334-(334-262)*x/760
        b.append(stone_gate(round(x, 1), round(y0, 1), i+1, False, round(s, 3), 27))
    b += [f'<circle cx="352" cy="262" r="120" fill="{GOLD}" opacity=".16"/><circle cx="352" cy="262" r="62" fill="{GOLD}" opacity=".2"/>']
    b += [f'<ellipse cx="{108+i*23 % 96}" cy="{342+i*17 % 26}" rx="3.4" ry="2.2" fill="{DARK}"/>' for i in range(26)]
    b += [person('alice', 402, 366, 1.0, -1, 8), person('oliver', 330, 368, 1.06, -1, 18), person('abel', 470, 366, 1.0, -1, 20), gunn(556, 366, .98, -1, -44)]
    b += [f'<g transform="translate(289 268)"><path d="M-7 -8 a7 8 0 0 1 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="-9" y="-8" width="18" height="24" rx="3" fill="#f6e7a8" stroke="{INK}" stroke-width="1.8"/><path d="M0 -3 c4 6 2 11 0 11 s-4 -5 0 -11 Z" fill="{RED}"/></g>', cat(616, 366, .66, '#1f1c1a')]
    save('4-gallery.svg', 760, 380, b, 'A long dark gallery with eighteen shut gates in a row, numbered from 1 and smaller and smaller into the distance; Oliver holds up a lantern, and the floor before gate 2 is full of the marks of hooves; behind him stand Alice, the professor, the goatherd and the cat')

    # ---- the still picture of the play
    calls = {x: x*x % 13 for x in (5, 8, 6)}
    b = [f'<circle cx="180" cy="116" r="84" fill="none" stroke="{SOFT}" stroke-width="2"/>']
    for k in range(1, 13):
        x, y = spot(180, 116, 84, k, 12)
        o = k in calls.values()
        b += [f'<rect x="{x-15:.1f}" y="{y-16:.1f}" width="30" height="32" rx="7" fill="{GOLD if o else "#fff"}" stroke="{INK}" stroke-width="{2.4 if o else 1.3}"/>', text(x, y+7, k, 19, INK, 'middle', 'font-weight="700"')]
    b += [text(180, 112, '6 · 6 = 36', 20, BLUE, 'middle', 'font-weight="700"'), text(180, 138, '36 - 26 = 10', 20, INK, 'middle', 'font-weight="700"')]
    save('play-still.svg', 360, 232, b, 'A round hall with twelve gates; the calls 5, 8 and 6 have opened the gates 12 and 10')
