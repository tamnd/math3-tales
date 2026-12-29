"""The pictures of F1 6.7: five poles on the stairs, the halves of the cat, the bar, the divisors of 60."""
from math import asin, cos, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, cat, line, person, save, text

STONE, STONE2, WOOD = '#cfc6b4', '#b9ae98', '#8a5a33'
G = dict(O='#c98f3a', M='#8fa9b8', F='#a5502f', W='#5b7a4a', C='#6b5b8c')
SIGN = dict(
    O='<path d="M0 -3 C-15 -18 -18 7 0 11 C18 7 15 -18 0 -3 M-9 10 L6 -5 M9 10 L-6 -5" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>',
    M='<path d="M-10 13 Q-15 0 -5 -7 L-8 -14 H8 L5 -7 Q15 0 10 13 Z" fill="#fff"/><path d="M-6 -7 H6" stroke="#8fa9b8" stroke-width="2.6"/>',
    F='<path d="M-15 -8 H13 V-3 Q5 -1 4 4 L9 11 H-9 L-4 4 Q-5 -2 -15 -8 Z" fill="#fff"/>',
    W='<circle r="12" fill="none" stroke="#fff" stroke-width="3.6"/><path d="M-12 0 H12 M0 -12 V12 M-8 -8 L8 8 M8 -8 L-8 8" stroke="#fff" stroke-width="2"/>',
    C='<path d="M-13 -2 H13 L9 12 H-9 Z" fill="#fff"/><path d="M-9 -2 Q0 -23 9 -2" fill="none" stroke="#fff" stroke-width="3"/>')


def sign(k, x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><circle r="22" fill="{G[k]}" stroke="{INK}" stroke-width="2"/>{SIGN[k]}</g>'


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




def wreath(x, y, r=17, ribbon=True):
    g = ''.join(f'<path d="M0 0 q5 -9 13 -7 M0 0 q9 -2 12 4" transform="translate({r*cos(a):.1f} {r*sin(a):.1f}) rotate({a*180/pi+60:.0f}) scale({r/20:.2f})" fill="none" stroke="#2f6b3e" stroke-width="4" stroke-linecap="round"/>' for a in [j*pi/7 for j in range(14)])
    g += f'<circle r="{r}" fill="none" stroke="#3f7d4c" stroke-width="{r*.36:.1f}"/>'+''.join(f'<ellipse cx="{r*cos(a):.1f}" cy="{r*sin(a):.1f}" rx="{r*.26:.1f}" ry="{r*.2:.1f}" fill="#d9a24a" stroke="{INK}" stroke-width="1"/>' for a in [j*pi/3+.5 for j in range(6)])
    tail = f'<path d="M-3 {r} q-10 {r*.6:.0f} -4 {r*1.3:.0f} M3 {r} q10 {r*.5:.0f} 5 {r*1.4:.0f}" fill="none" stroke="{RED}" stroke-width="{r*.17:.1f}" stroke-linecap="round"/>' if ribbon else ''
    return f'<g transform="translate({x} {y})">{tail}{g}</g>'


def lamp(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-3 0 H3 M0 0 V-3" stroke="{INK}" stroke-width="1.6"/><rect x="-3" y="-10" width="6" height="7" rx="1.6" fill="#8f98a0" stroke="{INK}" stroke-width="1"/></g>'


if __name__ == '__main__':
    # ---- 1: the poles, seen from the square
    b = ['<rect width="760" height="450" fill="#b7c4cf"/><path d="M0 0 H128 L96 450 H0 Z M760 0 H632 L664 450 H760 Z" fill="#9a917f"/>', f'<rect x="110" y="0" width="540" height="450" fill="{STONE}"/>']
    Y = lambda h: round(424-h*7.6, 1)
    b += [f'<rect x="110" y="{Y(n)}" width="540" height="2.6" fill="#ece4d2"/>'+line(110, Y(n), 650, Y(n), '#a89d86', 1.1) for n in range(56)]
    b += [f'<rect x="96" y="0" width="16" height="450" fill="#e4dcc8" stroke="{INK}" stroke-width="1.4"/><rect x="648" y="0" width="16" height="450" fill="#e4dcc8" stroke="{INK}" stroke-width="1.4"/>']
    b += [lamp(634, Y(n), .6) for n in range(0, 56)]+[text(82, Y(n)+7, str(n), 20, PAPER, 'end') for n in range(0, 51, 10)]
    b += [line(112, Y(41), 648, Y(41), RED, 2.6, 'stroke-dasharray="8 6"'), text(676, Y(41)+9, '41', 28, PAPER, 'start')]
    for k, x, h in (('M', 176, 23.4), ('F', 278, 31.5), ('O', 380, 28.3), ('W', 482, 40.6), ('C', 584, 37.2)):
        y = Y(h); b.append(f'<rect x="{x-3}" y="{y+5}" width="6" height="{446-y:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>')
        b += [banner(x, round(y+22, 1), 74, 88, k != 'O'), f'<circle cx="{x}" cy="{y+5}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>']
        if k != 'O': b.append(sign(k, x, round(y+62, 1), 1.05))
    b += [wreath(380, Y(41)-14, 19), f'<path d="M340 {Y(41)+3} l5 3 M349 {Y(41)+3} l2 3 M356 {Y(41)+4} h5 M401 {Y(41)+3} l4 3 M410 {Y(41)+4} h5 M419 {Y(41)+3} l-2 3" stroke="#fff" stroke-width="1.3"/>', cat(28, 444, .9, 1)]
    save('1-stairs.svg', 760, 450, b, 'Stairs seen from the front, with the numbers 0 to 50 at the side. Five poles stand on them, and four have a cloth with the sign of a guild. The one in the middle has only a crossbar. A dashed red line marks step 41, just above the highest pole, and there hangs a wreath. The cat sits at the foot')

    # ---- 2: half of the rest
    b = [f'<rect width="760" height="450" fill="{PAPER}"/>']
    Y = lambda h: 420-h*8.6
    b.append('<path d="M60 420 '+' '.join(f'V{Y(n+1):.1f} H{60+(n+1)*6.4:.1f}' for n in range(41))+f' V420 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(wreath(338, 50, 16))
    s = lambda n: 41-41/2**n
    for n in range(1, 5):
        h = s(n); x = 60+h*6.4; b += [cat(round(x-5, 1), round(Y(h)+1, 1), .5, 1, ), text(round(x-26, 1), round(Y(h)-2, 1), ('20½', '30¾', '35⅞', '38⁷⁄₁₆')[n-1] if n < 4 else '', 21, BLUE, 'end')]
    Z = lambda h: 410-(h-39)*175
    b += [f'<rect x="{x}" y="{Z(n):.1f}" width="{740-x}" height="{420-Z(n):.1f}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>' for n, x in ((39, 440), (40, 500), (41, 690))]
    b += [text(424, round(Z(n)+8, 1), str(n), 25, INK, 'end') for n in (39, 40, 41)]+[line(432, round(Z(41), 1), 690, round(Z(41), 1), RED, 2.6, 'stroke-dasharray="8 6"'), wreath(716, round(Z(41)-24, 1), 20)]
    b += [f'<path d="M{310} 34 Q372 14 432 40" fill="none" stroke="{STONE2}" stroke-width="2.4" stroke-dasharray="4 6"/>', f'<path d="M{308} {Y(38.2):.1f} Q372 260 432 412" fill="none" stroke="{STONE2}" stroke-width="2.4" stroke-dasharray="4 6"/>']
    b += [f'<path d="M548 420 V{Z(40.6)+6:.1f}" stroke="{WOOD}" stroke-width="9"/><circle cx="548" cy="{Z(40.6)+7:.1f}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>']
    for n, x in ((5, 470), (6, 524), (7, 580), (8, 616), (9, 648)):
        y = Z(s(n)); b += [line(x-15, round(y, 1), x+15, round(y, 1), BLUE, 3.4), cat(x, round(y, 1), .58 if n < 7 else .5, 1), text(x, round(y+22, 1), str(n), 20, BLUE)]
    save('2-halves.svg', 760, 450, b, 'On the left stairs with 41 steps, a wreath on top, and the cat at 20 and a half, 30 and three quarters, 35 and seven eighths, and once more a little higher. On the right the last two steps, enlarged. The cat sits at places 5 to 9, each time half as far below the dashed line at 41. From place 7 on he is above the ball on the top of a pole')

    # ---- 3: the bar goes up
    BAR = 328
    b = ['<rect width="760" height="430" fill="#3d4456"/><rect x="60" y="0" width="640" height="330" fill="#4c5160"/>']+[line(60, y, 700, y, '#626878', 2) for y in range(20, 330, 15)]
    b += [f'<circle cx="380" cy="86" r="{r}" fill="#ffd76a" fill-opacity=".13"/>' for r in (120, 84, 52)]+[wreath(380, 86, 27)]
    for k, x in (('F', 90), ('M', 212), ('O', 380), ('C', 548), ('W', 670)):
        b.append(f'<rect x="{x-4 if k != "O" else x+66}" y="{24 if k != "O" else 18}" width="7" height="400" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' if k != 'O' else '')
        b.append(banner(x, 38, 108 if k != 'O' else 126, 158, k != 'O'))
        if k != 'O': b.append(sign(k, x, 112, 1.7))
    b.append(f'<rect x="377" y="30" width="6" height="26" fill="{WOOD}"/>')
    b += [line(x, 0, x, 330, '#20232c', 5) for x in range(24, 760, 44) if not 300 < x < 460]
    b.append('<rect y="330" width="760" height="100" fill="#7d786f"/>')
    row = [('bernard', dict(h=126, coat='#a5502f', hair='#3a3530')), ('clara', dict(h=112, coat='#8fa9b8', hair='#c98f3a')), 'oliver', 'alice', ('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), None, ('clara', dict(h=120, coat='#c9a57a', hair='#8a8378')), 'M', ('oliver', dict(h=92, coat='#efe6cf', hair='#b9834a')), ('bernard', dict(h=140, coat='#f1efe8', hair='#8a5a2b')), 'W']
    high = dict(oliver=100, alice=92)  # as in kit.py
    hands = []
    for j, w in enumerate(row):
        x, look = 52+j*66, 1 if j < 6 else -1
        h, s, a = (126, 1.2, 42) if w is None else (112, 1.14*1.14, 42) if w == 'M' else (150, 1.1, 42) if w == 'W' else (high[w], 1.24, 34) if isinstance(w, str) else (w[1]['h'], 1.24, 42)
        up = asin((418+s*(42-h)-BAR)/(s*a)); deg = up*180/pi
        b.append(gavonn(x, 418, 1.2, look, deg) if w is None else master('oven', x, 418, 1.14, look, deg) if w == 'M' else master('wheel', x, 418, s, look, deg) if w == 'W' else person(w, x, 418, s, look, deg))
        hands.append(x+look*s*(7+a*cos(up)))
    b.append(f'<rect x="22" y="{BAR-9}" width="716" height="18" rx="5" fill="#8a8784" stroke="{INK}" stroke-width="2.4"/>'+''.join(f'<path d="M{x} {BAR+y} l{d} 9" stroke="#d9864f" stroke-width="2.6" stroke-linecap="round"/>' for x, y, d in ((78, 16, 2), (148, 26, -2), (212, 18, 1), (276, 26, 2), (344, 17, -2), (408, 24, 1), (478, 17, 2), (540, 26, -1), (610, 18, 1), (676, 25, 1))))
    b += [f'<ellipse cx="{x:.1f}" cy="{BAR}" rx="8" ry="11" fill="#fbe0c4" stroke="{INK}" stroke-width="1.6"/>' for x in hands]
    b += [f'<path d="M{x} {BAR-70} V{BAR+16} h{d} v-14" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>' for x, d in ((12, 22), (748, -22))]
    save('3-bar.svg', 760, 430, b, 'At night, a row of people from the town lifts a long iron bar, and it falls into two hooks. Rust drops from it. Behind the bars of the grille hang four banners. Where the fifth one should be there is only a crossbar with four rings, and under it one sees a wreath in the light of a lantern')

    # ---- 4: the divisors of 60
    b = [f'<rect width="760" height="420" fill="{PAPER}"/>']
    D = [d for d in range(1, 61) if 60 % d == 0]
    def spot(d):
        e = (2 if d % 4 == 0 else d % 2 == 0, d % 3 == 0, d % 5 == 0); return 430-e[0]*118+e[1]*14+e[2]*150, 380-sum(e)*84
    P = {d: spot(d) for d in D}
    b += [line(*P[a], *P[c], INK, 2.6) for a in D for c in D if c % a == 0 and c//a in (2, 3, 5)]
    for d, (x, y) in P.items():
        r4, r6 = d % 4 == 0, d % 6 == 0
        b.append(f'<circle cx="{x}" cy="{y}" r="25" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>')
        if r4: b.append(f'<path d="M{x} {y-25} A25 25 0 0 0 {x} {y+25} Z" fill="#e9b3a4"/>')
        if r6: b.append(f'<path d="M{x} {y-25} A25 25 0 0 1 {x} {y+25} Z" fill="#a9c6e6"/>')
        b += [f'<circle cx="{x}" cy="{y}" r="25" fill="none" stroke="{INK}" stroke-width="2"/>', text(x, y+8, str(d), 24)]
    b += [f'<path d="M{P[d][0]+s*25} {P[d][1]-8} l{s*16} -34" stroke="{WOOD}" stroke-width="4"/><path d="M{P[d][0]+s*41} {P[d][1]-42} h{s*36} l{-s*9} 11 l{s*9} 11 h{-s*40} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for d, s, c in ((4, -1, '#c8523a'), (6, 1, '#3f74b5'))]
    b.append(wreath(P[12][0], P[12][1], 32, False)+f'<circle cx="{P[12][0]}" cy="{P[12][1]}" r="24" fill="#fffdf4"/><path d="M{P[12][0]} {P[12][1]-24} A24 24 0 0 0 {P[12][0]} {P[12][1]+24} Z" fill="#e9b3a4"/><path d="M{P[12][0]} {P[12][1]-24} A24 24 0 0 1 {P[12][0]} {P[12][1]+24} Z" fill="#a9c6e6"/>'+text(P[12][0], P[12][1]+8, '12', 24))
    save('4-sixty.svg', 760, 420, b, 'The net of the twelve numbers that divide 60, with 1 below and 60 on top. A red banner stands at 4 and a blue one at 6. The numbers above 4 are red on the left half: 4, 12, 20 and 60. The numbers above 6 are blue on the right half: 6, 12, 30 and 60. A wreath hangs around 12')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{STONE}"/>']
    P = {d: (228+(x-430)*.62, 212-(380-y)*.545) for d, (x, y) in P.items()}
    b += [line(*(round(v, 1) for v in P[a]+P[c]), INK, 2.2) for a in D for c in D if c % a == 0 and c//a in (2, 3, 5)]
    for d, (x, y) in P.items(): b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="{"#e9b3a4" if d == 4 else "#a9c6e6" if d == 6 else "#fffdf4"}" stroke="{INK}" stroke-width="1.8"/>'+text(round(x, 1), round(y+6, 1), str(d), 17))
    b.append(text(376, 42, '?', 40, RED)+wreath(340, 30, 15))
    save('play-still.svg', 420, 236, b, 'The net of the numbers that divide 60. The 4 is red and the 6 is blue. Beside it a wreath and a question mark')
