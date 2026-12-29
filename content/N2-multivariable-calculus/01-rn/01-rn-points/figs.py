"""The pictures of N2 1.1. All places are the numbers of sums.py, and one square of the map is one hundred metres."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, ICE = '#dfe9ee', '#f7fafb', '#b9c6cf'
CLOCK, WELL, HUT, ROOF, SHED, LOST = (0, 0), (2, 2), (3, 1), (5, 3), (7, 5), (8, 4)
FUR, FROST = '#8a7768', '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)


def barsev(x, y, s=1.0, look=1, arm=(32, -70)):
    """The mule driver: broad, with a felt hat and a short beard."""
    hair = '<path d="M-14 1 C-14 14 -4 20 5 18 C14 17 16 8 14 3 C8 7 0 7 -6 3 Z" fill="#7b5a3a"/><path d="M-14 -5 C-13 -24 12 -26 14 -6 Z" fill="#4d5a3a"/><path d="M-22 -5 H22" stroke="#4d5a3a" stroke-width="5" stroke-linecap="round"/>'
    front = f'<path d="M0 -100 V-20" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -56 H17" stroke="#c9a66b" stroke-width="5"/>'
    return folk(x, y, s, look, 140, 19, '#8a5a3b', arm, hair, '', front)


def chimney(x, y, board, s=1.0, smoke=False):
    """A roof under the snow with its chimney and the board with the two numbers of the place."""
    g = f'<path d="M-52 0 C-34 -20 34 -20 52 0 Z" fill="#fff" stroke="#b9c6cf" stroke-width="2"/><rect x="-12" y="-52" width="24" height="40" fill="#a5533a" stroke="{INK}" stroke-width="1.3"/><rect x="-16" y="-58" width="32" height="8" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    if smoke: g += '<path d="M0 -62 C-10 -78 12 -88 2 -106" fill="none" stroke="#a9b2b8" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
    if board: g += f'<rect x="-21" y="-42" width="42" height="22" rx="2" fill="{PAPER}" stroke="{WOOD}" stroke-width="3"/>' + text(0, -26, board, 15, extra='font-weight="bold"')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'



def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'


# ---- 1: the platform, the wall of snow, the clock, the map on the ground
b = [f'<rect width="800" height="430" fill="{SKY}"/><path d="M0 0 H215 C228 120 208 230 226 330 L0 330 Z" fill="#fff"/><path d="M215 0 C228 120 208 230 226 330" fill="none" stroke="{ICE}" stroke-width="2"/>']
b += [f'<path d="M640 330 C636 220 668 120 652 0 H800 V330 Z" fill="#fff"/><path d="M640 330 C636 220 668 120 652 0" fill="none" stroke="{ICE}" stroke-width="2"/>', f'<rect y="326" width="800" height="104" fill="{SNOW}"/><path d="M0 328 H650" stroke="{ICE}" stroke-width="2"/>']
b += [chimney(700, 128, '5, 3', .8, True), chimney(742, 232, '3, 1', .95, True)]
b += ['<path d="M34 326 V214 Q34 148 100 148 H140 Q196 148 196 214 V326 Z" fill="#5d6b75"/>']
b += [f'<path d="M58 316 V222 Q58 172 112 172 H132 Q182 172 182 222 V316 Z" fill="#7a3b2e" stroke="{INK}" stroke-width="2"/><rect x="74" y="196" width="38" height="34" rx="4" fill="#ffe7a6" stroke="{INK}"/><rect x="126" y="196" width="38" height="34" rx="4" fill="#ffe7a6" stroke="{INK}"/>']
b += [f'<circle cx="80" cy="262" r="9" fill="#fff4c4" stroke="{INK}"/><circle cx="160" cy="262" r="9" fill="#fff4c4" stroke="{INK}"/><rect x="50" y="284" width="140" height="13" fill="{GOLD}" stroke="{INK}"/><path d="M40 322 H650 M40 313 H650" stroke="#6b7280" stroke-width="3"/>']
b += [f'<path d="M592 326 V150" stroke="{INK}" stroke-width="7"/><circle cx="592" cy="126" r="31" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>', line(592, 126, 592, 106, INK, 3), line(592, 126, 607, 134, INK, 3)]
b += [f'<rect x="568" y="176" width="48" height="25" rx="2" fill="{PAPER}" stroke="{WOOD}" stroke-width="3"/>', text(592, 194, '0, 0', 16, extra='font-weight="bold"')]
b += [person('abel', 262, 350, 1.02, 1, -45), person('oliver', 330, 350, 1.05, 1), person('alice', 398, 350, 1.05, 1, -30), sevlumma(520, 350, 1.12, -1, (32, -48)), cat(566, 350, .8, look=-1)]
b += [f'<path d="M318 362 L488 358 L514 420 L290 424 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M352 371 C380 364 428 366 444 376 C462 390 452 408 420 413 C384 418 346 412 340 396 C337 386 340 376 352 371 Z" fill="#fff" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"/>']
b += [f'<path d="M{x} {y} l9 -9 l9 9" fill="none" stroke="#6b7280" stroke-width="1.6"/>' for x, y in ((306, 412), (312, 392), (322, 376), (462, 372), (470, 396), (478, 412), (456, 412))]
b += [f'<path d="M320 384 C326 396 316 404 322 418 M446 372 C468 380 462 398 486 402" fill="none" stroke="{BLUE}" stroke-width="1.8"/>']
save('1-platform.svg', 800, 430, b, 'A train between two walls of snow, and a map with a white patch in the middle')

# ---- the map of the roofs
S = 76
def grid(x0, y0, nx, ny, s=S, numbers=True):
    P = lambda p: (x0+p[0]*s, y0-p[1]*s)  # noqa: E731
    g = [f'<rect x="{x0-s/2}" y="{y0-ny*s-s/2}" width="{nx*s+s}" height="{ny*s+s}" fill="{SNOW}"/>']
    g += [line(*P((i, 0)), *P((i, ny)), SOFT, 1.2) for i in range(nx+1)]+[line(*P((0, j)), *P((nx, j)), SOFT, 1.2) for j in range(ny+1)]
    if numbers: g += [text(P((i, 0))[0], y0+20, i, 13, '#6b665c') for i in range(1, nx+1)]+[text(x0-14, P((0, j))[1]+5, j, 13, '#6b665c') for j in range(1, ny+1)]
    return P, g
def roof(P, p, c=INK, s=1.0):
    x, y = P(p)
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 9 L0 -9 L20 9 Z" fill="#fff" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/><rect x="-5" y="-17" width="10" height="16" fill="#a5533a" stroke="{INK}"/></g>'
def clock(P, p):
    x, y = P(p)
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'+line(x, y, x, y-9, INK, 2)+line(x, y, x+6, y+3, INK, 2)


# ---- 2: the note, read as a place and read as a step
P, b = grid(66, 372, 9, 4)
b += [clock(P, CLOCK), dot(*P(WELL), BLUE, 10), roof(P, HUT, GREEN, 1.1), roof(P, ROOF, RED), dot(*P(LOST), RED, 8)]
def stairs(p, q, c, dash):
    (x, y), (u, v) = P(p), P(q)
    return f'<path d="M{x} {y} H{u} V{v}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="{dash}" opacity=".75"/>'
b += [stairs(CLOCK, HUT, GREEN, '2 6'), stairs(WELL, ROOF, RED, '8 5'), stairs(ROOF, LOST, RED, '8 5')]
for p, q, c in ((CLOCK, HUT, GREEN), (WELL, ROOF, RED), (ROOF, LOST, RED)):
    (x, y), (u, v) = P(p), P(q)
    d = ((u-x)**2+(v-y)**2)**.5
    b += [arrow(x+18*(u-x)/d, y+18*(v-y)/d, u-24*(u-x)/d, v-24*(v-y)/d, c, 3.6, 13)]
b += [text(P(WELL)[0]-30, P(WELL)[1]-18, 'the well 2, 2', 16, BLUE, 'middle'), text(P(HUT)[0]+30, P(HUT)[1]+24, 'the hut 3, 1', 16, GREEN, 'start'), text(P(ROOF)[0]-10, P(ROOF)[1]-28, 'the wrong roof 5, 3', 16, RED), text(P(LOST)[0], P(LOST)[1]-18, '8, 4', 16, RED), text(P(CLOCK)[0]+4, P(CLOCK)[1]-24, 'the clock', 15, INK, 'middle')]
save('1-roofs.svg', 790, 415, b, 'The same step of three east and one north from the clock, from the well and from the roof')

# ---- 3: two maps with two noughts
b = []
for k, (o, name) in enumerate(((CLOCK, 'the map of Sevlumma'), (SHED, 'the map of Edmund'))):
    s = 45
    Q, g = grid(44+400*k, 316, 7, 5, s, False)
    b += g+[text(44+400*k+3.5*s, 26, name, 18, extra='font-weight="bold"')]
    u, v = Q(o)
    b += [line(Q((0, 0))[0]-12, v, Q((7, 0))[0]+12, v, BLUE, 2.4), line(u, Q((0, 0))[1]+12, u, Q((0, 5))[1]-12, BLUE, 2.4)]
    b += [arrow(Q(HUT)[0]+9, Q(HUT)[1]-9, Q(SHED)[0]-13, Q(SHED)[1]+13, RED, 3.4, 12), roof(Q, HUT, GREEN, .8), roof(Q, ROOF, RED, .8), roof(Q, SHED, INK, .8)]
    for p, dx, dy in ((HUT, -4, 30), (ROOF, 42, 16), (SHED, -44, 24)):
        n = f'{p[0]-o[0]}, {p[1]-o[1]}'.replace('-', '−')
        x, y = Q(p)
        b += [f'<rect x="{x+dx-23}" y="{y+dy-15}" width="46" height="20" rx="3" fill="{PAPER}" opacity=".94"/>', text(x+dx, y+dy, n, 15, extra='font-weight="bold"')]
b += [line(401, 14, 401, 332, SOFT, 2)]
save('1-noughts.svg', 802, 345, b, 'The hut, the roof and the shed on two maps. The noughts are different, and the arrow is the same')

# ---- 4: the segment
b, X, Y, T = [], lambda t: 90+560*t, lambda t: 200-120*t, ((0, '0'), (.25, '¼'), (.5, '½'), (.75, '¾'), (1, '1'))
b += [line(X(-.12), Y(-.12), X(1.12), Y(1.12), SOFT, 3, 'stroke-dasharray="4 8"'), arrow(X(0), Y(0), X(1)-16, Y(1)+3.4, RED, 5, 16)]
b += [dot(X(t), Y(t), BLUE if t in (0, 1) else GOLD, 9) for t, _ in T]+[text(X(t)-8, Y(t)-20, n, 21, extra='font-weight="bold"') for t, n in T]
b += [text(X(0)+4, Y(0)+34, 'the hut 3, 1', 16), text(X(.25)+16, Y(.25)+32, '4, 2', 16), text(X(.5)+26, Y(.5)+32, 'the First Hut 5, 3', 16), text(X(.75)+16, Y(.75)+32, '6, 4', 16), text(X(1)+6, Y(1)+34, 'the shed 7, 5', 16)]
save('1-segment.svg', 760, 250, b, 'The points between the hut and the shed, with the part of the step that has been walked')

# ---- the still picture of the play
P, b = grid(40, 252, 9, 5, 42, True)
b += [clock(P, CLOCK), roof(P, HUT, GREEN), dot(*P(WELL), BLUE, 6)]
x, y = P(LOST)
b += [barsev(x, y+14, .42, -1), text(P(HUT)[0]+26, P(HUT)[1]+18, '3, 1', 14, GREEN, 'start'), text(x+26, y+6, '8, 4', 14, INK, 'start')]
save('play-still.svg', 450, 285, b, 'Squares of snow. Barsev stands at 8, 4, and the hut is at 3, 1')
