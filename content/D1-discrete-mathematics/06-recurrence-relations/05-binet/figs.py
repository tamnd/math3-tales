"""The pictures of D1 6.5: the number between one and two, the two clerks side by side, and Brennisk who knocks."""
from decimal import Decimal, getcontext

from kit import BLUE, GOLD, INK, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

GREY, SLATE, OIL, HEMP = '#d8d0bd', '#8f9ba6', '#d8b13c', '#b8955a'
GRASS, WALL, EARTH, SKY, DARK, WOODEN = '#b9cc9c', '#efe4cc', '#8a6a4a', '#e6f1f5', '#4f3a27', '#8a5a2b'
getcontext().prec = 30
PHI = (1+Decimal(5).sqrt())/2


def stone(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'


def rabbit(x, y, s=1.0, c='#8a6a4c', look=1):
    """A sitting rabbit; (x, y) is the middle of its base."""
    g = f'<path d="M3 -33 C-2 -54 4 -60 7 -57 C11 -50 10 -40 9 -32 Z M10 -32 C10 -52 17 -58 20 -54 C22 -46 17 -36 15 -30 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="-19" cy="-7" r="6.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-17 0 C-24 -18 -10 -30 2 -25 C10 -18 13 -8 12 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="11" cy="-26" r="10.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="14" cy="-28" r="1.8" fill="{INK}"/><circle cx="21" cy="-25" r="1.8" fill="#d98a8a"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def sitting(kind, x, y, s=1.0):
    """The row clerk (R, broad) or the column clerk (C, tall) from the front, behind a table. (x, y) is the edge of the table."""
    c, w, t = {'R': ('#6b5b4a', 34, -86), 'C': ('#4a6a78', 25, -98)}[kind]
    g = f'<path d="M{-w} 0 L{-w+5} {t+26} Q0 {t+14} {w-5} {t+26} L{w} 0 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M-7 {t+20} L0 {t+34} L7 {t+20} Z" fill="#fff"/>'
    g += f'<circle cx="0" cy="{t}" r="19" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-19 {t+4} C-24 {t-8} -18 {t-14} -15 {t-10} C-14 {t-4} -15 {t} -19 {t+4} Z M19 {t+4} C24 {t-8} 18 {t-14} 15 {t-10} C14 {t-4} 15 {t} 19 {t+4} Z" fill="#8d8a86"/><path d="M-11 {t+9} q5 -5 11 -1 q6 -4 11 1 q-6 5 -11 2 q-5 3 -11 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-20 {t+4} C-24 {t-26} 24 {t-26} 20 {t+4} C14 {t-10} -8 {t-12} -20 {t+4} Z" fill="#8d4a2a"/><circle cx="0" cy="{t-22}" r="10" fill="#8d4a2a"/><path d="M-5 {t+10} q5 4 10 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'}[kind]
    g += f'<circle cx="-7" cy="{t+1}" r="2" fill="{INK}"/><circle cx="7" cy="{t+1}" r="2" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def kneeling(x, y, s=1.0, look=1):
    """The bridge master on her knees, one hand flat on the ground, the other one knocks. (x, y) is the ground under her knees."""
    g = '<path d="M-6 -30 L4 -4 M-6 -30 L-10 -5 H-40" fill="none" stroke="#3b3a36" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-24 -26 C-26 -52 2 -84 22 -84 L36 -70 C26 -50 14 -34 8 -14 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    g += f'<path d="M-18 -44 L12 -30" stroke="{HEMP}" stroke-width="6"/><path d="M-20 -40 L-34 -18" stroke="{WOODEN}" stroke-width="4" stroke-linecap="round"/><rect x="-28" y="-54" width="18" height="9" rx="2" fill="#6b7280" transform="rotate(26 -19 -49)"/><circle cx="14" cy="-24" r="6" fill="{RED}" stroke="{INK}"/>'
    g += f'<path d="M26 -72 L34 -36 L30 -5" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/><path d="M26 -72 L34 -36 L30 -5" fill="none" stroke="{OIL}" stroke-width="10" stroke-linejoin="round"/><circle cx="30" cy="-4" r="5" fill="{SKIN}"/>'
    g += f'<path d="M28 -74 L54 -44 L66 -14" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/><path d="M28 -74 L54 -44 L66 -14" fill="none" stroke="{OIL}" stroke-width="10" stroke-linejoin="round"/><circle cx="67" cy="-9" r="6.5" fill="{SKIN}"/>'
    g += f'<circle cx="42" cy="-90" r="15" fill="{SKIN}"/><path d="M54 -88 l8 6 l-9 2 Z" fill="{SKIN}"/><path d="M28 -92 C24 -78 28 -70 34 -72 L36 -92 Z" fill="#7b4b2a"/><circle cx="48" cy="-89" r="1.8" fill="{INK}"/><path d="M45 -80 q4 2 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    g += f'<path d="M25 -94 C22 -116 54 -122 58 -98 L68 -94 C52 -95 34 -92 18 -84 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def knocks(x, y, s=1.0, up=False):
    """Three little strokes of sound."""
    k = -1 if up else 1
    return ''.join(f'<path d="M{x+a*s:.0f} {y+k*4*s:.0f} l{b*s:.0f} {k*12*s:.0f}" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>' for a, b in ((-14, -6), (0, 0), (14, 6)))


if __name__ == '__main__':
    # ---- 1: between one and two, three times closer
    b = ['<rect width="800" height="430" fill="#fffdf7"/>']
    X0, W = 60, 680
    steps = [(Decimal(1), Decimal('0.1')), (Decimal('1.6'), Decimal('0.01')), (Decimal('1.61'), Decimal('0.001'))]
    for i, (lo, d) in enumerate(steps):
        y = 78+i*136
        at = (PHI-lo)/d
        k = int(at)
        if i < 2:
            a, c = X0+k*W/10, X0+(k+1)*W/10
            b += [f'<path d="M{a:.1f} {y} L{X0} {y+136} H{X0+W} L{c:.1f} {y} Z" fill="{SOFT}" opacity=".55"/>', f'<path d="M{a:.1f} {y} H{c:.1f}" stroke="{GOLD}" stroke-width="13" opacity=".7"/>']
        b += [line(X0, y, X0+W, y, INK, 3)]
        for j in range(11): b += [line(X0+j*W/10, y-(13 if j in (0, 10) else 8), X0+j*W/10, y+(13 if j in (0, 10) else 8), INK, 2.4 if j in (0, 10) else 1.6)]
        assert (lo+k*d)**2 < lo+k*d+1 and (lo+(k+1)*d)**2 > lo+(k+1)*d+1
        for j in (0, k, k+1, 10): b += [text(X0+j*W/10, y-22, str((lo+j*d).normalize()), 21, INK if j in (0, 10) else BLUE)]
        b += [f'<circle cx="{X0+float(at)*W/10:.1f}" cy="{y}" r="7" fill="{RED}" stroke="#fff" stroke-width="1.5"/>']
    b += [text(400, 408, 'r · r = r + 1', 24, RED)]
    save('5-between.svg', 800, 430, b, 'Three number lines, one under the other. The first goes from 1 to 2, the second from 1.6 to 1.7, the third from 1.61 to 1.62. On each of them a red point lies between two marks, in the third between 1.618 and 1.619')

    # ---- 2: the two clerks at one table
    b = [f'<rect width="800" height="470" fill="{WALL}"/><rect y="400" width="800" height="70" fill="#d9b98a"/>', line(0, 400, 800, 400, WOODEN, 2)]
    b += [f'<rect x="30" y="58" width="150" height="66" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="40" y="68" width="130" height="46" fill="#3f4a45"/>', text(105, 101, '1.618', 30, '#fff')]
    b += [f'<circle cx="720" cy="72" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/>', line(720, 72, 710, 54, INK, 4), line(720, 72, 720, 46, INK, 2.6), '<circle cx="720" cy="72" r="3" fill="#3b3a36"/>']
    b += [person(('edmund', dict(coat='#4a5560')), 82, 446, 1.35, 1), person('alice', 660, 446, 1.3, -1), person('oliver', 742, 446, 1.3, -1)]
    b += [sitting('R', 292, 176, 1.12), sitting('C', 492, 176, 1.12)]
    b += [f'<rect x="150" y="176" width="480" height="14" rx="4" fill="{WOODEN}" stroke="{INK}" stroke-width="1.6"/><path d="M168 190 V440 M612 190 V440" stroke="{WOODEN}" stroke-width="11"/>']
    b += [f'<rect x="206" y="180" width="372" height="258" fill="#fff" stroke="{INK}" stroke-width="1.8"/>', line(392, 180, 392, 438, INK, 2.4), line(206, 222, 578, 222, INK, 1.4)]
    b += [f'<circle cx="320" cy="174" r="7" fill="{SKIN}"/><path d="M320 174 l12 -26" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><circle cx="520" cy="174" r="7" fill="{SKIN}"/><path d="M520 174 l12 -26" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>']
    b += [text(299, 210, '1', 24), f'<path d="M466 201 l5 -3 l5 12 l7 -20 h22" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linejoin="round"/>', text(495, 211, '5', 21, RED)]
    p, q = 1, 1
    for i in range(7):
        y = 249+i*29
        b += [text(299, y, p, 25), text(485, y, q, 25, RED)]
        p, q = (p+5*q)//2, (p+q)//2
    assert (p, q) == (47, 21)
    b += [cat(210, 463, .8)]
    save('5-columns.svg', 800, 470, b, 'The row clerk and the column clerk sit side by side behind one table. A long sheet hangs from it with two columns, on the left 1, 3, 4, 7, 11, 18, 29 in black, on the right 1, 1, 2, 3, 5, 8, 13 in red. Edmund stands beside a board with 1.618. Alice and Oliver look on')

    # ---- 3: Brennisk knocks
    G = 230
    b = [f'<rect width="800" height="470" fill="{SKY}"/><rect y="{G}" width="800" height="{470-G}" fill="{EARTH}"/><rect y="{G-6}" width="800" height="14" fill="{GRASS}"/>']
    b += [f'<rect x="690" y="30" width="110" height="{G-30}" fill="{WALL}" stroke="{INK}" stroke-width="2"/><rect x="712" y="{G-134}" width="66" height="134" fill="#5f86a8" stroke="{INK}" stroke-width="2"/><circle cx="724" cy="{G-64}" r="4.5" fill="{GOLD}"/><path d="M640 {G+6} V{G-16} Q665 {G-6} 690 {G-16} V{G+6} Z" fill="{SLATE}" stroke="{INK}" stroke-width="2.2"/>']
    b += [stone(334, G-24, 54, 22, GREY)]
    rooms = [(90, 312, 54, 30), (236, 306, 56, 32), (396, 312, 58, 34), (556, 308, 54, 30), (706, 318, 54, 30), (150, 412, 56, 32), (318, 416, 58, 32), (486, 414, 56, 32), (644, 414, 54, 30)]
    b += [f'<path d="M90 312 L236 306 L396 312 L556 308 L706 318 L644 414 L486 414 L318 416 L150 412 L90 312 M236 306 L318 416 M396 312 L486 414" fill="none" stroke="{DARK}" stroke-width="22" stroke-linejoin="round"/>']
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{DARK}"/>' for x, y, rx, ry in rooms]
    b += [rabbit(80, 332, .72), rabbit(112, 332, .6, '#e6d3b5', -1), rabbit(226, 328, .72, '#b08a62'), rabbit(262, 328, .6, '#e6d3b5', -1), rabbit(388, 336, .8), rabbit(424, 334, .55, '#e6d3b5', -1), rabbit(556, 328, .72, '#b08a62', -1), rabbit(700, 338, .72, '#8a6a4c', -1), rabbit(138, 434, .72, '#b08a62'), rabbit(172, 434, .62, '#b08a62', -1), rabbit(318, 438, .75), rabbit(476, 436, .7, '#e6d3b5'), rabbit(508, 436, .7, '#8a6a4c', -1), rabbit(644, 434, .72, '#b08a62')]
    b += [kneeling(448, G-4, 1.12, 1), knocks(523, G+12, .9), knocks(396, 280, .9, True)]
    b += [person(('edmund', dict(coat='#4a5560')), 268, G-2, 1.18, 1), person('oliver', 180, G-2, 1.1, 1), person('alice', 118, G-2, 1.1, 1), cat(56, G-3, .85)]
    save('5-knock.svg', 800, 470, b, 'The yard cut open. Under the grass are rooms with rabbits everywhere. Brennisk kneels on the grass in yellow oilskins and knocks on the ground with her knuckles. From the room below a rabbit knocks back. Edmund, Oliver, Alice and the cat watch, and a single grey stone lies beside them')

    # ---- the play, before it starts
    b = ['<rect width="420" height="170" fill="#fffdf7"/>', f'<rect x="40" y="28" width="340" height="62" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="48" y="36" width="324" height="46" fill="#3f4a45"/>', text(210, 70, '1.618??????', 32, '#fff')]
    b += [text(120, 136, '32', 34, INK), *[stone(160+i*24, 112, 22, 26, GREY) for i in range(8)], text(368, 134, '. . .', 26)]
    save('play-still.svg', 420, 170, b, 'A board with the number 1.618 and six question marks after it. Below are the number 32 and a row of short grey stones')
