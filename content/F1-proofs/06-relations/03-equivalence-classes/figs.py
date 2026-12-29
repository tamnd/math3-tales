"""The pictures of F1 6.3: the town at two in the morning, the two ropes, the four classes of the numbers 1 to 12."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, cat, person, save, text

STONE, STONE2, WOOD, WALL, LIT, DARK = '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8', '#ffd45c', '#27344a'


def scribe(x, y, s=1.0, look=1, arm=None, long=True):
    """One of the two scribes: a grey gown, a quill behind the ear, long or short sleeves."""
    g = person(('bernard', dict(h=126, coat='#5c6a78' if long else '#8a7a55', hair='#cfcabd' if long else '#b9834a')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-6 -112 Q-22 -128 -30 -146 Q-16 -138 -4 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.1"/></g>'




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


def bell(x, y, s=1.0, c=GOLD): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-11 8 Q-7 4 -7 -4 Q-7 -13 0 -13 Q7 -13 7 -4 Q7 4 11 8 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="0" cy="11" r="3" fill="{INK}"/></g>'


def rope(d, w=7): return f'<path d="{d}" fill="none" stroke="#7a5a30" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#d9b36c" stroke-width="{w-3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#a07a3f" stroke-width="{w-3}" stroke-dasharray="2 6"/>'


if __name__ == '__main__':
    # ---- 1: ten past two. Exactly 36 windows are lit, one of them in a cellar
    b = ['<rect width="760" height="470" fill="#1b2740"/><circle cx="672" cy="58" r="24" fill="#f3ecd0"/><circle cx="662" cy="51" r="21" fill="#1b2740"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="1.5" fill="#fff"/>' for x, y in ((40, 40), (96, 90), (150, 30), (230, 66), (300, 24), (470, 40), (560, 84), (610, 26), (730, 110), (520, 20))]
    n, W = 0, ['#3b4a66', '#46546c', '#40506a', '#364560']
    houses = [(8, 210, 100, 3, '100101010101'), (112, 176, 92, 3, '110010101101'), (208, 222, 88, 3, '101011010'), (402, 190, 96, 3, '011010100101'), (502, 226, 104, 3, '101001010'), (610, 184, 142, 4, '1010010100100101')]
    for i, (x, y, w, m, lit) in enumerate(houses):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{372-y}" fill="{W[i%4]}" stroke="#0e1626" stroke-width="2"/><path d="M{x-7} {y} L{x+w/2} {y-44} L{x+w+7} {y} Z" fill="#54323a" stroke="#0e1626" stroke-width="2" stroke-linejoin="round"/>')
        g = (w-m*17)/(m+1)
        for j, on in enumerate(lit):
            on = on == '1'; n += on
            b.append(f'<rect x="{x+g+(j%m)*(17+g):.1f}" y="{y+14+(j//m)*36}" width="17" height="22" fill="{LIT if on else DARK}" stroke="#0e1626" stroke-width="1.5"/>')
    b += ['<rect x="312" y="92" width="76" height="280" fill="#4a5872" stroke="#0e1626" stroke-width="2"/><path d="M302 94 L350 34 L398 94 Z" fill="#54323a" stroke="#0e1626" stroke-width="2"/><rect x="320" y="104" width="60" height="70" fill="#141d30" stroke="#0e1626"/>']
    b += [bell(336, 124, .8), *(bell(x, y, .66, '#7a7f8c') for x, y in ((364, 122), (332, 154), (350, 154), (369, 154))), '<path d="M318 112 q-9 10 0 22 M311 106 q-15 17 0 34" fill="none" stroke="#ffd45c" stroke-width="2.4" stroke-linecap="round"/>']
    b += ['<path d="M0 372 H760 V470 H0 Z" fill="#59616b"/>', '<path d="M414 372 h72 v26 h-72 Z" fill="#141d30" stroke="#0e1626" stroke-width="2"/><rect x="432" y="376" width="36" height="17" fill="#ffd45c" stroke="#0e1626" stroke-width="1.6"/><path d="M450 376 v17" stroke="#0e1626" stroke-width="1.6"/>']; n += 1
    b += [f'<ellipse cx="190" cy="452" rx="150" ry="14" fill="#4b525c"/><path d="M96 402 V446 Q190 470 284 446 V402 Z" fill="#8b8f96" stroke="{INK}" stroke-width="2"/><ellipse cx="190" cy="402" rx="94" ry="13" fill="#a4a8ae" stroke="{INK}" stroke-width="2"/><ellipse cx="190" cy="401" rx="70" ry="7" fill="#1b2740"/>']
    b += [person('alice', 80, 458, 1.0, 1, 96), scribe(320, 458, 1.0, -1, 30, long=False), person('oliver', 372, 462, 1.0, -1, 8), cat(560, 452, .8, look=-1), f'<path d="M184 392 q8 -15 16 0" fill="none" stroke="{INK}" stroke-width="2.4"/><rect x="182" y="378" width="20" height="24" rx="3" fill="#ffd76a" stroke="{INK}" stroke-width="2"/><circle cx="192" cy="390" r="34" fill="#ffd76a" fill-opacity=".2"/>']
    assert n == 36, n
    save('1-night.svg', 760, 470, b, 'A town at night. In a tower hang five bells, and the smallest one is ringing. Thirty-six windows are yellow, one of them in a cellar. Alice, Oliver and a scribe stand at a well with a lantern and count')

    # ---- 2: the two ropes and the knot
    b = [f'<rect width="760" height="420" fill="{WALL}"/><path d="M0 330 H760 V420 H0 Z" fill="{STONE}"/>']
    heads = lambda xs, y, cs: [f'<g transform="translate({x} {y})"><path d="M-15 34 Q-15 10 0 10 Q15 10 15 34 Z" fill="{cs[i%len(cs)]}" stroke="{INK}" stroke-width="1.6"/><circle cx="0" cy="0" r="11" fill="#f2d3b3" stroke="{INK}" stroke-width="1.6"/><path d="M-11 -2 Q-10 -13 0 -13 Q10 -13 11 -2 Q4 -7 -11 -2 Z" fill="{("#6b4a2e", "#cfcabd", "#3a3530", "#b9834a")[(i*3+y)%4]}" stroke="{INK}"/></g>' for i, x in enumerate(xs)]
    b += heads((36, 76, 116, 156, 196), 226, ('#d8a65a', '#c98f3a', '#b87f33'))+[f'<rect x="10" y="256" width="214" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M28 272 V346 M206 272 V346" stroke="{WOOD}" stroke-width="9"/>', bell(40, 40, 1.5), *(text(74+k, 52, s, 30) for k, s in ((0, '2'),))]
    b += heads((562, 602, 642, 682, 722), 226, ('#7c9b69', '#5b7a4a', '#4d6a3e'))+[f'<rect x="536" y="256" width="214" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M554 272 V346 M732 272 V346" stroke="{WOOD}" stroke-width="9"/>', bell(690, 40, 1.5), text(724, 52, '6', 30)]
    b += [gavonn(430, 340, 1.05, -1, 24), master('oven', 236, 392, 1.06, 1, 6), master('wheel', 532, 392, 1.06, -1, 0), person('oliver', 352, 408, 1.06, 1, 12)]
    b += [rope('M298 302 Q340 330 384 334'), rope('M396 334 Q440 334 480 279'), '<path d="M378 328 q12 -12 22 2 q8 12 -8 14 q-18 0 -14 -16 Z M374 340 l-10 14 M408 340 l12 12" fill="#d9b36c" stroke="#7a5a30" stroke-width="2.4"/>']
    b += [f'<path d="M108 178 Q108 70 372 88" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/><path d="M642 178 Q642 70 388 88" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="8 6"/>', f'<circle cx="380" cy="88" r="20" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(380, 98, '?', 28, RED)]
    save('2-ropes.svg', 760, 420, b, 'Two tables full of people, one with the bell of two o\'clock, one with the bell of six o\'clock. Between them stand the two masters, each with a rope, and Oliver has tied both ropes together. Behind the knot stands Gavonn in his nightshirt')

    # ---- 3: the numbers 1 to 12, difference a multiple of 4
    b = [f'<rect width="760" height="360" fill="{PAPER}"/>']
    C, X = ('#f0cf8a', '#bcd3dd', '#e2b19f', '#c0d4b0'), [104, 288, 472, 656]
    for i, (x, c) in enumerate(zip(X, C, strict=True)):
        b += [f'<rect x="{x-76}" y="18" width="152" height="262" rx="26" fill="{c}" fill-opacity=".55" stroke="{INK}" stroke-width="2"/>', rope(f'M{x} 62 V236', 8)]
        b += [f'<circle cx="{x}" cy="{62+j*87}" r="29" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'+text(x, 73+j*87, str(i+1+4*j), 31) for j in range(3)]
        b.append(text(x, 324, f'[{i+1}] = [{i+5}] = [{i+9}]', 22))
    b += [text((X[0]+X[1])/2, 24+13, '', 10)]
    save('3-classes.svg', 760, 360, b[:-1], 'Four groups, each with three numbers on a rope: 1, 5, 9; then 2, 6, 10; then 3, 7, 11; then 4, 8, 12. Below each group stand its three names in brackets')

    # ---- the play, standing still: eight people in a ring, some of them already coloured
    P = [(210, 38), (296, 60), (338, 118), (296, 176), (210, 198), (124, 176), (82, 118), (124, 60)]
    b = [f'<rect width="420" height="236" fill="{STONE}"/>', rope('M210 38 L338 118 L210 198'), rope('M296 60 L82 118'), f'<path d="M210 38 L124 60" stroke="{RED}" stroke-width="3" stroke-dasharray="6 6"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" stroke="{INK}" stroke-width="2"/>'+text(x, y+8, k, 23) for (x, y), k, c in zip(P, 'ABCDEFGH', ('#f0cf8a', '#bcd3dd', '#f0cf8a', PAPER, '#f0cf8a', PAPER, '#bcd3dd', PAPER), strict=True)]
    save('play-still.svg', 420, 236, b, 'Eight people A to H in a ring. A, C and E are on one rope, B and G on another')
