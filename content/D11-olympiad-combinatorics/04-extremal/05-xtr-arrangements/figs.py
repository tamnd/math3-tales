"""The pictures of D11 4.5. The orders, the quarrels and the threads are the ones of sums.py."""
from math import cos, radians, sin

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, line, person, save
from sums import BLUE as BLUE_B
from sums import ENEMIES, FRIENDS, GOOD, TEN, THREADS, crossings, length, uncross
from sums import RED as RED_B

TALL = dict(F=20, E=17, S=11, C=18, M=19, P=16, H=17, O=14, T=15, L=13)   # as in 4.1
FOLK = dict(F=(20, '#5f8f6b'), E=(16, '#b0543a'), S=(13, '#c2410c'), C=(16, '#8b9096'), M=(16, '#35506e'), P=(15, '#8c5a78'), H=(15, '#c79a2b'), O=(15, '#6b6aa0'), T=(16, '#7a5230'), L=(14, '#3f7a4c'))


def face(x, y, who, s=1.0, cross=False, body=34):
    """One of the ten, head and shoulders; (x, y) is the middle of the head, body is the length of the coat below it."""
    r, c = FOLK[who]
    g = f'<path d="M{-r-7} {r+body} V{r+14} C{-r-7} {r-1} {r+7} {r-1} {r+7} {r+14} V{r+body} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    if who == 'P': g += ''.join(f'<path d="M{d*12} -6 C{d*22} 2 {d*17} 14 {d*20} 26" fill="none" stroke="#7a5230" stroke-width="6" stroke-linecap="round"/><circle cx="{d*20}" cy="24" r="3.4" fill="{RED}"/>' for d in (-1, 1))
    if who == 'O': g += '<circle cy="-17" r="7" fill="#b9b4a6" stroke="#8f8a7c"/>'
    if who == 'T': g += f'<path d="M0 {r+3} L-7 {r+body} H7 Z" fill="#f6efe0"/><ellipse cx="-15" cy="1" rx="5" ry="7" fill="#e9e6de"/><ellipse cx="15" cy="1" rx="5" ry="7" fill="#e9e6de"/>'
    g += f'<circle r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>'
    if who == 'F': g += '<path d="M0 8 C-5 4 -11 7 -14 12 C-8 14 -3 13 0 10 C3 13 8 14 14 12 C11 7 5 4 0 8 Z" fill="#5a4632"/><path d="M-20 -4 C-18 -9 -16 -12 -14 -14 M20 -4 C18 -9 16 -12 14 -14" stroke="#5a4632" stroke-width="4"/>'
    if who == 'E': g += '<path d="M-16 -2 C-18 -22 14 -24 16 -3 C8 -8 0 -9 -5 -10 C-8 -6 -12 -3 -16 -2 Z" fill="#8a4a2b"/>'
    if who == 'S': g += f'<path d="M-13 -4 A13 13 0 0 1 13 -4 H21" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    if who == 'C': g += f'<path d="M-17 -6 C-16 -20 14 -20 17 -6 Z" fill="#5a5f66" stroke="{INK}" stroke-width="1.4"/><path d="M-19 -5 H21" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M10 {r+11} L13 {r+27} H25 L28 {r+11} Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.4"/><path d="M14 {r+11} V{r+4} M19 {r+11} V{r+2} M24 {r+11} V{r+5}" stroke="{GOLD}" stroke-width="3.4"/>'
    if who == 'M': g += f'<path d="M-15 -7 H15 L17 -15 C8 -20 -8 -20 -17 -15 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -7 H15" stroke="#35506e" stroke-width="4"/><path d="M-13 5 C-10 17 10 17 13 5 C6 9 -6 9 -13 5 Z" fill="#a9873a"/>'
    if who == 'P': g += '<path d="M-15 0 C-16 -20 16 -20 15 0 C10 -7 4 -10 0 -12 C-4 -10 -10 -7 -15 0 Z" fill="#7a5230"/>'
    if who == 'O': g += '<path d="M-15 -1 C-16 -19 16 -19 15 -1 C8 -9 -8 -9 -15 -1 Z" fill="#b9b4a6"/><g fill="none" stroke="#3b3a36" stroke-width="1.2"><circle cx="-5" cy="1" r="4.4"/><circle cx="5" cy="1" r="4.4"/></g>'
    if who == 'H': g += f'<path d="M-9 -9 C-9 -19 9 -19 9 -9 Z" fill="#7a2f52" stroke="{INK}" stroke-width="1.4"/><path d="M-22 -8 H22" stroke="#7a2f52" stroke-width="5" stroke-linecap="round"/><path d="M8 -12 C14 -34 34 -34 36 -22 C28 -26 18 -18 8 -12 Z" fill="#4f9bb0" stroke="{INK}" stroke-width="1.1"/>'
    if who == 'L': g += f'<path d="M-15 8 C-20 -20 20 -20 15 8 C12 -6 -12 -6 -15 8 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M12 {r+5} C20 {r-3} 27 {r+3} 24 {r+10} C22 {r+18} 28 {r+20} 26 {r+26}" fill="none" stroke="#a8202e" stroke-width="5" stroke-linecap="round"/><circle cx="15" cy="{r+2}" r="1.3" fill="#fff"/>'
    if cross: g += f'<path d="M-9 -5 L-2 -1 M9 -5 L2 -1" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M-6 {r*.55+2:.1f} q3 -5 6 0 q3 5 6 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/><circle cx="-5" cy="1" r="1.6" fill="{INK}"/><circle cx="5" cy="1" r="1.6" fill="{INK}"/>'
    else: g += f'<circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/>'+('' if who in 'FM' else f'<path d="M-4 {r*.5:.1f} q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def strip(x0, y0, dx, order, tall, unit, cushions, cross=()):
    """The bench as the camera sees it: seat at y0, each head at its height above the seat, cushions below."""
    g = ''
    for i, w in enumerate(order):
        x, r, n = x0+dx*i, FOLK[w][0], cushions[i]
        top = y0-unit*(tall[w]+n)
        g += face(x, top+r, w, 1.0, i in cross, y0-unit*n-top-2*r)
        g += ''.join(f'<rect x="{x-27}" y="{y0-unit*(k+1)+.6:.1f}" width="54" height="{unit-1.2:.1f}" rx="{unit/2.4:.1f}" fill="{"#d98b8b" if k % 2 else "#c96f6f"}" stroke="#7d3b3b" stroke-width="1"/>' for k in range(n))
    return g+f'<rect x="{x0-dx/2}" y="{y0}" width="{dx*len(order)}" height="12" fill="#8a5a2b" stroke="#6b4526" stroke-width="1.6"/>'


def champion(x, y, s=1.0, look=1, arm=(32, -70), stick=True):
    """The champion, seen from behind: slim, a white suit, gloves and a stick."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -46 V-3 H0 M6 -46 V-3 H12" fill="none" stroke="#e4e3e8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -2 H1 M3 -2 H14" stroke="#8c8a93" stroke-width="5" stroke-linecap="round"/>'
    if stick: g += f'<path d="M-24 -62 V-2" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="-24" cy="-64" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += '<path d="M-11 -108 H11 L13 -44 H-13 Z" fill="#fff" stroke="#c9c7d0" stroke-width="2.4" stroke-linejoin="round"/><path d="M0 -70 V-46" stroke="#c9c7d0" stroke-width="1.6"/>'
    g += f'<path d="M9 -103 L{ax} {ay}" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M9 -103 L{ax} {ay}" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += f'<path d="M-4 -116 V-106 H4 V-116 Z" fill="{SKIN}"/><circle cx="0" cy="-124" r="13" fill="#4a4038"/><path d="M-13 -119 a3 4 0 0 0 0 7 M13 -119 a3 4 0 0 1 0 7" fill="{SKIN}" stroke="{SKIN}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def door(x, y, lit, n=12, dx=52, r=17):
    """The twelve lamps in a row; a dark one is empty with a cross-bar."""
    g = ''
    for i in range(1, n+1):
        c = x+dx*(i-1)
        g += f'<path d="M{c} {y-34} V{y-r}" stroke="{INK}" stroke-width="2.4"/>'
        if i in lit: g += f'<circle cx="{c}" cy="{y}" r="{r+9}" fill="#ffe79a" opacity=".45"/>'
        g += f'<circle cx="{c}" cy="{y}" r="{r}" fill="{"#ffd84a" if i in lit else "#39415a"}" stroke="{INK}" stroke-width="2.4"/>'
    return g


def at(i, x0=0.0, y0=0.0):
    """Place i on the round bench, 0 is at the top, going with the clock."""
    a = radians(36*i)
    return x0+209+150*sin(a), y0+186-128*cos(a)


def bench(order, x0=0.0, y0=0.0, part=(), good=()):
    """The ten round the mast. part: places with the red band, good: seams with a green tick; seams with a quarrel get a red flash."""
    n, g = len(order), f'<ellipse cx="{x0+209}" cy="{y0+200}" rx="150" ry="128" fill="none" stroke="#8a5a2b" stroke-width="30"/><ellipse cx="{x0+209}" cy="{y0+200}" rx="150" ry="128" fill="none" stroke="#c99a5b" stroke-width="24"/>'
    if part:
        p = [(x0+209+150*sin(radians(a)), y0+200-128*cos(radians(a))) for a in range(36*part[0]-12, 36*part[-1]+13, 4)]
        g += '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)+f'" fill="none" stroke="{RED}" stroke-width="24" stroke-linecap="round" opacity=".75"/>'
    g += f'<circle cx="{x0+209}" cy="{y0+200}" r="13" fill="#a97c4b" stroke="{INK}" stroke-width="2"/>'
    for i in sorted(range(n), key=lambda i: at(i)[1]):
        x, y = at(i, x0, y0); g += face(x, y, order[i], 1.0, quarrel(order[i-1], order[i]) or quarrel(order[i], order[(i+1) % n]), 22)
    for i in range(n):
        a = radians(36*i+18); x, y = x0+209+178*sin(a), y0+192-160*cos(a)
        if quarrel(order[i], order[(i+1) % n]): g += f'<path transform="translate({x:.1f} {y:.1f})" d="M4 -17 L-9 3 H0 L-5 17 L10 -4 H1 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
        elif i in good: g += f'<path d="M{x-10:.1f} {y:.1f} l7 9 l14 -18" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return g


def quarrel(a, b):
    return b in ENEMIES[a]


def laughing(x, y, s=1.0):
    """Oliver sits on the planks, and his eyes are shut."""
    g = '<path d="M-4 -10 L30 -30 L40 -4 H50 M4 -8 L38 -16 L52 -3 H62" fill="none" stroke="#4a4a55" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-13 -52 H11 L14 -4 H-15 Z" fill="#2f6f8f" stroke="#2f6f8f" stroke-width="6" stroke-linejoin="round"/>'
    g += ''.join(f'<path d="M-15 {v} H13" stroke="#fff" stroke-width="3" opacity=".75"/>' for v in (-42, -30, -18))
    g += f'<path d="M8 -46 L22 -28 L2 -20" fill="none" stroke="{PAPER}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 -46 L22 -28 L2 -20" fill="none" stroke="#2f6f8f" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="2" cy="-20" r="4.6" fill="{SKIN}"/>'
    g += f'<g transform="translate(-3 -73) rotate(-16)"><circle r="15.5" fill="{SKIN}"/><path d="M-16.5 3 C-20 -20 12 -26 15.5 -4 C6 -3 -2 -8 -6 -9 C-8 -3 -11 2 -16.5 3 Z M-4 -18 l5 -8 l1 8 Z" fill="#8a5a2b"/><path d="M-3 0 q3 -4 6 0 M7 0 q3 -4 6 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/><path d="M-2 5 C2 4 8 4 11 5 C10 13 1 13 -2 5 Z" fill="#7a2a2a"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: five who come next, and four enemies
    b = ['<rect width="800" height="330" fill="#fbf4e4"/>', '<rect x="16" y="20" width="768" height="134" rx="10" fill="#f0e2c3"/>', '<rect x="16" y="176" width="768" height="134" rx="10" fill="#dfe8d8"/>']
    b += [face(74, 78, 'H', 1.25, False, 24), face(74, 234, 'L', 1.25, False, 24), line(138, 34, 138, 140, '#b99a5c', 2.4), line(138, 190, 138, 296, '#8fa58a', 2.4)]
    for k, w in enumerate(c for c in TEN if c in FRIENDS['H']):
        x, y = 210+128*k, TEN[(TEN.index(w)+1) % 10]
        b += [face(x, 78, w, 1.1, False, 24), f'<path d="M{x} 140 V186 m-9 -10 l9 12 l9 -12" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>']
        if quarrel('L', y): b += [face(x, 234, y, 1.1, True, 24), f'<path d="M{x+26} 262 l24 24 m0 -24 l-24 24" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>']
        else: b += [f'<circle cx="{x}" cy="243" r="52" fill="#fffdf4" stroke="{GREEN}" stroke-width="6"/>', face(x, 234, y, 1.1, False, 24)]
    save('5-count.svg', 800, 330, b, 'Above, beside the woman with the feather hat, her five friends: the sailor, the small son, the old lady, the cup turner and the man with the chips. An arrow goes from each of them down to the one who comes next on the bench. Below, beside the lizard keeper, these five. Four of them have a red cross, and the woman with the plaits has a green ring')

    # ---- 2: the turn
    i = TEN.index('H'); old = TEN[i:]+TEN[:i]; j = GOOD.index('H'); new = GOOD[j:]+GOOD[:j]
    b = ['<rect width="800" height="400" fill="#fbf4e4"/>', bench(old, -16, 0, (1, 2, 3, 4)), bench(new, 398, 0, (1, 2, 3, 4), (0, 4)), f'<path d="M386 200 h26 m-10 -9 l11 9 l-11 9" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']
    save('5-turn.svg', 800, 400, b, 'The round bench twice. Left: the woman with the feather hat is at the top, and after her come the lizard keeper, the elder son, the sailor and the small son, on a red band. A red flash is between the hat and the lizard keeper. Right: the four on the band sit in the opposite order, and at both ends of the band there is a green tick')

    # ---- 3: the photograph
    u = 6.6; b = ['<rect width="800" height="300" fill="#7a5a44"/>', '<rect x="10" y="12" width="780" height="276" fill="#d6b15c" stroke="#6b4526" stroke-width="3"/>', '<rect x="26" y="28" width="748" height="244" fill="#efe3c6" stroke="#8a5a2b" stroke-width="2"/>']
    b += [person('edmund', 207, 246, 1.42, -1), person('edmund', 577, 250, 1.46, 1)]
    b += [strip(67, 244, 74, GOOD, TALL, u, [20-TALL[w] for w in GOOD])]
    save('5-photo.svg', 800, 300, b, 'A long photograph in a golden frame. Ten people sit side by side on cushions, all heads are at the same height, and all of them look friendly. Behind the row Edmund stands twice, once on the left and once on the right')

    # ---- 4: the threads
    b = ['<rect width="800" height="330" fill="#e6d3ad"/>']
    for k, m in enumerate(uncross(THREADS)):
        dx = 200*k-40
        if k: b += [line(200*k, 24, 200*k, 306, '#c2a878', 2)]
        b += [line(RED_B[i][0]+dx, RED_B[i][1]+14, BLUE_B[m[i]][0]+dx, BLUE_B[m[i]][1]+14, '#5a4a3a', 3.4) for i in range(4)]
        for i, j in crossings(m):
            (x1, y1), (x2, y2), (x3, y3), (x4, y4) = RED_B[i], BLUE_B[m[i]], RED_B[j], BLUE_B[m[j]]
            t = ((x3-x1)*(y4-y3)-(y3-y1)*(x4-x3))/((x2-x1)*(y4-y3)-(y2-y1)*(x4-x3))
            b += [f'<circle cx="{x1+t*(x2-x1)+dx:.1f}" cy="{y1+t*(y2-y1)+14:.1f}" r="13" fill="none" stroke="{GOLD}" stroke-width="4.5"/>']
        for p, c in [(q, RED) for q in RED_B]+[(q, '#3d8fb0') for q in BLUE_B]:
            x, y = p[0]+dx, p[1]+14
            b += [f'<circle cx="{x}" cy="{y}" r="11" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{x-3}" cy="{y}" r="1.8" fill="#fff"/><circle cx="{x+3}" cy="{y}" r="1.8" fill="#fff"/>']
        b += [line(200*k+16, 296, 200*k+16+length(m)*10.8, 296, '#5a4a3a', 7)]
    save('5-threads.svg', 800, 330, b, 'Four pictures of the same four red and four blue buttons with threads between them. Golden rings show the crossings: one, two, one and none. The bar below each picture shows the length of all the threads together, and it gets shorter each time')

    # ---- 5: the door after the evening
    b = ['<rect width="800" height="420" fill="#1f2f4d"/>', '<rect x="60" y="20" width="680" height="330" fill="#7a4a3a" stroke="#4a2c22" stroke-width="4"/>', *(line(62, y, 738, y, '#6b3f31', 2) for y in range(44, 350, 26)), '<path d="M0 350 H800 V420 H0 Z" fill="#7d5c3e"/>', *(line(0, y, 800, y, '#5f452e', 2) for y in (372, 396))]
    b += ['<rect x="84" y="46" width="632" height="76" rx="8" fill="#2b2a2e"/>', door(114, 90, {5}), '<rect x="516" y="136" width="204" height="50" fill="#d6b15c" stroke="#4a2c22" stroke-width="2.4"/><rect x="522" y="142" width="192" height="38" fill="#efe3c6"/>']
    b += [f'<circle cx="{535+18.5*i}" cy="157" r="6" fill="{SKIN}"/><path d="M{527+18.5*i} 180 v-8 q8 -11 16 0 v8 Z" fill="{FOLK[w][1]}"/>' for i, w in enumerate(GOOD)]
    for i in range(1, 11):
        x = 110+40*(i-1); down = i == 4
        b += [f'<rect x="{x-12}" y="226" width="24" height="48" rx="4" fill="#4a4a55" stroke="{INK}" stroke-width="2"/>', line(x, 250, x, 282 if down else 218, '#c9c7d0', 5), f'<circle cx="{x}" cy="{284 if down else 216}" r="8" fill="{RED if down else GOLD}" stroke="{INK}" stroke-width="2"/>']
    b += ['<path d="M560 350 V200 H676 V350 Z" fill="#3a2a22" stroke="#4a2c22" stroke-width="5"/><path d="M570 350 V210 H618 V350 Z" fill="#8a5a2b"/><circle cx="610" cy="282" r="4" fill="#d6b15c"/>']
    b += [laughing(300, 400, 1.3), person('alice', 432, 402, 1.25, -1, -20), champion(748, 404, 1.12, 1)]
    save('5-lamp.svg', 800, 420, b, 'The door of the arcade at night. Of the twelve lamps in the row only the fifth is lit. Of the ten levers the fourth is down. A long photograph hangs below the lamps. Oliver sits on the planks and laughs with his eyes shut, Alice stands beside him, and the champion goes away on the right')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="372" rx="8" fill="#efe3c6" stroke="#8a5a2b" stroke-width="3"/>', bench(TEN)]
    save('play-still.svg', 418, 380, b, 'Ten people on a round bench with a mast in the middle. Between the woman with the feather hat and the lizard keeper is a red flash')
