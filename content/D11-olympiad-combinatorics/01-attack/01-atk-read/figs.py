"""The pictures of D11 1.1. The supper is the one of sums.py, and the lamps are the state before the first pull."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

CORAL, NIGHT, SEA, CORK = '#a8202e', '#22304d', '#2f4f6e', '#d2a878'
LIT = {1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12}                   # before the first pull only the fifth lamp is dark


def talbrisk(x, y, s=1.0, look=1, arm=(40, -128)):
    """The host: long and thin, a red coat with brass buttons, and a hat that is too large."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -40 V-3 H1 M7 -40 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -128 H9 L14 -42 H-14 Z" fill="{CORAL}" stroke="{CORAL}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{5+i*.8}" cy="{-120+15*i}" r="2.3" fill="{GOLD}"/>' for i in range(5))
    g += f'<path d="M6 -122 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -122 L{ax} {ay}" stroke="{CORAL}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="0" cy="-148" rx="12" ry="16" fill="{SKIN}"/><path d="M11 -150 l8 5 l-8 2 Z" fill="{SKIN}"/><circle cx="3" cy="-149" r="1.7" fill="{INK}"/><circle cx="9" cy="-149" r="1.7" fill="{INK}"/><ellipse cx="7" cy="-138" rx="3" ry="2.4" fill="#7a2a2a"/>'
    g += f'<path d="M-22 -156 L-25 -198 C-10 -205 14 -205 28 -198 L24 -156 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-22 -162 H24" stroke="{CORAL}" stroke-width="6"/><path d="M-36 -154 H38" stroke="#2b2a2e" stroke-width="6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def champion(x, y, s=1.0, look=1, arm=(32, -70), stick=True):
    """The champion, seen from behind: slim, a white suit, gloves and a stick."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -46 V-3 H0 M6 -46 V-3 H12" fill="none" stroke="#e4e3e8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -2 H1 M3 -2 H14" stroke="#8c8a93" stroke-width="5" stroke-linecap="round"/>'
    if stick: g += f'<path d="M-24 -62 V-2" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="-24" cy="-64" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += '<path d="M-11 -108 H11 L13 -44 H-13 Z" fill="#fff" stroke="#c9c7d0" stroke-width="2.4" stroke-linejoin="round"/><path d="M0 -70 V-46" stroke="#c9c7d0" stroke-width="1.6"/>'
    g += f'<path d="M9 -103 L{ax} {ay}" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M9 -103 L{ax} {ay}" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += f'<path d="M-4 -116 V-106 H4 V-116 Z" fill="{SKIN}"/><circle cx="0" cy="-124" r="13" fill="#4a4038"/><path d="M-13 -119 a3 4 0 0 0 0 7 M13 -119 a3 4 0 0 1 0 7" fill="{SKIN}" stroke="{SKIN}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def seller(x, y, s=1.0):
    """The ticket seller, as much of her as the window shows; (x, y) is the middle of the sill."""
    g = f'<path d="M-30 0 C-32 -34 -16 -42 0 -42 C16 -42 32 -34 30 0 Z" fill="#4d7c5a"/><circle cx="0" cy="-60" r="20" fill="{SKIN}"/><circle cx="4" cy="-86" r="10" fill="#a9a39a"/><path d="M-20 -58 C-24 -82 24 -86 20 -58 C10 -70 -8 -72 -20 -58 Z" fill="#a9a39a"/>'
    g += f'<circle cx="-7" cy="-58" r="2" fill="{INK}"/><circle cx="7" cy="-58" r="2" fill="{INK}"/><path d="M-5 -49 q5 4 10 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def lamp(x, y, on, r=15):
    glow = f'<circle cx="{x}" cy="{y}" r="{r*1.9}" fill="#ffdf6b" opacity=".3"/>' if on else ''
    return glow + f'<path d="M{x} {y-r-12} V{y-r}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r}" fill="{"#ffe79a" if on else "#3f434b"}" stroke="{GOLD if on else "#8b9096"}" stroke-width="3"/>'


def pot(x, y, kind, s=1.0, chip=False):
    """A salt pot (white, with S) or a pepper pot (dark, with P); (x, y) is the middle of its foot."""
    c, d, k = ('#fff', INK, 'S') if kind == 'S' else ('#4a4a55', '#fff', 'P')
    g = f'<path d="M-15 0 L-11 -36 H11 L15 0 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-11 -36 C-11 -52 11 -52 11 -36 Z" fill="#b9bec6" stroke="{INK}" stroke-width="2"/>' + ''.join(f'<circle cx="{i}" cy="-42" r="1.4" fill="{INK}"/>' for i in (-4, 0, 4)) + text(0, -11, k, 17, d)
    if chip: g += f'<path d="M4 -52 L14 -46 L10 -36 L5 -42 Z" fill="{PAPER}"/><path d="M4 -48 L6 -41 L11 -36" fill="none" stroke="{RED}" stroke-width="2.2"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def fry(x, y, turn=0, s=1.0):
    return f'<rect x="-13" y="-3.6" width="26" height="7.2" rx="2" fill="#eebd52" stroke="#b27f1f" stroke-width="1.3" transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})"/>'


def heap(x, y, n, s=1.0):
    """n fried potatoes, two side by side."""
    return ''.join(fry(x+(0 if n % 2 and i == n-1 else (-15, 15)[i % 2])*s, y-(i//2)*10*s, (-6, 5, 4, -5)[i % 4], s) for i in range(n))


if __name__ == '__main__':
    # ---- 1: the door
    b = [f'<rect width="800" height="470" fill="{NIGHT}"/><path d="M0 290 H800 V400 H0 Z" fill="{SEA}"/>', *(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#fff" opacity=".8"/>' for x, y in ((30, 40), (74, 92), (18, 150), (770, 60), (742, 130), (784, 190), (56, 200)))]
    b += ['<path d="M90 400 V112 L400 14 L710 112 V400 Z" fill="#7a4a35" stroke="#4d2f20" stroke-width="4"/>', *(line(x, 112, x, 400, '#6a3f2c', 1.6) for x in range(120, 710, 30)), '<path d="M78 116 L400 12 L722 116" fill="none" stroke="#a8202e" stroke-width="12" stroke-linejoin="round"/>', text(400, 88, 'THE CONTEST ARCADE', 26, '#ffe7b0', extra='letter-spacing="3" font-weight="bold"')]
    b += [lamp(136+48*i, 142, i+1 in LIT) for i in range(12)]
    b += ['<path d="M322 400 V206 C322 176 478 176 478 206 V400 Z" fill="#f3b94f" stroke="#4d2f20" stroke-width="7"/><path d="M322 206 L296 220 V416 L322 400 Z" fill="#5a3626" stroke="#4d2f20" stroke-width="3"/>']
    b += [f'<path d="M{x} 400 V{y} h{w} V400 Z" fill="#8a4a2a" opacity=".8"/><circle cx="{x+w/2}" cy="{y-10}" r="10" fill="#8a4a2a" opacity=".8"/>' for x, y, w in ((340, 332, 20), (372, 342, 18), (400, 326, 22), (434, 338, 20))]
    b += ['<path d="M120 252 H300 V268 H120 Z" fill="#4d2f20"/>']
    for i in range(10):
        x = 130+17.5*i
        b += [f'<path d="M{x:.1f} 262 V236" stroke="#b9bec6" stroke-width="3.6" stroke-linecap="round"/><circle cx="{x:.1f}" cy="233" r="5" fill="{GOLD}" stroke="{INK}"/>', *(line(x, 250, 136+48*(i+j), 170, '#c9a66b', .7) for j in range(3))]
        b += [text(x, 283, i+1, 11, '#ffe7b0')]
    b += ['<rect x="508" y="180" width="188" height="66" fill="#f7efdc" stroke="#4d2f20" stroke-width="5"/>', text(602, 205, 'LIGHT ALL TWELVE', 15, INK, extra='font-weight="bold"'), '<path d="M522 215 H684 V234 H522 Z" fill="#fffdf4" stroke="#e5dcc3"/><path d="M544 234 v6 M616 234 v4 M672 234 v7" stroke="#e5dcc3" stroke-width="4" stroke-linecap="round"/>']
    b += ['<path d="M0 392 H800 V470 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (410, 430, 451)), '<path d="M300 392 L240 470 H560 L500 392 Z" fill="#f3b94f" opacity=".45"/>']
    b += [champion(104, 424, 1.12, 1, (23, -166)), talbrisk(506, 428, .9, 1, (-46, -134)), person('oliver', 590, 446, 1.15, -1, 38), person('alice', 652, 448, 1.12, -1, -50), person('abel', 726, 444, 1.08, -1, -56), cat(402, 448, 1.0, '#17171a')]
    save('1-door.svg', 800, 470, b, 'A wooden house front on a pier at night. Twelve lamps hang in a row over an open door, and only the fifth one is dark. On the left ten levers with wires, and a person in white with a hand on the first one. On the right a board with the words LIGHT ALL TWELVE and a stripe of wet paint. The host, the children, the professor and the cat stand before the door')

    # ---- 2: the wall
    b = ['<rect width="800" height="430" fill="#e9d3b0"/><rect y="350" width="800" height="80" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (368, 390, 412))]
    b += [f'<rect x="24" y="30" width="520" height="236" fill="{CORK}" stroke="{WOOD}" stroke-width="9"/>']
    gone = (17, 18, 27)
    for i in range(40):
        x, y = 46+50*(i % 10), 48+53*(i//10)
        turn = (3, -4, 2, 5, -2, -5, 4)[i % 7]
        if i in gone: b += [f'<circle cx="{x+18}" cy="{y+4}" r="3" fill="{RED}"/>']
        else: b += [f'<g transform="rotate({turn} {x+18} {y+4})"><rect x="{x}" y="{y}" width="36" height="42" fill="#fff" stroke="{SOFT}"/>' + ''.join(line(x+5, y+12+6*j, x+(31 if j < 3 else 20), y+12+6*j, '#a9a39a', 1.6) for j in range(4)) + f'<circle cx="{x+18}" cy="{y+4}" r="3" fill="{(RED, BLUE, GREEN)[i % 3]}"/></g>']
    b += ['<rect x="590" y="74" width="180" height="276" fill="#7a4a35" stroke="#4d2f20" stroke-width="4"/><path d="M612 210 V122 C612 92 748 92 748 122 V210 Z" fill="#f7e3b4" stroke="#4d2f20" stroke-width="5"/>', text(680, 90, 'TICKETS', 15, '#ffe7b0', extra='letter-spacing="3"'), seller(680, 210, 1.05), '<rect x="600" y="208" width="160" height="15" fill="#c79a63" stroke="#4d2f20" stroke-width="2"/>']
    b += [f'<g transform="translate({x} 206)"><rect x="-13" y="-9" width="26" height="9" fill="{c}" stroke="{INK}"/><path d="M-5 -9 L-4 -24 H4 L5 -9 Z" fill="#8a5a2b" stroke="{INK}"/><circle cy="-28" r="6" fill="#8a5a2b" stroke="{INK}"/></g>' for x, c in ((626, GREEN), (736, RED))]
    b += [f'<g transform="rotate(-4 676 262)"><rect x="598" y="234" width="160" height="82" fill="#fff" stroke="{INK}" stroke-width="1.6"/><rect x="605" y="241" width="146" height="68" fill="none" stroke="{INK}"/>', text(678, 274, '18', 32), f'</g><g transform="rotate(-7 678 293)"><rect x="610" y="282" width="136" height="22" fill="none" stroke="{RED}" stroke-width="2.6"/>', text(678, 297, 'TO ANOTHER QUESTION', 10, RED, extra='font-weight="bold"'), '</g>']
    b += [champion(120, 388, 1.3, 1, (22, -140)), person('alice', 300, 396, 1.35, -1, 34), person('oliver', 562, 398, 1.36, 1, 44), cat(228, 400, 1.05)]
    save('1-wall.svg', 800, 430, b, 'A wall of cork with forty places for slips of paper, and three of them are free. The champion stands before it and reads. On the right is the ticket window with two stamps. On Oliver\'s sheet stands 18, and across it the stamp TO ANOTHER QUESTION')

    # ---- 3: the potatoes
    KIND = 'SPSPPSPSP'                                       # who is salt and who is pepper: 8 and 0, 7 and 1, 6 and 2, 5 and 3 are different
    assert all(KIND[k] != KIND[8-k] for k in range(4)) and KIND[4] == 'P'
    b = ['<rect width="800" height="330" fill="#efe3cd"/><path d="M0 126 H800 V330 H0 Z" fill="#c79a63"/><path d="M0 126 H800" stroke="#8a5a2b" stroke-width="3"/>', *(line(0, y, 800, y, '#b98a55', 1.4) for y in (180, 238, 292))]
    b += [cat(596, 130, 1.5, look=-1)]
    b += [pot(64, 208, 'S', 1.35, True), text(64, 240, '?', 26, RED), line(116, 150, 116, 306, '#8a5a2b', 2, 'stroke-dasharray="6 7"')]
    for k in range(9):
        x = 156+74*k
        b += [pot(x, 208, KIND[k], 1.25), heap(x, 286, k, .98), text(x, 318, k, 21)]
    save('1-chips.svg', 800, 330, b, 'Nine pots for salt and pepper stand in a row on a table. In front of them lie 0, 1, 2 and so on up to 8 pieces of fried potato. On the left, behind a broken line, stands a salt pot with a chipped rim and a question mark. The cat sits behind the row')

    # ---- 4: the couples go home
    b = []
    for r in range(5):
        y = 58+74*r
        for k in range(r, 9-r):
            x, n = 132+66*k, k-r
            out = r < 4 and k in (r, 8-r)
            c = (RED if out else SOFT) if r < 4 else GREEN
            b += [f'<circle cx="{x}" cy="{y}" r="24" fill="{"#fbe3d6" if out else "#fff"}" stroke="{c}" stroke-width="{4 if out or r == 4 else 2.4}"/>', text(x, y+9, n, 26)]
        if r < 4: b += [f'<path d="M{132+66*r} {y-26} C{132+66*r} {y-46} {132+66*(8-r)} {y-46} {132+66*(8-r)} {y-26}" fill="none" stroke="{RED}" stroke-width="2.6"/>']
        if r: b += [cat(38, y+18, .62), text(76, y+8, '\u2212 1', 21)]
    b += [text(742, y+9, '4 times', 19, INK)]
    save('1-home.svg', 800, 390, b, 'Five rows of numbers. The first one goes from 0 to 8, and the first and the last number are joined by an arc. In each next row these two are gone and all others are one smaller, so it begins with 0 again. In the fifth row there is one single 0, after the cat has come four times')

    # ---- 5: who has shaken hands with whom
    ring = ['H', 4, 8, 0, 6, 2, 3, 5, 1, 7]
    rank = {g: 4 if g == 'H' else g for g in ring}
    mate = {ring[i]: ring[i ^ 1] for i in range(10)}
    at = {g: (380+262*sin(2*pi*(i+.5)/10+(.1 if i % 2 == 0 else -.1)), 240-184*cos(2*pi*(i+.5)/10+(.1 if i % 2 == 0 else -.1))) for i, g in enumerate(ring)}
    lines = [(p, q) for i, p in enumerate(ring) for q in ring[i+1:] if mate[p] != q and rank[p]+rank[q] >= 9]
    assert len(lines) == 20 and all(sum(g in pair for pair in lines) == rank[g] for g in ring)
    b = ['<ellipse cx="380" cy="240" rx="222" ry="150" fill="#f5ead4" stroke="#c79a63" stroke-width="3"/>']
    b += [line(*at[p], *at[q], '#8a6a48' if 8 not in (p, q) else RED, 2.4) for p, q in lines]
    for i in range(0, 10, 2): b += [line(*at[ring[i]], *at[ring[i+1]], GOLD, 9, 'opacity=".55"')]
    for g, (x, y) in at.items():
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25" fill="{"#fbe3d6" if g == "H" else "#fff"}" stroke="{INK}" stroke-width="2.4"/>', text(x, y+9, '?' if g == 'H' else g, 26, RED if g == 'H' else INK)]
    save('1-party.svg', 760, 480, b, 'Ten circles around a table, two and two side by side. They have the numbers 0 to 8 and one question mark for the host. Twenty lines join those who have shaken hands. From the circle with 8 a line goes to every circle but the 0, its partner')

    # ---- the still picture of the play
    b = ['<rect width="418" height="292" fill="#efe3cd"/><ellipse cx="209" cy="152" rx="112" ry="66" fill="#c79a63" stroke="#8a5a2b" stroke-width="3"/>', pot(209, 172, 'S', 1.1, True), text(209, 200, '?', 22, RED)]
    for i, k in enumerate((3, 0, 4, 1, 2)):
        x, y = 209+158*sin(2*pi*(i+.5)/5), 150-100*cos(2*pi*(i+.5)/5)
        b += [pot(x, y+14, 'PSSPP'[i], 1.0), f'<circle cx="{x+27:.1f}" cy="{y-12:.1f}" r="14" fill="#fff" stroke="{RED if k in (0, 4) else INK}" stroke-width="2.4"/>', text(x+27, y-5, k, 19)]
    save('play-still.svg', 418, 292, b, 'Five pots for salt and pepper stand around a table and have the numbers 3, 0, 4, 1 and 2. In the middle is the pot of the host with a question mark')
