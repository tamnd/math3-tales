"""The pictures of T1 3.4: the oldest goat, the small dial, the way back and the list."""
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


def lantern(x, y, s=1.0, lit=True):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-7 -8 a7 8 0 0 1 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="-9" y="-8" width="18" height="24" rx="3" fill="{"#f6e7a8" if lit else "#8b8577"}" stroke="{INK}" stroke-width="1.8"/>'+(f'<path d="M0 -3 c4 6 2 11 0 11 s-4 -5 0 -11 Z" fill="{RED}"/>' if lit else '')+'</g>'


def label(x, y, s, size=20, c=INK):
    return text(x, y, s, size, c, 'middle', 'font-weight="700"')


if __name__ == '__main__':
    dial = [pow(38, i, 41) for i in range(8)]
    # ---- 1: the oldest goat
    b = [f'<rect width="760" height="400" fill="{ROCK2}"/><path d="M0 0 H760 V46 C600 80 500 36 360 58 S120 34 0 62 Z" fill="{DARK}"/><path d="M0 318 H760 V400 H0 Z" fill="#a4988a"/>']
    b += [stone_gate(x, 320, k, k == 5, 1.6) for x, k in ((70, 3), (214, 4), (372, 5), (530, 6), (690, 7))]
    b += [goat(418, 372, 1.75, 1, '#e4dccb', True), gunn(560, 390, 1.12, -1, 62), person('alice', 650, 390, 1.08, -1, 6), person('oliver', 718, 390, 1.1, -1, 4), person('abel', 132, 390, 1.1, 1, 30), lantern(184, 268, 1.2), cat(252, 390, .9, '#1f1c1a', 1)]
    b += [label(300+i % 7*26, 76+i//7*30-(i % 2)*6, i+1, 21, '#ffe9a8') for i in range(13)]
    save('1-oldest.svg', 760, 400, b, 'A row of gates 3 to 7 in a dark hall; gate 5 stands open, and an old goat with a long beard comes out of it; the numbers 1 to 13 are above her; Gunnakarr holds up a finger, and Alice, Oliver, the professor with a lantern and the cat look at her')

    # ---- 2: the small dial
    def ring(cx, cy, r, size, mark, jump=()):
        g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SOFT}" stroke-width="2"/>']
        for i, k in enumerate(dial):
            x, y = spot(cx, cy, r, i, 8)
            u, v = spot(cx, cy, r*.66, i, 8)
            g += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{GOLD if i == 0 else "#f2cdb8" if i in mark else "#c9c2b4" if i == 4 else "#fff"}" stroke="{RED if i in mark else INK}" stroke-width="{3 if i in mark else 2}"/>', label(round(x, 1), round(y+size*.34, 1), k, round(size*1.02)), label(round(u, 1), round(v+5, 1), i, 15, '#6d6659')]
        return g
    b = [heads(BLUE), *ring(230, 170, 128, 25, {2}), label(230, 166, '× 38', 30, BLUE), label(230, 192, '3 · 3 · 3 · 3 · 3', 17, '#6d6659')]
    b += [stone_gate(560, 290, 3, False, 2.0), label(560, 244, '= 38', 30, BLUE), line(496, 306, 624, 306, INK, 2)]
    b += [f'<path d="M478 190 H410" stroke="{BLUE}" stroke-width="4" marker-end="url(#h{BLUE[1:]})"/>']
    save('2-small-dial.svg', 760, 340, b, 'A dial with eight places: 1, 38, 9, 14, 40, 3, 32 and 27, numbered from 0 to 7; the 9 on place 2 is marked; an arrow comes from the shut gate 3, on which stands = 38')

    # ---- 3: the way back
    call = [2*pow(38, i, 41) % 41 for i in range(4)]
    b = [heads(BLUE, RED)]
    xs = [96, 280, 464, 648]
    b += [go((p, 62), (q, 62), BLUE, 32, 3.2) for p, q in pairwise(xs)]+[label((p+q)/2, 46, '× 38', 20, BLUE) for p, q in pairwise(xs)]
    b += [f'<circle cx="{x}" cy="62" r="31" fill="{GOLD if i == 3 else "#fff"}" stroke="{INK}" stroke-width="2.4"/>'+label(x, 73, c, 31) for i, (x, c) in enumerate(zip(xs, call, strict=True))]
    for i, x in enumerate(xs):
        k = (2+2*i) % 8
        b += [f'<circle cx="{x}" cy="206" r="62" fill="none" stroke="{SOFT}" stroke-width="2"/>']
        for j in range(8):
            u, v = spot(x, 206, 62, j, 8)
            b.append(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{17 if j == k else 9}" fill="{GOLD if j == k == 0 else "#f2cdb8" if j == k else "#fff"}" stroke="{RED if j == k else INK}" stroke-width="{2.6 if j == k else 1.4}"/>'+(label(round(u, 1), round(v+7, 1), dial[j], 19) if j == k else ''))
        if i: b.append(f'<path d="M{spot(x, 206, 40, k-2, 8)[0]:.1f} {spot(x, 206, 40, k-2, 8)[1]:.1f} A40 40 0 0 1 {spot(x, 206, 40, k-.4, 8)[0]:.1f} {spot(x, 206, 40, k-.4, 8)[1]:.1f}" fill="none" stroke="{RED}" stroke-width="3.4" marker-end="url(#h{RED[1:]})"/>')
        b.append(label(x, 212, '+2' if i else '', 19, RED))
        b.append(label(x, 316, f'{call[i]} · {call[i]} = 5' if i == 3 else f'{call[i]} · {call[i]} = {call[i]**2 % 41}', 21))
    save('3-way-back.svg', 760, 336, b, 'Above, the call goes from 2 to 35, 18 and 28, each time with times 38; below, the mistake goes from place 2 to 4, 6 and home on the small dial, two places each time; only the last call has the echo 5')

    # ---- 4: the list
    b = ['<rect width="760" height="410" fill="#4b443f"/><path d="M0 322 H760 V410 H0 Z" fill="#6b6259"/>']
    b += [stone_gate(x, 322, k, k == 5, 1.3) for x, k in ((250, 7), (362, 6), (474, 5), (586, 4), (698, 3))]
    b += [f'<path d="M22 30 H206 V372 C206 396 230 396 246 390 H60 C36 396 22 390 22 366 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
    rows = [(10, 2815), (11, 3096), (12, 3314), (13, 3595), (14, 3876), (19, 5281), (20, 5562)]
    b += [text(54, 66+i*42, f'{n}.', 19, '#6d6659')+text(180, 66+i*42, v, 25, RED if n > 11 else INK, 'end', 'font-weight="700"') for i, (n, v) in enumerate(rows)]
    b += [f'<ellipse cx="140" cy="142" rx="54" ry="20" fill="none" stroke="{RED}" stroke-width="3"/>', text(100, 254, '. . .', 20, '#6d6659')]
    b += [person('oliver', 288, 396, 1.12, -1, 24), person('alice', 408, 396, 1.16, 1, 40), label(530, 98, 75, 74, '#ffe9a8'), goat(590, 392, 1.5, -1, '#e4dccb', True), person('abel', 716, 398, 1.08, -1, 20), lantern(664, 286, 1.2)]
    save('4-list.svg', 760, 410, b, 'On the left a long list of numbers with a red ring around line 12, and all the lines after it are red; Oliver looks at it; Alice calls 75, gate 5 stands open, and the oldest goat and the professor with a lantern look on')

    # ---- the still picture of the play
    b = [f'<circle cx="180" cy="116" r="84" fill="none" stroke="{SOFT}" stroke-width="2"/>']
    for i, k in enumerate(dial):
        x, y = spot(180, 116, 84, i, 8)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{GOLD if i == 0 else "#f2cdb8" if i == 6 else "#fff"}" stroke="{RED if i == 6 else INK}" stroke-width="{2.8 if i == 6 else 1.5}"/>', label(round(x, 1), round(y+7, 1), k, 20)]
    b += [label(180, 112, '8 · 8', 27), label(180, 142, '= 2 · 32', 22, RED)]
    save('play-still.svg', 360, 232, b, 'The small dial with 1, 38, 9, 14, 40, 3, 32 and 27; the mistake 32 of the call 8 is on place six')
