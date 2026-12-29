"""The pictures of T1 3.2: Oliver before gate 2, the two ways of nine beats, the nine chairs, and the ninth call."""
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


def tracks(x, y, w, h, n, c=DARK):
    """Marks of small double hooves on the floor."""
    return ''.join(f'<path d="M{x+i*37 % w} {y+i*23 % h} l2.4 -6 M{x+5+i*37 % w} {y+1+i*23 % h} l-1 -6.4" stroke="{c}" stroke-width="3" stroke-linecap="round"/>' for i in range(n))


def label(x, y, s, size=20, c=INK):
    return text(x, y, s, size, c, 'middle', 'font-weight="700"')


if __name__ == '__main__':
    # ---- 1: Oliver before gate 2
    b = [f'<rect width="760" height="400" fill="{ROCK2}"/><path d="M0 0 H760 V54 C600 84 520 44 380 66 S120 40 0 70 Z" fill="{DARK}"/><path d="M0 318 H760 V400 H0 Z" fill="#a4988a"/>']
    b += [stone_gate(x, 320, k, False, 1.5) for x, k in ((86, 1), (230, 2), (374, 3), (518, 4), (662, 5))]
    b += [tracks(150, 338, 170, 54, 58), tracks(655, 334, 6, 60, 7)]
    b += [person('oliver', 322, 384, 1.12, -1, -34)]
    b += [text(296+(i % 2)*16, 226-i*27+i*i*.9, k, 32-i*2.3, BLUE, 'middle', f'font-weight="700" opacity="{1-i*.1:.2f}"') for i, k in enumerate(range(9, 0, -1))]
    b += [person('alice', 436, 386, 1.06, -1, 8), person('abel', 528, 386, 1.04, -1, -20), lantern(486, 242)]
    b += [f'<path d="M566 388 l4 -32 h44 l4 32 Z M582 356 q10 -14 20 0" fill="#8a5a34" stroke="{INK}" stroke-width="2"/>', cat(592, 356, .66, '#1f1c1a', -1), gunn(700, 388, 1.0, -1, -30)]
    save('1-gate-two.svg', 760, 400, b, 'Five stone gates in a grey gallery; the ground before gate 2 is full of tracks and before gate 5 there is one line of them; Oliver stands before gate 2, and the numbers 1 to 9 that he has called fade away; behind him are Alice, the professor with a lantern, the cat on a bag and the goatherd')

    # ---- 2: nine beats
    b = [f'<rect width="760" height="330" fill="{FLOOR}" opacity=".35"/>']
    for a, y, c in ((5, 112, '#4d7c5a'), (2, 246, RED)):
        way = [pow(a, k, 19) for k in range(1, 10)]
        pts = [(44+i*70, y) for i in range(9)]
        b += [heads(c), label(94, y-48, f'× {a}', 24, c)]+[go(p, q, c, 22, 3) for p, q in pairwise(pts)]
        for i, (k, (x, yy)) in enumerate(zip(way, pts, strict=True)):
            last = i == 8
            if last: b.append(f'<path d="M{x-6} {yy-34} L{x+58} {yy-86} L{x+122} {yy-34} Z" fill="{"#c2703a" if a == 5 else "#8f887b"}" stroke="{INK}" stroke-width="2"/><rect x="{x+4}" y="{yy-34}" width="108" height="78" fill="{"#fff6df" if a == 5 else "#ddd6c8"}" stroke="{INK}" stroke-width="2"/>')
            xx = x+58 if last else x
            b += [f'<circle cx="{xx}" cy="{yy-4 if last else yy}" r="{25 if last else 21}" fill="{GOLD if last and a == 5 else "#fff"}" stroke="{INK if last else c}" stroke-width="2.6"/>', label(xx, yy+(5 if last else 7), k, 26 if last else 20), label(x if not last else xx, yy+(37 if last else 44), i+1, 14, '#6d6659')]
    save('2-half-time.svg', 760, 330, b, 'Two rows of nine stones; times 5 goes over 5, 6, 11, 17, 9, 7, 16 and 4 and ends in a bright house with a 1; times 2 goes over 2, 4, 8, 16, 13, 7, 14 and 9 and ends in a grey house next door with 18')

    # ---- 3: nine chairs
    opens = sorted({x*x % 19 for x in range(1, 19)})
    b = [f'<path d="M20 120 L240 24 L460 120 Z" fill="#c2703a" stroke="{INK}" stroke-width="2"/><rect x="44" y="120" width="392" height="232" fill="#fff6df" stroke="{INK}" stroke-width="2"/><path d="M486 150 L616 72 L746 150 Z" fill="#8f887b" stroke="{INK}" stroke-width="2"/><rect x="506" y="150" width="220" height="202" fill="#ddd6c8" stroke="{INK}" stroke-width="2"/>']
    b += [label(240, 96, 1, 44), label(616, 136, 18, 38), line(0, 353, 760, 353, INK, 2)]
    for i, k in enumerate(opens):
        x, y = 84+i % 5*78+(39 if i > 4 else 0), 214 if i < 5 else 322
        b += [f'<path d="M{x-19} {y+22} V{y-52} M{x-19} {y-4} H{x+19} V{y+22}" fill="none" stroke="{WOOD}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{x+3}" cy="{y-27}" r="20" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', label(x+3, y-20, k, 20)]
    for i, k in enumerate(k for k in range(1, 19) if k not in opens):
        x, y = 546+i % 3*70, 194+i//3*62
        b += [f'<circle cx="{x}" cy="{y}" r="21" fill="#fff" stroke="{INK}" stroke-width="2"/>', label(x, y+7, k, 20)]
    save('3-chairs.svg', 760, 376, b, 'A house with a big 1 and nine chairs, and on them sit 1, 4, 5, 6, 7, 9, 11, 16 and 17; next door a grey house with 18, and there stand 2, 3, 8, 10, 12, 13, 14, 15 and 18')

    # ---- 4: the ninth call
    b = ['<rect width="760" height="400" fill="#2f3240"/><path d="M0 322 H760 V400 H0 Z" fill="#474a55"/>']
    b += [f'<path d="M{20+i*97 % 740} {10+i*53 % 300} l-5 16" stroke="#8fa3c4" stroke-width="2" stroke-linecap="round" opacity=".55"/>' for i in range(46)]
    b += [f'<path d="M508 340 V160 C508 66 708 66 708 160 V340 Z" fill="#d8a94a" stroke="{INK}" stroke-width="3"/><path d="M508 340 V160 C508 124 540 98 566 90 L556 352 Z" fill="#a8a294" stroke="{INK}" stroke-width="3"/><path d="M508 340 L250 400 H640 L690 340 Z" fill="#d8a94a" opacity=".25"/>']
    b += [f'<circle cx="608" cy="54" r="27" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>', label(608, 65, 5, 32)]
    b += [goat(672, 336, .9, -1, '#c9bda6'), goat(626, 352, 1.1, -1), goat(520, 376, 1.24, -1, '#efe6d3')]
    b += [person('alice', 330, 384, 1.2, 1, 40), label(398, 206, 9, 84, '#ffe9a8'), person('oliver', 214, 386, 1.14, 1, 10), f'<path d="M262 300 h30 l-30 -13 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', person('abel', 116, 386, 1.06, 1, -30), lantern(166, 330, 1.1, False), gunn(48, 388, .98, 1, -20)]
    save('4-nine.svg', 760, 400, b, 'A dark gallery with drops of rain; the lantern is out; Alice calls 9 with her arm up, and gate 5 stands open with warm light behind it; three goats come out one behind the other; Oliver holds a wedge')

    # ---- the still picture of the play
    b = [f'<circle cx="180" cy="116" r="92" fill="none" stroke="{SOFT}" stroke-width="2"/>']
    for k in range(1, 11):
        x, y = spot(180, 116, 86, k-1, 10)
        way = [pow(3, i, 11) for i in range(1, 6)]
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18" fill="{GOLD if k == 1 else "#ead7b6" if k in way else "#fff"}" stroke="{INK}" stroke-width="{2.6 if k == 1 else 1.3}"/>', label(x, y+7, k, 19)]
    b += [label(180, 112, '× 3', 26, BLUE), label(180, 142, '5 / 5', 20)]
    save('play-still.svg', 360, 232, b, 'The dial of eleven with the way of the 3: after five beats it is home on 1')
