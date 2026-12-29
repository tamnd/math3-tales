"""The pictures of D11 4.1. The heights, the cushions and the marks are the ones of sums.py."""
from math import cos, radians, sin

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, line, person, save, text
from sums import NEED, RING, ROUNDS, SIX, TALL, halfway

CORAL = '#a8202e'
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


def photographer(x, y, s=1.0, look=1):
    """Under the black cloth behind her camera: one sees the camera, the cloth and two boots."""
    g = f'<path d="M-52 -8 L-34 -86 M-8 -8 L-26 -86 M-30 -8 V-86" stroke="#6b4526" stroke-width="6" stroke-linecap="round"/><rect x="-60" y="-10" width="66" height="8" rx="4" fill="#4a4a55"/><circle cx="-46" r="6" fill="{INK}"/><circle cx="-8" r="6" fill="{INK}"/>'
    g += f'<path d="M-92 -72 V-3 H-100 M-76 -72 V-3 H-84" fill="none" stroke="#3b3a36" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-22 -150 C-70 -160 -104 -140 -108 -100 L-112 -40 C-96 -34 -84 -46 -70 -38 C-60 -34 -52 -44 -44 -40 L-40 -84 Z" fill="#26252b" stroke="{INK}" stroke-width="2"/><path d="M-92 -112 L-98 -52 M-72 -120 L-74 -54" stroke="#45434d" stroke-width="2.4" fill="none"/>'
    g += f'<rect x="-46" y="-150" width="58" height="66" rx="4" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/><path d="M12 -142 L30 -136 V-98 L12 -92 Z" fill="#3b3a36"/><rect x="30" y="-132" width="16" height="30" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="42" y="-128" width="5" height="22" fill="#bfe0ea"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def strip(x0, y0, dx, order, tall, unit, cushions, cross=()):
    """The bench as the camera sees it: seat at y0, each head at its height above the seat, cushions below."""
    g = ''
    for i, w in enumerate(order):
        x, r, n = x0+dx*i, FOLK[w][0], cushions[i]
        top = y0-unit*(tall[w]+n)
        g += face(x, top+r, w, 1.0, i in cross, y0-unit*n-top-2*r)
        g += ''.join(f'<rect x="{x-27}" y="{y0-unit*(k+1)+.6:.1f}" width="54" height="{unit-1.2:.1f}" rx="{unit/2.4:.1f}" fill="{"#d98b8b" if k % 2 else "#c96f6f"}" stroke="#7d3b3b" stroke-width="1"/>' for k in range(n))
    return g+f'<rect x="{x0-dx/2}" y="{y0}" width="{dx*len(order)}" height="12" fill="#8a5a2b" stroke="#6b4526" stroke-width="1.6"/>'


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


def room(h, floor):
    return [f'<rect width="800" height="{h}" fill="#efdcb8"/><path d="M0 {floor} H800 V{h} H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in range(floor+24, h, 32))]


if __name__ == '__main__':
    # ---- 1: the hall with the mast
    b = [*room(500, 372), '<path d="M0 0 H800 V60 H0 Z" fill="#bcd6de"/>', *(line(x, 0, x, 60, '#7f9aa3', 3) for x in range(40, 800, 80)), line(0, 60, 800, 60, '#7f9aa3', 5)]
    b += ['<path d="M420 0 H460 L464 372 H416 Z" fill="#a97c4b" stroke="#6b4526" stroke-width="2.4"/>', *(f'<path d="M418 {y} q22 10 44 0" fill="none" stroke="#d8c08c" stroke-width="7"/><path d="M420 {y+9} q21 10 42 0" fill="none" stroke="#b99a5c" stroke-width="5"/>' for y in (170, 214))]
    b += ['<path d="M462 176 C506 230 476 300 516 340 M420 218 C376 260 388 310 358 344" fill="none" stroke="#c9ab6a" stroke-width="5"/>', '<path d="M424 98 L468 88 L472 120 L428 130 Z" fill="#fffdf4" stroke="#6b4526" stroke-width="2"/><path d="M448 92 V126" stroke="#c9c2ae" stroke-width="2"/>', f'<circle cx="447" cy="96" r="3.4" fill="{INK}"/>']
    # the ring of the bench, back half, people, front half
    b += ['<ellipse cx="440" cy="414" rx="270" ry="66" fill="none" stroke="#4a4a55" stroke-width="5"/><ellipse cx="440" cy="392" rx="224" ry="52" fill="#7d5c3e"/><ellipse cx="440" cy="374" rx="200" ry="44" fill="none" stroke="#6b4526" stroke-width="28"/><ellipse cx="440" cy="372" rx="200" ry="44" fill="none" stroke="#b98a55" stroke-width="22"/>']
    P = [(440+200*cos(radians(a)), 372+44*sin(radians(a))) for a in (206, 238, 271, 305, 337, 12, 47, 87, 126, 163)]
    for i in sorted(range(10), key=lambda i: P[i][1]):
        x, y = P[i]; w = RING[i]; r = FOLK[w][0]
        b += [face(x, y-(TALL[w]*3.3+(P[i][1]-328)*.12)-4+r, w, 1.15, False, TALL[w]*2.9-r)]
    b += [photographer(222, 482, .86, 1), talbrisk(690, 474, 1.14, -1, (44, -168)), champion(766, 480, 1.14, -1)]
    b += [person('oliver', 96, 488, 1.16, 1, 30), person('alice', 36, 490, 1.16, 1, 50)]
    save('1-mast.svg', 800, 500, b, 'A mast stands in the middle of a hall and goes out through the glass roof. Ten people sit on a round bench at its foot. On a rail before the bench stands a large camera with a black cloth, and below the cloth one sees two boots. A folded paper is nailed to the mast. Talbrisk points up at it, and the champion stands on the right')

    # ---- 2: the strip before and after three rounds of cushions
    b, u = ['<rect width="800" height="470" fill="#fbf4e4"/>'], 7.6
    for y0, h in ((196, ROUNDS[0]), (430, ROUNDS[3])):
        mid = [(h[i-1]+h[(i+1) % 10])/2 for i in range(10)]
        b += [f'<rect x="20" y="{y0-172}" width="760" height="190" fill="#efe3c6" stroke="#8a5a2b" stroke-width="2"/>', strip(58, y0, 76, RING, TALL, u, [h[i]-TALL[w] for i, w in enumerate(RING)])]
        for i, k in enumerate(halfway(h)):
            x = 58+76*i
            b += [line(x-32, y0-u*mid[i], x-24, y0-u*mid[i], RED, 4), line(x+24, y0-u*mid[i], x+32, y0-u*mid[i], RED, 4)]
            if k: b += [f'<path d="M{x-9} {y0-u*h[i]-20:.1f} l7 8 l13 -16" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']
    save('1-strip.svg', 800, 470, b, 'Two strips with the same ten people in a row. Above, their heads go up and down. Below, most of them sit on red cushions. Two short red lines beside each head show where the middle between the neighbours is. In the lower strip four heads have a green mark')

    # ---- 3: all alike
    b = ['<rect width="800" height="262" fill="#fbf4e4"/><rect x="20" y="24" width="760" height="218" fill="#efe3c6" stroke="#8a5a2b" stroke-width="2"/>', strip(58, 206, 76, RING, TALL, u, [NEED[w] for w in RING])]
    b += [line(24, 206-20*u, 776, 206-20*u, GREEN, 3, 'stroke-dasharray="9 6"'), *(text(58+76*i, 236, NEED[w], 17, INK) for i, w in enumerate(RING))]
    save('1-flat.svg', 800, 262, b, 'The strip with the ten people. All heads touch one straight line. Below them are 0, 3, 9, 2, 1, 4, 3, 6, 5 and 7 cushions')

    # ---- 4: the weights
    b = ['<rect width="720" height="420" fill="#efdcb8"/><path d="M40 60 H680 L700 396 H20 Z" fill="#5a2338" stroke="#8a5a2b" stroke-width="10" stroke-linejoin="round"/>']
    for k, w in enumerate((16, 8, 4, 2, 1)):
        s, y = (1.0, .82, .68, .56, .46)[k], (150, 222, 280, 328, 366)[k]
        for d in ((0,) if not k else (-1, 1)):
            x = 360+d*(0, 190, 150, 112, 78)[k]
            b += [f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 L-28 -52 H28 L34 0 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-9 -52 V-62 H9 V-52" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/><circle cy="-70" r="11" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>{text(0, -14, w, 32, INK)}</g>']
    b += [*(f'<path d="M{x-10} 384 L{x-8} 372 H{x+8} L{x+10} 384 Z" fill="none" stroke="#e8c98a" stroke-width="1.6" stroke-dasharray="3 3"/>' for x in (330, 390)), text(304, 386, '?', 22, '#e8c98a'), text(416, 386, '?', 22, '#e8c98a')]
    save('1-weights.svg', 720, 420, b, 'An open case with velvet. At the top stands one brass weight with 16, below it two with 8, then two with 4, two with 2 and two with 1. Below the last ones two empty places are drawn, with question marks')

    # ---- the still picture of the play
    b, u, h = ['<rect x="4" y="4" width="410" height="262" rx="8" fill="#efe3c6" stroke="#8a5a2b" stroke-width="3"/>'], 13, SIX
    for i in range(-1, 7):
        x, v, w = 65+57.6*i, h[i % 6], 'LSPTFO'[i % 6]
        r = FOLK[w][0]; top = 212-u*(v+3)
        g = face(x, top+r, w, 1, False, 212-top-r)
        b += [f'<g opacity=".35">{g}</g>' if i in (-1, 6) else g]
        if 0 <= i < 6: b += [text(x, 248, v, 20, INK)]
    b += ['<rect x="4" y="212" width="410" height="12" fill="#8a5a2b"/>']
    save('play-still.svg', 418, 270, [f'<clipPath id="c"><rect x="4" y="4" width="410" height="262" rx="8"/></clipPath><g clip-path="url(#c)">{"".join(b)}</g>'], 'Six people of different height sit on a bench. At the left and the right edge one sees pale heads, the neighbours round the corner. Below the six stand the numbers 4, 2, 5, 5, 8 and 7')
