"""The pictures of F1 5.6: hooks in the whole street, the plates as a function, seven or eight posters, and the builder on the bridge."""
from kit import GOLD, INK, PAPER, RED, arrow, line, person, save, text

RAIL, WALL, FLOOR = '#8a5a33', '#e9dcc3', '#b08a5b'
COLS = ['#7a4a3a', '#5b6b4a', '#8a8d92', '#3f5f8f', '#a5562f', '#6b5b8c', '#4a4a55', '#b9975b', '#2f6b5e', '#9b2f3f']


def hook(x, y, c=INK, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 v7 q0 7 6 7 q6 0 5 -6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle r="2.6" fill="{c}"/></g>'


def coat(x, y, s=1.0, c='#7a4a3a', turn=0, pin=False, ink=False, fur=False):
    """A coat; (x, y) is the loop at its collar, from which it hangs. It is about 60 wide and 100 high."""
    g = f'<path d="M-9 4 L-24 12 L-31 58 L-20 61 L-15 34 L-19 100 H19 L15 34 L20 61 L31 58 L24 12 L9 4 Q0 12 -9 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 10 V100 M-15 34 L-14 26 M15 34 L14 26" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    g += ''.join(f'<circle cx="5" cy="{v}" r="2.3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>' for v in (30, 46, 62, 78))
    if fur: g += f'<path d="M-13 6 Q-18 16 -9 20 Q-3 24 0 16 Q3 24 9 20 Q18 16 13 6 Q0 18 -13 6 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.4"/>'
    if pin: g += f'<path d="M-9 13 l2 5 l5 .4 l-4 3.4 l1.4 5 l-4.4 -2.8 l-4.4 2.8 l1.4 -5 l-4 -3.4 l5 -.4 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1"/>'
    if ink: g += '<path d="M22 49 q5 -4 7 1 q3 3 -1 5 q-4 4 -6 0 q-4 -3 0 -6 Z" fill="#14161c"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def director(x, y, s=1.0, look=1, arm=None):
    """The director of the opera: large, in black, with a red scarf."""
    g = person(('bernard', dict(h=140, coat='#33343c', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -108 Q0 -98 13 -107 L14 -99 Q0 -90 -13 -100 Z M-10 -101 L-17 -62 L-8 -61 L-3 -98 Z" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def rail(x, y, w, n, letter=None):
    g = f'<rect x="{x}" y="{y-7}" width="{w}" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>'
    if letter: g += f'<circle cx="{x-15}" cy="{y}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x-15, y+6, letter, 17)
    return g+''.join(hook(x+w*(i+.5)/n, y+3) for i in range(n))


def hat(x, y, s=1.0, c='#8a8d92', feather=False, turn=0):
    """A soft hat with a brim; (x, y) is the middle of the brim. It is about 60 wide and 32 high."""
    g = f'<path d="M-17 0 L-15 -22 Q-10 -31 0 -26 Q10 -31 15 -22 L17 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-16.6 -4 L-16 -11 H16 L16.6 -4 Z" fill="#3b3a36"/><path d="M-30 0 Q0 9 30 0 Q24 -6 17 -3 Q0 3 -17 -3 Q-24 -6 -30 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    if feather: g += f'<path d="M12 -7 Q12 -30 26 -40 Q30 -22 17 -6 Z" fill="#4f8fd0" stroke="{INK}" stroke-width="1.4"/><path d="M14 -7 L25 -36" stroke="{INK}" stroke-width="1"/><path d="M17 -18 l8 -3 M18 -24 l8 -4 M16 -13 l7 -2" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


SHAPE = {'red': RED, 'white': '#fffdf7', 'green': '#4d8a5e'}


def kind(n): return ('red', 'white', 'green')[(n-1) % 3]


def plate(x, y, n, s=1.0, k=None):
    """A number plate: red and round, white and square, green with three corners; (x, y) is its middle. n None gives an empty plate."""
    k = k or kind(n); c = SHAPE[k]
    g = {'red': f'<circle r="19" fill="{c}" stroke="{INK}" stroke-width="2"/>', 'white': f'<rect x="-18" y="-16" width="36" height="32" fill="{c}" stroke="{INK}" stroke-width="2"/>',
         'green': f'<path d="M0 -26 L29 17 H-29 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'}[k]
    if n is not None: g += text(0, 12 if k == 'green' else 6, n, 17, INK if k == 'white' else '#ffffff')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def spot(x, y, n, s=1.0): return plate(x, y, n, s)+hook(x-3*s, y+22*s, INK, 1.9*s)


def builder(x, y, s=1.0, look=1, arm=None, feather=True, hammer=True):
    """The builder: broad, in brown, with a grey hat and a hammer in the front hand."""
    from math import cos, radians, sin
    a = radians(arm if arm is not None else -62); hx, hy = 7+42*cos(a), -128+42-42*sin(a)
    g = person(('dealer', dict(h=128, coat='#8a6a3f', hair='#8a8d92')), 0, 0, 1, 1, arm)
    if hammer: g += f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({90-(arm if arm is not None else -62)-20})"><path d="M0 8 V-34" stroke="{RAIL}" stroke-width="5" stroke-linecap="round"/><rect x="-14" y="-42" width="28" height="12" rx="2" fill="#6b7280" stroke="{INK}" stroke-width="1.6"/></g>'
    if feather: g += f'<path d="M9 -120 Q6 -140 17 -150 Q24 -136 14 -119 Z" fill="#4f8fd0" stroke="{INK}" stroke-width="1.4"/><path d="M11 -120 L17 -146" stroke="{INK}" stroke-width="1"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def post(x, y, h, s=1.0): return f'<path d="M{x} {y} V{y-h}" stroke="#2f3440" stroke-width="{7*s}"/><path d="M{x-14*s} {y-h} L{x-9*s} {y-h-24*s} H{x+9*s} L{x+14*s} {y-h} Z" fill="#ffe9a8" stroke="{INK}" stroke-width="2"/><path d="M{x-14*s} {y-h-24*s} H{x+14*s} L{x} {y-h-37*s} Z" fill="#2f3440"/>'


if __name__ == '__main__':
    # ---- 1: the street
    b = ['<rect width="760" height="430" fill="#dfe6e4"/><rect y="352" width="760" height="78" fill="#b9b3a6"/>', f'<path d="M0 352 H760" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="150" y="40" width="260" height="312" fill="#efdcb4" stroke="{INK}" stroke-width="2"/><path d="M138 40 H422 L400 6 H160 Z" fill="#b8651e" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="186" y="96" width="94" height="170" fill="#7fa0a8" stroke="{INK}" stroke-width="2"/><rect x="280" y="96" width="94" height="170" fill="#7fa0a8" stroke="{INK}" stroke-width="2"/>']
    b += [line(196, 96+i*17, 270, 96+i*17, '#5d7d86', 2)+line(290, 96+i*17, 364, 96+i*17, '#5d7d86', 2) for i in range(1, 10)]
    b += [f'<g transform="translate(280 74)"><path d="M-26 0 q0 -14 12 -14 h28 q12 0 12 14 q0 8 -10 8 h-32 q-10 0 -10 -8 Z" fill="#c98b45" stroke="{INK}" stroke-width="2"/><path d="M-12 -10 l6 9 M0 -12 l6 10" stroke="{INK}" stroke-width="1.6"/></g>']
    b += [spot(280, 160, 500, 1.35), post(76, 366, 300), spot(76, 168, 499, 1.25)]
    b += [f'<rect x="446" y="292" width="172" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="2"/><rect x="446" y="252" width="172" height="26" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="2"/><path d="M462 304 V360 M602 304 V360" stroke="{INK}" stroke-width="6"/>']
    b += [person(('clara', dict(coat='#4a4a55', hair='#dcdcdc', h=112)), 532, 366, 1.22, -1), spot(470, 238, 501, 1.1), spot(594, 238, 502, 1.1)]
    b += [f'<rect x="660" y="120" width="100" height="232" fill="#c08a72" stroke="{INK}" stroke-width="2"/><path d="M682 352 V210 Q712 180 742 210 V352" fill="#6b5338" stroke="{INK}" stroke-width="2"/>', spot(712, 246, 503, 1.25)]
    b += [person(('bernard', dict(h=130, coat='#f3ecd9', hair='#c08a55')), 142, 414, 1.45, 1, 55), person('oliver', 398, 416, 1.4, -1, 80)]
    save('1-street.svg', 760, 430, b, 'A street in front of a bakery. Hooks with number plates are everywhere: 499 on the lamp post, 500 in the shutters, 501 and 502 on the bench and 503 in the gate. Green plates have three corners, white ones are square and red ones are round')

    # ---- 2: the plates as a function
    b = ['<rect width="760" height="330" fill="#f4efe2"/>']
    X = [54+i*72 for i in range(9)]; T = {'red': 160, 'white': 340, 'green': 520}
    for i, x in enumerate(X):
        k = kind(i+1)
        b.append(arrow(x, 74, T[k]+(x-T[k])*.13, 224, {'red': RED, 'white': '#8a8d92', 'green': '#4d8a5e'}[k], 3, 12))
    b += [f'<circle cx="{x}" cy="50" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, 57, i+1, 21) for i, x in enumerate(X)]
    b += [f'<circle cx="{684+i*24}" cy="50" r="4.5" fill="{INK}"/>' for i in range(3)]
    b += [plate(x, 268, None, 1.6, k) for k, x in T.items()]
    save('2-plates.svg', 760, 330, b, 'The numbers 1 to 9 and then dots. From 1, 4 and 7 arrows go to the red round plate, from 2, 5 and 8 to the white square one, and from 3, 6 and 9 to the green one with three corners')

    # ---- 3: seven or eight posters
    b = ['<rect width="760" height="430" fill="#e4e0ea"/>', f'<path d="M0 214 H760 M0 424 H760" stroke="{INK}" stroke-width="2"/>']
    for y0, ns in ((210, (1, 2, 4, 7)), (420, (1, 2, 4, 8))):
        for i, n in enumerate(ns):
            x = 200+i*158
            b.append(post(x, y0, 156, .8))
            for j in range(n):
                px, py = x+(-31 if j % 2 == 0 else 3), y0-138+(j//2)*33
                b.append(f'<rect x="{px}" y="{py}" width="28" height="29" fill="{PAPER if i < 3 else "#f3d9a0"}" stroke="{INK}" stroke-width="1.6"/>'+line(px+6, py+8, px+22, py+8, RED, 3)+line(px+6, py+15, px+22, py+15, INK, 1.4)+line(px+6, py+21, px+18, py+21, INK, 1.4))
            b.append(f'<circle cx="{x+58}" cy="{y0-28}" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x+58, y0-21, n, 21, RED if i == 3 else INK))
    b += [person(('edmund', dict(coat='#33343c', hair='#a8492e')), 72, 210, 1.2, 1, 40), director(72, 420, 1.12, 1, 50)]
    save('3-posters.svg', 760, 430, b, 'Two rows of four lamps. The second violin has 1, 2, 4 and 7 posters on them, the director wants 1, 2, 4 and 8')

    # ---- 4: the bridge
    b = ['<rect width="760" height="430" fill="#cfdde4"/><rect y="352" width="760" height="78" fill="#7fa9bb"/>']
    b += [f'<path d="M{x} 392 q12 -7 24 0 t24 0" fill="none" stroke="#e8f2f5" stroke-width="2.4"/>' for x in (40, 210, 330, 520, 660)]
    b += [f'<path d="M0 352 V322 H760 V352 Q640 352 600 420 H560 Q520 352 380 352 Q240 352 200 420 H160 Q120 352 0 352 Z" fill="#a39a8c" stroke="{INK}" stroke-width="2"/>']
    b += [line(0, 270, 760, 270, '#5a5f6b', 6)]+[line(x, 270, x, 322, '#5a5f6b', 4) for x in range(20, 760, 46)]
    b += [f'<rect x="10" y="128" width="244" height="176" rx="12" fill="#b8501e" stroke="{INK}" stroke-width="3"/><rect x="28" y="150" width="208" height="68" fill="#e9f1ee" stroke="{INK}" stroke-width="2"/><circle cx="66" cy="308" r="15" fill="{INK}"/><circle cx="200" cy="308" r="15" fill="{INK}"/><path d="M132 128 V92 M112 92 H152" stroke="{INK}" stroke-width="4"/>']
    for i, h in enumerate(('#7a4a3a', '#dcdcdc', '#2f2320', '#a8492e')):
        x = 56+i*51
        b.append(f'<circle cx="{x}" cy="190" r="17" fill="#f0cba8" stroke="{INK}" stroke-width="1.4"/><path d="M{x-17} 186 Q{x-14} 168 {x} 170 Q{x+16} 169 {x+17} 186 Q{x} 176 {x-17} 186 Z" fill="{h}"/><circle cx="{x+3}" cy="190" r="2" fill="{INK}"/><circle cx="{x+11}" cy="190" r="2" fill="{INK}"/><circle cx="{x+8}" cy="199" r="3" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    b += [post(452, 322, 236, 1.1), spot(452, 150, 700, 1.3)]
    b += [line(340, 322, 372, 140, RAIL, 6)+line(396, 322, 388, 140, RAIL, 6)]+[line(342+i*5.5, 304-i*32, 394-i*1.6, 304-i*32, RAIL, 5) for i in range(5)]
    b += [builder(352, 268, 1.35, 1, 68), person('oliver', 580, 338, 1.4, -1, 45), person('alice', 660, 338, 1.35, -1, 60)]
    b += [f'<g transform="translate(536 246) rotate(-8)"><rect width="34" height="24" x="-14" y="-10" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>{line(-9, -3, 14, -3, INK, 1.6)}{line(-9, 4, 14, 4, RED, 2.4)}</g>']
    save('4-bridge.svg', 760, 430, b, 'On the harbour bridge the builder stands on a ladder in front of the lamp with the red plate 700, with the hammer in the air and a blue feather on his hat. Behind him a tram waits. Oliver holds out the slip, and Alice points at the hat')

    # ---- the play, standing still
    b = ['<rect width="420" height="236" fill="#e4e0ea"/>', f'<path d="M0 200 H420" stroke="{INK}" stroke-width="2"/>']
    for i, n in enumerate((1, 2, 4, '?', '?')):
        x = 46+i*82
        b.append(post(x, 200, 118, .7)+f'<rect x="{x-21}" y="100" width="42" height="46" rx="3" fill="{PAPER if n != "?" else "#f3d9a0"}" stroke="{INK}" stroke-width="2"/>'+text(x, 131, n, 24)+text(x, 222, i+1, 17))
    save('play-still.svg', 420, 236, b, 'Five lamps in a row. On the first three are the numbers 1, 2 and 4, on the next two are question marks')
