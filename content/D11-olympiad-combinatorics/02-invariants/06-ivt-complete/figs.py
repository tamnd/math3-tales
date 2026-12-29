"""The pictures of D11 2.6. The twelve boxes, the two ends, the lamps and the three turns are the ones of sums.py."""
from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import BOXES, GOAL, LEVERS, WRONG, turn, wrong

CORAL = '#a8202e'
CUPS = ('#4f7f9b', '#d9a41c', '#8c5a78', '#5f8f6b', '#c26a3a', '#6b6aa0', '#b04a5a')
DARK, LIGHT, WOOD = '#5a3a22', '#ecd6ab', '#d9b27a'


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


def cup(x, y, up, c, s=1.0):
    """A cup on the table, upright or upside down; (x, y) is the middle of its foot on the table."""
    if up: g = f'<path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -68 L-19 -3 H19 L32 -68 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><ellipse cy="-68" rx="32" ry="7" fill="#f6efe0" stroke="{INK}" stroke-width="2"/>'
    else: g = f'<path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -3 L-19 -66 H19 L32 -3 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-13 -66 V-72 H13 V-66" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def tiles(x, y, u, w, s, mark=(), seen=False):
    """A flat box of width w; the hole shows the chequered bottom. mark: tiles with a red edge."""
    h = len(s)//w
    g = f'<rect x="{x-9}" y="{y-9}" width="{w*u+18}" height="{h*u+18}" rx="6" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/>'
    for i, n in enumerate(s):
        r, c = divmod(i, w); a, b = x+c*u, y+r*u
        if n == len(s): g += f'<rect x="{a}" y="{b}" width="{u}" height="{u}" fill="{DARK if (r+c+w+h) % 2 == 0 else LIGHT}"/>'; continue
        g += f'<rect x="{a+1.5}" y="{b+1.5}" width="{u-3}" height="{u-3}" rx="4" fill="{WOOD}" stroke="{RED if n in mark else "#6b4526"}" stroke-width="{4 if n in mark else 1.6}"/>'+text(a+u/2, b+u*.67, n, round(u*.46), INK)
    return g


def head(x, y, who, s=1.0):
    """A face for the queue: the fat man, one of three others, or the small son."""
    c, r, hat = {5: ('#5f8f6b', 21, '<path d="M-22 -10 H22 M-13 -11 V-26 H13 V-11" fill="#3b3a36" stroke="#3b3a36" stroke-width="4" stroke-linejoin="round"/>'), 1: (RED, 13, f'<path d="M-13 -5 A13 13 0 0 1 13 -5 H20" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>')}.get(who, ('#8b9096', 15, {2: '<path d="M-15 -4 C-16 -22 16 -22 15 -4 L19 12 M-15 -4 L-19 12" fill="none" stroke="#7a5230" stroke-width="6"/>', 3: '<path d="M-15 -6 H15 L8 -17 H-8 Z" fill="#35506e"/>', 4: '<circle cy="-18" r="7" fill="#b9b4a6"/><path d="M-15 -4 C-14 -18 14 -18 15 -4 Z" fill="#b9b4a6"/>'}.get(who, '')))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M{-r-6} {r+22} C{-r-6} {r} {r+6} {r} {r+6} {r+22} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>{hat}<circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/><path d="M-4 {r*.5:.1f} q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/></g>'


def room(h, floor):
    return [f'<rect width="800" height="{h}" fill="#efdcb8"/><path d="M0 {floor} H800 V{h} H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in range(floor+24, h, 32))]


def door(x, y, lit, n=12, dx=52, r=17):
    """The twelve lamps in a row; a dark one is empty with a cross-bar."""
    g = ''
    for i in range(1, n+1):
        c = x+dx*(i-1)
        g += f'<path d="M{c} {y-34} V{y-r}" stroke="{INK}" stroke-width="2.4"/>'
        if i in lit: g += f'<circle cx="{c}" cy="{y}" r="{r+9}" fill="#ffe79a" opacity=".45"/>'
        g += f'<circle cx="{c}" cy="{y}" r="{r}" fill="{"#ffd84a" if i in lit else "#39415a"}" stroke="{INK}" stroke-width="2.4"/>'
    return g


def shell(x, y, up, s=1.0):
    """An empty mussel shell: hollow side up is light, hollow side down is dark with ribs."""
    d = 'M-30 6 C-26 -20 14 -26 30 -4 C24 16 -14 22 -30 6 Z'
    if up: g = f'<path d="{d}" fill="#e9e6f2" stroke="{INK}" stroke-width="2.4"/><path d="M-20 5 C-14 -10 10 -14 20 -3 C14 9 -10 13 -20 5 Z" fill="#c9d3ea"/>'
    else: g = f'<path d="{d}" fill="#3f4a6b" stroke="{INK}" stroke-width="2.4"/><path d="M-22 4 C-12 -10 8 -14 24 -4 M-20 8 C-8 0 8 -2 24 0 M-14 12 C-4 8 8 7 18 6" fill="none" stroke="#8f9bbd" stroke-width="2"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the shelf of the boxes that came back
    b = [*room(470, 346)]
    for r in range(2):
        for i in range(6): b += [tiles(196+92*i, 50+104*r, 22, 3, BOXES[6*r+i])]
        b += [f'<rect x="172" y="{126+104*r}" width="572" height="10" fill="#8a5a2b" stroke="#6b4526" stroke-width="1.6"/>']
    b += ['<path d="M596 446 C566 440 572 372 600 362 L596 344 H640 L636 362 C664 372 670 440 640 446 Z" fill="#c9b48a" stroke="#6b4526" stroke-width="2.4"/><path d="M598 362 H638" stroke="#6b4526" stroke-width="4"/>', *(f'<rect x="{x}" y="{y}" width="18" height="18" rx="3" fill="{WOOD}" stroke="#6b4526" stroke-width="1.6" transform="rotate({a} {x+9} {y+9})"/>' for x, y, a in ((604, 330, 14), (622, 326, -20), (556, 432, 30)))]
    b += [person('edmund', 718, 448, 1.44, -1, 30), person('alice', 126, 450, 1.42, 1, 60), person('oliver', 330, 450, 1.4, 1, 20), person('abel', 470, 446, 1.24, -1, 10), cat(42, 452, 1.0)]
    save('6-shelf.svg', 800, 470, b, 'Twelve small boxes stand on two shelves. In each of them are the tiles 1 to 8 in a mixed order and a hole. Below stands Edmund with a bag of tiles. Alice points at the first box, and Oliver, the professor and Euclid look on')

    # ---- 2: a push sideways and a push down
    b = ['<rect width="760" height="430" fill="#fbf4e4"/>']
    s0 = (2, 1, 3, 6, 9, 4, 5, 7, 8); side = (2, 1, 3, 9, 6, 4, 5, 7, 8); down = (2, 9, 3, 6, 1, 4, 5, 7, 8)
    for x, s, m in ((40, s0, 6), (240, side, 6), (438, s0, 1), (638, down, 1)):
        b += [tiles(x-6, 46, 34, 3, s, (m,))]
    b += [arrow(160, 97, 214, 97, INK, 4, 12), arrow(558, 97, 612, 97, INK, 4, 12), line(380, 30, 380, 400, SOFT, 2, 'stroke-dasharray="4 7"')]
    for x0, a, c, m in ((52, s0, side, 6), (432, s0, down, 1)):
        ra, rc = [n for n in a if n != 9], [n for n in c if n != 9]
        for row, y in ((ra, 232), (rc, 340)):
            for i, n in enumerate(row): b += [f'<rect x="{x0+36*i-15}" y="{y-20}" width="30" height="34" rx="4" fill="{WOOD}" stroke="{RED if n == m else "#6b4526"}" stroke-width="{4 if n == m else 1.6}"/>', text(x0+36*i, y+5, n, 20, INK)]
        i, j = ra.index(m), rc.index(m)
        b += [arrow(x0+36*i, 254, x0+36*j, 312, RED, 4, 12)]
        b += [text(x0+36*3.5, 398, f'{wrong(a)}  →  {wrong(c)}', 26, INK)]
    save('6-push.svg', 760, 430, b, 'On the left the 6 is pushed sideways. In the row of the numbers nothing changes, and the wrong pairs stay 3. On the right the 1 is pushed down. In the row it jumps over the 3 and the 6, and the wrong pairs go from 3 to 5')

    # ---- 3: the last ring and the two ends
    b = ['<rect width="760" height="372" fill="#fbf4e4"/>']
    for x, s, c in ((66, GOAL, GREEN), (444, WRONG, RED)):
        u = 84
        b += [tiles(x, 40, u, 3, s, () if s == GOAL else (5, 6)), f'<path d="M{x+u+4} {40+u+4} h{2*u-8} v{2*u-8} h{-2*u+8} Z" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="{"none" if s == GOAL else "12 8"}"/>']
    b += [text(192, 346, wrong(GOAL), 28, GREEN), text(570, 346, wrong(WRONG), 28, RED)]
    save('6-ends.svg', 760, 372, b, 'Two boxes. On the left all tiles are in order, and below stands 0. On the right the 5 and the 6 have changed places, and below stands 1. In both boxes a frame marks the four last places, in which three tiles go round')

    # ---- 4: midnight at the long table
    b = [*room(480, 356), '<circle cx="110" cy="84" r="44" fill="#fffdf4" stroke="#8a5a2b" stroke-width="8"/>', *(f'<path d="M110 48 v7" stroke="{INK}" stroke-width="2.4" transform="rotate({30*i} 110 84)"/>' for i in range(12)), line(110, 84, 110, 60, INK, 5), line(110, 84, 111, 50, INK, 3), '<path d="M640 34 H766 V212 H640 Z" fill="#22304d" stroke="#8a5a2b" stroke-width="8"/><path d="M640 156 H766 V212 H640 Z" fill="#2f4f6e"/><path d="M703 34 V212 M640 122 H766" stroke="#8a5a2b" stroke-width="5"/>']
    b += [head(218+58*i, 176+10*(i % 2), w, 1.25) for i, w in enumerate((3, 5, 2, 4, 3, 1, 2))]
    b += [champion(704, 440, 1.5, -1), talbrisk(66, 446, 1.3, 1)]
    b += ['<rect x="150" y="312" width="470" height="16" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M176 328 V452 M594 328 V452" stroke="#6b4526" stroke-width="13"/>', *(cup(188+64*i, 312, i != 6, CUPS[i], .92) for i in range(7))]
    b += [person('alice', 300, 468, 1.44, 1, 44), person('oliver', 414, 468, 1.42, 1, 60)]
    save('6-midnight.svg', 800, 480, b, 'It is midnight. On the long table stand seven cups, six upright and the last one upside down. Alice and Oliver stand before the table, and people look over it. On the left is Talbrisk, and on the right at the window stands the champion with the stick')

    # ---- 5: the lamps over the door
    before = set(range(1, 13))-{5}
    before ^= set(LEVERS[1]); after = before ^ set(LEVERS[7])
    b = ['<rect width="720" height="250" fill="#22304d"/>', *(line(0, y, 720, y, '#2b3b5c', 2) for y in range(20, 250, 26)), '<path d="M34 34 H686" stroke="#8a5a2b" stroke-width="10"/>', door(74, 74, after)]
    for k in range(1, 11):
        x = 74+52*k
        b += [f'<rect x="{x-9}" y="150" width="18" height="60" rx="8" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/>', line(x, 180, x, 206 if k == 7 else 156, '#e8d9a8', 6), f'<circle cx="{x}" cy="{212 if k == 7 else 152}" r="9" fill="{RED if k == 7 else GOLD}" stroke="{INK}" stroke-width="2"/>', text(x, 240, k, 17, '#fff')]
    save('6-lamps.svg', 720, 250, b, 'Twelve lamps hang in a row above ten levers. Only the lamps 4, 6, 10, 11 and 12 are lit. The seventh lever is pulled down')

    # ---- 6: seven shells, three turns
    b, c = ['<rect width="720" height="420" fill="#d8c9a6"/>', *(line(0, y, 720, y, '#c4b48f', 2) for y in (108, 206, 304))], (1,)*7
    for k, w in enumerate(((1, 2, 3), (1, 4, 5), (1, 6, 7), ())):
        y = 58+98*k
        b += [shell(80+88*i, y, not c[i]) for i in range(7)]
        b += [f'<circle cx="{80+88*(i-1)}" cy="{y}" r="41" fill="none" stroke="{RED}" stroke-width="4"/>' for i in w]
        b += [text(692, y+9, sum(c), 26, INK)]
        c = turn(c, w)
    save('6-shells.svg', 720, 420, b, 'Four rows of seven mussel shells. In the first row all are dark side up, and the shells 1, 2 and 3 have rings. Then 1, 4 and 5 have rings, then 1, 6 and 7. In the last row all shells show the light side. Beside the rows stand 7, 4, 3 and 0')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="284" rx="8" fill="#e3c9a4" stroke="#6b4526" stroke-width="3"/>', text(209, 62, 3, 40, RED), *(f'<circle cx="{191+18*i}" cy="80" r="5" fill="{RED}"/>' for i in range(3))]
    b += ['<rect x="8" y="214" width="402" height="13" fill="#b98a55" stroke="#6b4526" stroke-width="2"/>', *(cup(43+55*i, 214, i < 2, CUPS[i], .72) for i in range(7)), *(text(43+55*i, 252, i+1, 20, INK) for i in range(7))]
    save('play-still.svg', 418, 292, b, 'Seven cups stand on a table. The first two are upright and the others are upside down. Above them is a 3 with three dots')
