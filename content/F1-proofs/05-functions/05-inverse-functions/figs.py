"""The pictures of F1 5.5: coats between the chairs, the violin there and back, eleven grey hats on one hook, and the last tram."""
from kit import GOLD, INK, PAPER, RED, arrow, person, save, text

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


def seat(x, y, n):
    """A theatre chair from the front, 84 wide; (x, y) is the middle of its base."""
    g = f'<rect x="{x-38}" y="{y-112}" width="76" height="86" rx="14" fill="#9b2f3f" stroke="{INK}" stroke-width="2"/><rect x="{x-38}" y="{y-34}" width="76" height="24" rx="7" fill="#b84a54" stroke="{INK}" stroke-width="2"/><path d="M{x-30} {y-10} V{y} M{x+30} {y-10} V{y}" stroke="{INK}" stroke-width="5"/>'
    return g+''.join(f'<rect x="{x+d-5}" y="{y-58}" width="10" height="48" rx="4" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>' for d in (-44, 44))+f'<circle cx="{x}" cy="{y-132}" r="15" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'+text(x, y-126, n, 18)


def violin(x, y, s=1.0, turn=0):
    g = f'<path d="M-4 -30 V-92 H4 V-30 Z" fill="#3b2a20"/><path d="M-6 -92 Q-8 -106 0 -106 Q8 -106 6 -92 Z" fill="#a5562f" stroke="{INK}" stroke-width="1.6"/><path d="M0 -36 Q22 -38 20 -18 Q10 -6 21 6 Q30 34 0 36 Q-30 34 -21 6 Q-10 -6 -20 -18 Q-22 -38 0 -36 Z" fill="#b8651e" stroke="{INK}" stroke-width="2"/><path d="M-5 -34 L-4 14 H4 L5 -34 Z" fill="#3b2a20"/><path d="M-10 -8 q-4 8 0 16 M10 -8 q4 8 0 16 M-8 6 H8" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def cloth(x, y, s=1.0):
    """The violin in its cloth, with a knot."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -108 Q14 -96 12 -44 Q32 -30 26 -8 Q36 20 20 36 Q0 46 -20 36 Q-36 20 -26 -8 Q-32 -30 -12 -44 Q-14 -96 0 -108 Z" fill="#d9e3ea" stroke="{INK}" stroke-width="2"/><path d="M-12 -44 Q0 -36 12 -44 M-26 -8 Q0 6 26 -8 M-18 20 Q0 28 20 18" fill="none" stroke="#7f97a8" stroke-width="2.4"/><path d="M0 -46 l-14 -10 l2 18 Z M0 -46 l14 -10 l-2 18 Z" fill="#9db4c4" stroke="{INK}" stroke-width="1.4"/></g>'


def case(x, y, s=1.0, strap=False):
    g = f'<path d="M-14 -112 Q0 -120 14 -112 L34 -40 V34 Q34 46 22 46 H-22 Q-34 46 -34 34 V-40 Z" fill="#33343c" stroke="{INK}" stroke-width="2"/><path d="M34 -30 q14 14 0 28" fill="none" stroke="{INK}" stroke-width="5"/>'
    if strap: g += f'<path d="M-35 4 H35" stroke="{RED}" stroke-width="12"/><rect x="-9" y="-6" width="18" height="20" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


HATS = (4, 7, 11, 6, 2)


def old_man(x, y, s=1.0, look=1, arm=None):
    """The guest who does not get his own hat back: a long brown coat, white hair."""
    return person(('bernard', dict(h=134, coat='#6b5b4a', hair='#e9e6de')), x, y, s, look, arm)


if __name__ == '__main__':
    # ---- 1: coats between the seats
    b = [f'<rect width="760" height="400" fill="#efe3cd"/><rect y="352" width="760" height="48" fill="{FLOOR}"/><rect x="716" width="44" height="400" fill="#c9b48c" stroke="{INK}" stroke-width="2"/>']
    b += [seat(x, 366, n) for n, x in ((9, 236), (10, 368), (11, 500), (12, 632))]
    b += [coat(x, 246, .98, c, 0, fur=f) for x, c, f in ((302, '#5b6b4a', False), (434, '#3f5f8f', True), (566, '#b9975b', False), (690, '#6b5b8c', False))]
    for x, h, k in ((302, 17, '9½'), (434, 19, '10½'), (566, 21, '11½'), (690, 23, '12½')):
        b += [f'<rect x="{x-34}" y="36" width="68" height="66" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(x, 62, f'K {h}', 21), text(x, 91, k, 22, RED), f'<path d="M{x} 106 V232" stroke="{RED}" stroke-width="2" stroke-dasharray="5 6"/>']
    b += [person(('edmund', dict(coat='#33343c', hair='#a8492e')), 74, 388, 1.5, 1, 40), person('alice', 170, 392, 1.25, 1, 70)]
    save('1-gaps.svg', 760, 400, b, 'The seats 9 to 12 of a row. The coats from the hooks K17, K19, K21 and K23 lie across the gaps, at nine and a half, ten and a half, eleven and a half and twelve and a half')

    # ---- 2: the violin goes in and out
    b = ['<rect width="760" height="430" fill="#eef3ee"/>', '<rect y="215" width="760" height="215" fill="#f7eddc"/>']
    X = (90, 283, 476, 669)
    for y, back in ((126, False), (336, True)):
        b += [violin(X[0], y, .92), cloth(X[1], y, .92), case(X[2], y, .88), case(X[3], y, .88, True)]
        for i in range(3):
            u, v = X[i]+48, X[i+1]-48
            b.append(arrow(v, y+6, u, y+6, RED, 4, 16) if back else arrow(u, y+6, v, y+6, INK, 4, 16))
        for i, t in enumerate(('+1', '÷2') if back else ('×2', '−1')):
            j = 1-i if back else i
            m = (X[j]+X[j+1])/2
            b.append(text(m, y-8, t, 28, RED if back else INK))
        b += [f'<circle cx="{X[j]}" cy="{y+66}" r="21" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(X[j], y+73, n, 20) for j, n in enumerate((11, 22, 21))]
    save('2-violin.svg', 760, 430, b, 'Above, from left to right: the violin goes into the cloth, into the case and under the strap, and 11 becomes 22 and then 21. Below, from right to left: the strap, the case and the cloth come off, and 21 becomes 22 and then 11')

    # ---- 3: the shelf of the director
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="394" width="760" height="36" fill="{FLOOR}"/>', f'<rect x="20" y="40" width="560" height="22" rx="4" fill="{RAIL}" stroke="{INK}" stroke-width="2"/>']
    for i, n in enumerate(HATS):
        x = 76+i*112
        b += [hook(x-4, 60, INK, 2.0), f'<rect x="{x-17}" y="6" width="34" height="30" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(x, 29, i+1, 21)]
        for j in range(n): b.append(hat(x+(4 if j % 2 else -4), 112+j*24, .84+.08*i, '#8a8d92' if i == 2 else COLS[(i*2+j*3) % 10], i == 2 and j == 7, (-5, 4, 0)[j % 3]))
    b += [director(672, 412, 1.75, -1, 58)]
    save('3-hats.svg', 760, 430, b, 'A shelf with five numbered hooks. Four hats hang on hook 1, seven on hook 2, eleven grey ones on hook 3, six on hook 4 and two on hook 5. Only one of the eleven has a blue feather. The director points at them')

    # ---- 4: the street at night
    b = ['<rect width="760" height="410" fill="#2b3040"/><rect y="340" width="760" height="70" fill="#4a4a55"/>']
    b += [f'<rect x="{x}" y="{y}" width="{w}" height="{340-y}" fill="#363c50"/>' for x, y, w in ((0, 90, 120), (130, 130, 110), (560, 100, 90), (660, 60, 100))]
    b += [f'<rect x="{x}" y="{y}" width="16" height="22" fill="#f1d58a" opacity=".75"/>' for x, y in ((24, 130), (70, 180), (160, 170), (200, 230), (590, 150), (690, 110), (720, 200))]
    b.append('<path d="M352 84 L210 372 H494 Z" fill="#f6e3ae" opacity=".25"/>')
    b.append('<path d="M352 372 V70" stroke="#14161c" stroke-width="8"/><path d="M334 70 L340 40 H364 L370 70 Z" fill="#ffe9a8" stroke="#14161c" stroke-width="3"/><path d="M330 40 H374 L352 22 Z" fill="#14161c"/>')
    b += [old_man(430, 384, 1.55, 1), hat(436, 191, 1.12, '#8a8d92')]
    # the tram, far away, with seven grey hats in it
    b.append('<rect x="20" y="238" width="250" height="100" rx="10" fill="#b8501e" stroke="#14161c" stroke-width="3"/><rect x="34" y="252" width="222" height="44" fill="#ffe9a8" stroke="#14161c" stroke-width="2"/><circle cx="70" cy="342" r="13" fill="#14161c"/><circle cx="220" cy="342" r="13" fill="#14161c"/>')
    for i in range(7): b.append(f'<circle cx="{52+i*31}" cy="286" r="9" fill="#e0b48f" stroke="{INK}" stroke-width="1"/>'+hat(52+i*31, 279, .42, '#8a8d92', i == 4))
    b += [f'<path d="M{x} {y} l-4 13" stroke="#9db4c4" stroke-width="1.6" opacity=".7"/>' for x, y in ((300, 60), (420, 110), (520, 50), (480, 180), (560, 260), (640, 300), (150, 60), (250, 160), (300, 220), (700, 250), (60, 40), (520, 330))]
    save('4-street.svg', 760, 410, b, 'A street at night. An old man with a grey hat without a feather stands under a lamp. Behind him a tram drives away with seven people in grey hats, and one of the hats has a blue feather')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{WALL}"/>']
    for y, tx, ns, c in ((62, ('×2', '−1'), ('?', '?', '21'), '#f3d9a0'), (174, ('?', '?'), ('?', '?', '21'), '#cfe0d6')):
        b += [f'<rect x="{x-30}" y="{y-26}" width="60" height="52" rx="8" fill="{c}" stroke="{INK}" stroke-width="2"/>'+text(x, y+8, t, 24) for x, t in zip((125, 295), tx, strict=True)]
        b += [f'<circle cx="{x}" cy="{y}" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, y+7, t, 20) for x, t in zip((40, 210, 380), ns, strict=True)]
    b += [arrow(x, 118, x+60, 118, INK, 3, 11) for x in (62,)]+[arrow(358, 118, 298, 118, RED, 3, 11)]
    save('play-still.svg', 420, 236, b, 'Above, two machines, times 2 and minus 1, and the number 21 comes out on the right. Below, two empty machines wait for the way back')
