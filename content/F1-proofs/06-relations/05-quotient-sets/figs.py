"""The pictures of F1 6.5: the banners in the town hall, two questions to one guild, ten spokes, the pole without a cloth."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, cat, line, person, save, text

STONE, STONE2, WOOD, WALL = '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8'
SIX = ('#f0cf8a', '#bcd3dd', '#e2b19f', '#c0d4b0', '#d3c3e2', '#f2d0de')
ELBOWS = ('clara', dict(h=120, coat='#c9a57a', hair='#8a8378'))
BOY = ('oliver', dict(h=92, coat='#efe6cf', hair='#b9834a'))


def mayor(x, y, s=1.0, look=1, arm=None):
    """Grovexa, the mayor: tall, a dark green gown, a silver chain."""
    g = person(('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="#d9dde0" stroke-width="3.6"/><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="{INK}" stroke-width=".7"/><circle cx="1" cy="-68" r="6" fill="#d9dde0" stroke="{INK}"/></g>'


def gavonn(x, y, s=1.0, look=1, arm=None, candle=False):
    """Gavonn: a long nightshirt, bare feet, flour in the eyebrows, a cap."""
    g = person(('bernard', dict(h=126, coat='#e9e4d6', hair='#8a5a2b', legs='#e8c9a8')), x, y, s, look, arm)
    d = f'<path d="M-13 -86 Q-20 -40 -24 -12 Q0 -6 26 -12 Q20 -44 15 -86 Z" fill="#f1efe8" stroke="{INK}" stroke-width="1.8"/><path d="M1 -84 V-52" stroke="{INK}" stroke-width="1"/><circle cx="1" cy="-74" r="1.6" fill="{INK}"/><circle cx="1" cy="-62" r="1.6" fill="{INK}"/>'
    if candle: d += f'<rect x="30" y="-84" width="6" height="18" fill="#fff" stroke="{INK}"/><path d="M33 -98 q6 8 0 13 q-6 -5 0 -13 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>'
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def master(k, x, y, s=1.0, look=1, arm=None):
    """The master of the Oven, broad, with a pretzel on a ribbon, or the master of the Wheel, long and thin, with a small wheel."""
    if k == 'oven':
        g = person(('clara', dict(h=112, coat='#c98f3a', hair='#6b4a2e')), x, y, s*1.14, look, arm)
        d = '<path d="M-10 -84 Q1 -66 12 -84" fill="none" stroke="#a5502f" stroke-width="3"/><path d="M1 -64 C-13 -78 -16 -56 1 -52 C18 -56 15 -78 1 -64 M-7 -53 L6 -66 M9 -53 L-4 -66" fill="none" stroke="#7a4a1f" stroke-width="3.6" stroke-linecap="round"/>'
        return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'
    g = person(('bernard', dict(h=150, coat='#5b7a4a', hair='#3a3530')), x, y, s, look, arm)
    d = f'<path d="M-10 -104 Q2 -84 14 -104" fill="none" stroke="{GOLD}" stroke-width="2.6"/><circle cx="2" cy="-82" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><path d="M-7 -82 H11 M2 -91 V-73 M-4 -88 L8 -76 M8 -88 L-4 -76" stroke="{INK}" stroke-width="1.3"/>'
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def banner(x, y, w=104, h=150, cloth=True):
    """A crossbar with four rings, and the cloth, if there is one."""
    g = f'<rect x="{x-w/2-8}" y="{y-8}" width="{w+16}" height="7" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'
    if cloth: g += f'<path d="M{x-w/2} {y+6} H{x+w/2} V{y+h} L{x+w/4} {y+h-14} L{x} {y+h} L{x-w/4} {y+h-14} L{x-w/2} {y+h} Z" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'
    return g+''.join(f'<circle cx="{x-w/2+8+i*(w-16)/3:.1f}" cy="{y+3}" r="5" fill="none" stroke="{GOLD}" stroke-width="2.6"/>' for i in range(4))


def clock(x, y, r, hour, c=INK):
    a = pi*hour/6
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{c}" stroke-width="{r*.12:.1f}"/>'+''.join(line(round(x+r*.76*sin(pi*k/6), 1), round(y-r*.76*cos(pi*k/6), 1), round(x+r*.88*sin(pi*k/6), 1), round(y-r*.88*cos(pi*k/6), 1), c, 1.4) for k in range(12))+line(x, y, round(x+r*.48*sin(a), 1), round(y-r*.48*cos(a), 1), c, r*.12)+line(x, y, x, y-r*.7, c, r*.08)


def paws(x, y, c=RED): return f'<g fill="{c}"><ellipse cx="{x}" cy="{y}" rx="4.6" ry="3.6"/><circle cx="{x-5}" cy="{y-5}" r="1.8"/><circle cx="{x}" cy="{y-7}" r="1.8"/><circle cx="{x+5}" cy="{y-5}" r="1.8"/></g>'


def head(x, y, c, s=1.0, hair='#6b4a2e', cap=None):
    g = f'<path d="M-15 32 Q-16 8 0 8 Q16 8 15 32 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/><circle cx="0" cy="-4" r="12" fill="#fbe9d3" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -4 Q-13 -18 0 -17 Q13 -18 12 -4 Q6 -12 -12 -4 Z" fill="{hair}"/><circle cx="-4" cy="-2" r="1.5" fill="{INK}"/><circle cx="5" cy="-2" r="1.5" fill="{INK}"/><path d="M-3 4 h7" stroke="{INK}" stroke-width="1.4"/>'
    if cap: g += f'<path d="M-13 -9 Q-14 -26 0 -26 Q14 -26 13 -9 Z" fill="{cap}" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def go(x1, y1, x2, y2, c, w=2.6):
    d = ((x2-x1)**2+(y2-y1)**2)**.5; ux, uy = (x2-x1)/d, (y2-y1)/d; bx, by = x2-11*ux, y2-11*uy
    return f'<path d="M{x1} {y1} L{bx:.1f} {by:.1f}" stroke="{c}" stroke-width="{w}"/><path d="M{x2} {y2} L{bx-5.5*uy:.1f} {by+5.5*ux:.1f} L{bx+5.5*uy:.1f} {by-5.5*ux:.1f} Z" fill="{c}"/>'


if __name__ == '__main__':
    # ---- 1: three banners are painted, two are white
    b = [f'<rect width="760" height="400" fill="{WALL}"/><rect y="330" width="760" height="70" fill="#c9a77c"/>']+[line(0, y, 760, y, '#b08c60', 1.4) for y in (344, 362, 384)]
    for x in (84, 232, 380, 528, 676): b.append(banner(x, 34, 116, 158))
    b += [clock(84, 74, 21, 4, RED), text(84, 156, '4', 54, RED), text(232, 136, '48', 62, RED), text(380, 136, '61', 62, RED)]
    b += [f'<path d="M352 146 q-2 12 0 20 M398 146 q2 14 0 26" stroke="{RED}" stroke-width="3.4" stroke-linecap="round" fill="none"/>']
    b += [mayor(300, 382, 1.24, 1, 58)]
    hx, hy = 300+1.24*(7+42*cos(58*pi/180)), 382+1.24*(-138+42-42*sin(58*pi/180))
    b += [f'<g transform="translate({hx:.1f} {hy:.1f}) rotate(24)"><rect x="-3" y="-26" width="6" height="34" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><rect x="-10" y="-34" width="20" height="9" fill="#a4a8ae" stroke="{INK}" stroke-width="1.4"/><path d="M-10 -34 L-8 -52 L-3 -46 L1 -54 L5 -46 L10 -52 V-34 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/></g>']
    b += [person(ELBOWS, 430, 384, 1.16, -1, 62), person(BOY, 512, 388, 1.2, -1, 20), gavonn(588, 384, 1.14, -1), master('oven', 680, 386, 1.14, -1, None)]
    b += [f'<path d="M150 336 h50 l-6 46 h-38 Z" fill="#a4a8ae" stroke="{INK}" stroke-width="2.2"/><ellipse cx="175" cy="336" rx="25" ry="7" fill="{RED}" stroke="{INK}" stroke-width="2.2"/><path d="M150 336 q25 -44 50 0" fill="none" stroke="{INK}" stroke-width="2"/>', cat(100, 384, .95)]
    b += [paws(x, y) for x, y in ((28, 390), (54, 380), (134, 392), (222, 390), (250, 378))]
    save('1-banners.svg', 760, 400, b, 'Five banners on a wall. On the first is a clock and the number 4, on the second the number 48, on the third the number 61 in wet red paint. Two are still white. The mayor holds the brush. An elderly lady, an apprentice, Gavonn and the master of the Oven look at the 61, and the cat sits beside the bucket')

    # ---- 2: two questions to the same guild
    b = [f'<rect width="760" height="330" fill="{PAPER}"/>', line(380, 20, 380, 310, STONE2, 2, 'stroke-dasharray="6 7"')]
    F = [(60, 56, '#efe6cf', '#b9834a', None, '14'), (150, 74, '#c98f3a', '#6b4a2e', None, '44'), (60, 160, '#c9a57a', '#8a8378', None, '61'), (150, 178, '#e9e4d6', '#8a5a2b', '#fff', '53'), (60, 262, '#8a7a55', '#3a3530', None, '30'), (150, 270, '#7a5a6c', '#b9834a', None, '19')]
    for k in (0, 1):
        ox = k*380
        b.append(f'<rect x="{ox+18}" y="18" width="178" height="294" rx="66" fill="#c98f3a" fill-opacity=".16" stroke="#c98f3a" stroke-width="4"/>')
        for j, (x, y, *_, age) in enumerate(F):
            if k == 0: b.append(go(ox+x+20, y+4, 272, round(166+(y-166)*.17), INK, 2.2))
            else: b.append(go(ox+x+20, y+4, ox+286, 40+j*50, RED, 2.2)+f'<rect x="{ox+290}" y="{21+j*50}" width="54" height="38" rx="6" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'+text(ox+317, 49+j*50, age, 25))
        b += [head(ox+x, y, c, 1.02, h, cap) for x, y, c, h, cap, _ in F]
    b.append(clock(318, 166, 42, 2))
    save('2-arrows.svg', 760, 330, b, 'The same six people twice. On the left an arrow runs from each of them to one clock that shows two. On the right each arrow runs to another number: 14, 44, 61, 53, 30 and 19')

    # ---- 3: ten spokes
    b = [f'<rect width="760" height="440" fill="{PAPER}"/>']; X, Y = 240, 222
    at = lambda n: (X+(58+n*3.9)*sin(2*pi*n/10), Y-(58+n*3.9)*cos(2*pi*n/10)*.96)
    HOT = {7: '#f0cf8a', 8: '#bcd3dd', 5: '#e2b19f'}
    for d in range(10):
        a = 2*pi*d/10; c = HOT.get(d); b.append(line(round(X+52*sin(a), 1), round(Y-50*cos(a), 1), round(X+198*sin(a), 1), round(Y-190*cos(a), 1), c or '#ddd5c3', 34 if c else 3))
    p = [at(n/8) for n in range(39*8+1)]; b.append('<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)+f'" fill="none" stroke="{INK}" stroke-width="1.6" stroke-opacity=".5"/>')
    for n in range(40):
        x, y = at(n); b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13.5" fill="{HOT.get(n % 10, "#fffdf4")}" stroke="{INK}" stroke-width="1.5"/>'+text(round(x, 1), round(y+5.5, 1), str(n), 15.5))
    for j, (u, v) in enumerate(((7, 8), (17, 8), (27, 18), (7, 28))):
        y = 92+j*78
        for x, n in ((536, u), (614, v), (704, u+v)): b.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{HOT[n % 10]}" stroke="{INK}" stroke-width="2"/>'+text(x, y+9, str(n), 25))
        b += [text(575, y+9, '+', 27), text(660, y+9, '=', 27)]
        assert (u+v) % 10 == 5
    save('3-spokes.svg', 760, 440, b, 'The numbers from 0 to 39 on a spiral with ten spokes, so that all numbers with the same last digit are on one spoke. The spokes of 7, 8 and 5 are coloured. On the right: 7 + 8 = 15, 17 + 8 = 25, 27 + 18 = 45 and 7 + 28 = 35')

    # ---- 4: the kettle and the pole
    b = ['<rect width="760" height="400" fill="#4f4a52"/><rect y="322" width="760" height="78" fill="#6a6058"/>']+[f'<path d="M{x} {y} h{w}" stroke="#5f5963" stroke-width="3" stroke-linecap="round"/>' for x, y, w in ((40, 50, 60), (170, 96, 40), (330, 40, 70), (470, 110, 50), (640, 60, 60), (80, 200, 40), (420, 210, 50), (690, 190, 40))]
    b += [f'<path d="M150 386 l28 -30 h150 l28 30 Z" fill="#5a3a25" stroke="{INK}" stroke-width="2"/><path d="M196 356 q12 -34 26 -4 q12 -40 28 0 q14 -36 30 4 Z" fill="#ffb84d" stroke="{RED}" stroke-width="3"/>', f'<path d="M136 226 Q140 352 252 352 Q364 352 368 226 Z" fill="#7a5a4a" stroke="{INK}" stroke-width="3"/><ellipse cx="252" cy="226" rx="116" ry="28" fill="#9a9792" stroke="{INK}" stroke-width="3"/><path d="M178 226 q14 -9 28 0 M286 232 q14 -9 28 0 M232 216 q10 -6 20 0" fill="none" stroke="#7b7873" stroke-width="3"/>']
    b += [text(206, 236, '0', 30, RED), text(320, 226, '1', 30, RED), '<path d="M226 190 q-14 -22 2 -40 q12 -18 -2 -38 M262 184 q12 -20 0 -36" fill="none" stroke="#cfcabd" stroke-width="4" stroke-opacity=".5" stroke-linecap="round"/>']
    b += [gavonn(414, 386, 1.36, -1, 22)]
    hx, hy = 414-1.36*(7+42*cos(22*pi/180)), 386+1.36*(-126+42-42*sin(22*pi/180))
    b += [f'<path d="M{hx+14:.1f} {hy-6:.1f} L{hx-62:.1f} {hy+22:.1f}" stroke="#d9dde0" stroke-width="6" stroke-linecap="round"/><path d="M{hx-96:.1f} {hy+16:.1f} q17 30 36 4 Z" fill="#d9dde0" stroke="{INK}" stroke-width="2"/>', text(round(hx-80, 1), round(hy+18, 1), '6', 58, RED)]
    b += [mayor(546, 386, 1.26, -1, None), person(ELBOWS, 482, 392, 1.1, -1, None), banner(672, 86, 112, 150, False), f'<rect x="668" y="60" width="8" height="330" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><circle cx="672" cy="56" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>', cat(74, 386, 1.05, 1)]
    b += [text(116, 384, '0', 30, RED), paws(40, 394)]
    save('4-kettle.svg', 760, 400, b, 'A cellar with a large kettle on the fire. Gavonn lifts a red 6 out of a grey soup with a ladle, and a red 1 swims in it. The mayor and the lady from the Oven look on. At the wall leans a pole with a crossbar and four rings and no cloth. The cat has caught a red O')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{STONE}"/>']
    for n in range(24):
        x, y = 52+n % 6*63, 58+n//6*42; hot = n in (4, 10)
        b.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{SIX[n % 6]}" stroke="{RED if hot else INK}" stroke-width="{4 if hot else 1.6}"/>'+text(x, y+6.5, str(n), 18))
    b.append(text(210, 27, 'a = 1, 4, 9, 16 … ?', 20, BLUE))
    save('play-still.svg', 420, 236, b, 'The numbers from 0 to 23 in rows of six. Each column has one colour. The numbers 4 and 10 have a thick red ring')
