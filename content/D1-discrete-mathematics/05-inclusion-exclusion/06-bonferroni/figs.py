"""The pictures of D1 5.6: the kettle, the running sum, the two plates, and the tenth hole."""
from math import comb, factorial

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, line, person, save, text

OAK, DARK, WALL, FLOOR, NIGHT, LIT = '#c49a6a', '#3a2c20', '#efe4cc', '#c9a473', '#46506e', '#ffe08a'
GREYS = ['#8e99a8', '#a9b1ba', '#7c8796', '#b8a99a', '#96a0ad']
COATS = ('#b8372e', '#2f5f9e', '#e2b320')   # red, blue, and yellow with a hood
HATS = ('cap', 'straw', 'fur', 'tall')
HOOD = '<path d="M-19 16 C-25 -6 -14 -18 1 -44 C9 -18 22 -8 18 16 Z" fill="#e2b320" stroke="#93700c" stroke-width="1.6" stroke-linejoin="round"/>'


def pigeon(x, y, s=1.0, c='#8e99a8', look=1, legs=True):
    """A pigeon; (x, y) is the point between its feet."""
    g = (f'<path d="M-3 -9 L-5 0 H-1 M5 -9 L5 0 H9" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>' if legs else '')
    g += f'<path d="M-14 -18 L-36 -11 L-34 -5 L-12 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M-20 -14 C-14 -30 6 -32 13 -44 C20 -48 26 -42 24 -34 C22 -18 12 -6 -4 -7 C-12 -7 -18 -9 -20 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
    g += f'<path d="M-24 -12 C-14 -25 0 -25 6 -20 C2 -11 -10 -9 -24 -12 Z" fill="#fff" opacity=".38"/><path d="M12 -36 C16 -30 21 -30 24 -33 C22 -24 18 -20 14 -18 C10 -24 10 -30 12 -36 Z" fill="#4d7c5a" opacity=".55"/><path d="M24 -41 L32 -38 L24 -36 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="19" cy="-41" r="1.9" fill="{INK}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def hat(kind, x, y, s=1.0, look=1):
    """A hat; (x, y) is the middle of the head that wears it. The head has the radius 14."""
    g = {
        'cap': f'<path d="M-16 -4 C-17 -23 14 -24 15 -5 Z" fill="#5f6b52" stroke="{INK}" stroke-width="1.4"/><path d="M4 -5 L26 -3" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><circle cx="0" cy="-19" r="2.2" fill="{INK}"/>',
        'straw': f'<ellipse cx="0" cy="-7" rx="29" ry="6" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -8 C-14 -28 14 -28 14 -8 Z" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -11 H14" stroke="{RED}" stroke-width="4"/>',
        'fur': '<path d="M-20 -3 q-5 -5 0 -9 q-3 -7 4 -10 q3 -6 9 -4 q6 -5 12 0 q7 -1 9 5 q6 4 3 9 q4 5 -1 9 q-18 -5 -36 0 Z" fill="#7a4f33" stroke="#4d3120" stroke-width="1.6"/><path d="M-13 -14 l3 -5 M-3 -18 l2 -5 M7 -16 l4 -4 M-7 -9 l2 -4 M3 -9 l3 -4 M12 -8 l3 -4" stroke="#4d3120" stroke-width="1.3"/>',
        'tall': f'<path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/>',
    }[kind]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def watch(coat, head, x, y, s=1.0, look=1, lantern=False, arm=(24, -62), mood=0):
    """The night watch. coat is 0, 1, 2 or None for a man in his shirt; head is a hat, 'hood' or None."""
    c = '#f4efe2' if coat is None else COATS[coat]
    edge = '#a9a290' if coat is None else c
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{edge}" stroke-width="{2 if coat is None else 6}" stroke-linejoin="round"/>'
    if coat is None: g += ''.join(f'<path d="M{d} -98 L{1.7*d} -24" stroke="#9db4c4" stroke-width="2"/>' for d in (-7, 0, 7))
    else: g += '<path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>' + ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    if coat == 2: g += f'<g transform="translate(0 -121)">{HOOD}</g>'
    ax, ay = arm
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{edge if coat is None else c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="#f0cba8"/>'
    if lantern: g += f'<path d="M{ax} {ay} V{ay+7}" stroke="{INK}" stroke-width="2"/><circle cx="{ax}" cy="{ay+20}" r="25" fill="{GOLD}" opacity=".28"/><rect x="{ax-8}" y="{ay+8}" width="16" height="22" rx="3" fill="#ffe9a3" stroke="{INK}" stroke-width="2.4"/>'
    g += '<circle cx="0" cy="-119" r="14" fill="#f0cba8"/><path d="M13 -121 l6 5 l-6 2 Z" fill="#f0cba8"/>'
    if coat != 2: g += '<path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 {-111+mood} q4 {3-2*mood} 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    if head in HATS: g += hat(head, 0, -125 if coat == 2 else -119)
    if head is None and coat != 2: g += '<path d="M-14 -119 C-17 -136 8 -139 13 -126 C5 -127 -6 -128 -14 -119 Z" fill="#6f6a63"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def hatless(k, x, y, s=1.0, look=1, arm=None):
    """One of the three brothers, k = 0, 1, 2 from tall to small, without a hat."""
    h, coat = ((140, '#8a5a3c'), (118, '#5b6f8f'), (92, '#6f8a4d'))[k]
    return person(('edmund', dict(h=h, coat=coat, hair='#b5702f')), x, y, s, look, arm)


def kettle(x, y, s=1.0):
    """A kettle that one can have a bath in; (x, y) is the middle of its floor."""
    g = f'<path d="M-96 -20 C-190 -40 -150 -128 -214 -140 L-196 -166 C-120 -150 -146 -84 -88 -86 Z" fill="#a9592f" stroke="{INK}" stroke-width="2.5"/><path d="M-84 0 C-128 -50 -112 -122 -62 -140 H62 C112 -122 128 -50 84 0 Z" fill="#c06a3a" stroke="{INK}" stroke-width="2.5"/>'
    g += '<path d="M-86 -44 C-88 -84 -76 -112 -54 -124" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".4"/>'
    g += f'<ellipse cx="0" cy="-140" rx="64" ry="11" fill="{DARK}" stroke="{INK}" stroke-width="2.5"/><path d="M-60 -138 C-64 -226 64 -226 60 -138" fill="none" stroke="#5a4632" stroke-width="9"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def bucket(x, y, s=1.0):
    """A bucket; (x, y) is the top of its handle."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-15 22 C-14 -8 14 -8 15 22" fill="none" stroke="{INK}" stroke-width="2"/><path d="M-17 22 H17 L12 54 H-12 Z" fill="#8a9aa6" stroke="{INK}" stroke-width="1.6"/><ellipse cx="0" cy="22" rx="17" ry="4.5" fill="#6fa3c0" stroke="{INK}" stroke-width="1.4"/></g>'


def walnut(x, y, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><ellipse rx="12" ry="10" fill="#b5824a" stroke="#6d4a24" stroke-width="1.5"/><path d="M0 -10 V10 M-6 -6 q3 3 0 6 q-3 3 1 5 M6 -6 q-3 3 0 6 q3 3 -1 5" fill="none" stroke="#6d4a24" stroke-width="1.2"/></g>'


def plate(x, y, n, colour):
    """A plate seen from above with n walnuts on it."""
    at = {0: (), 1: ((0, 0),), 4: ((-12, -11), (13, -11), (-12, 12), (13, 12)), 6: ((-13, -20), (13, -20), (-13, 1), (13, 1), (-13, 22), (13, 22))}[n]
    return f'<circle cx="{x}" cy="{y}" r="46" fill="#fff" stroke="{colour}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="35" fill="none" stroke="#d9d2c4" stroke-width="1.4"/>' + ''.join(walnut(x+a, y+b, .92) for a, b in at)


def hole(x, y, w=74, h=78):
    """One hole in the oak; (x, y) is the middle of its floor."""
    a = w*.4
    return f'<path d="M{x-a:.1f} {y} V{y-h*.45:.1f} C{x-a:.1f} {y-h*.8:.1f} {x+a:.1f} {y-h*.8:.1f} {x+a:.1f} {y-h*.45:.1f} V{y} Z" fill="{DARK}" stroke="#6d4f30" stroke-width="2"/>' + line(x-a-5, y+1, x+a+5, y+1, '#8a6436', 4)


if __name__ == '__main__':
    # ---- 1: the kettle on the stove
    b = [f'<rect width="800" height="440" fill="{WALL}"/><rect y="372" width="800" height="68" fill="{FLOOR}"/>'] + [line(0, y, 800, y, '#a9834f', 1.4) for y in (392, 414)]
    b += ['<path d="M0 0 H800 V26 H0 Z" fill="#a07a4a"/><rect x="372" y="26" width="34" height="140" fill="#4b4640"/>', kettle(400, 268, 1.02)]
    b += [f'<rect x="286" y="268" width="228" height="122" rx="8" fill="#4b4640" stroke="{INK}" stroke-width="2.5"/><rect x="276" y="262" width="248" height="14" rx="4" fill="#5f5952" stroke="{INK}" stroke-width="2"/><rect x="356" y="302" width="88" height="56" rx="6" fill="#2b241f" stroke="#8c8794" stroke-width="3"/><path d="M372 354 q4 -22 14 -16 q4 -24 16 -4 q12 -14 14 6 q12 -6 12 14 Z" fill="#e07a2c"/><path d="M386 354 q6 -14 12 -4 q8 -10 14 4 Z" fill="{LIT}"/>']
    b += [pigeon(446, 128, .85, GREYS[1], -1)]
    b += [hatless(0, 66, 408, 1.18, 1, 8), hatless(1, 142, 412, 1.18, 1, 30), hatless(2, 216, 420, 1.2, 1, 50)]
    b += [watch(None, None, 590, 414, 1.22, -1, False, (36, -74)), f'<g transform="translate(546 316)"><ellipse rx="20" ry="54" fill="#a9592f" stroke="{INK}" stroke-width="2.5"/><ellipse rx="13" ry="42" fill="none" stroke="#d99a6c" stroke-width="2"/><circle cx="-14" cy="0" r="8" fill="#5a4632" stroke="{INK}"/></g>', '<circle cx="548" cy="324" r="5.5" fill="#f0cba8"/>']
    b += [person('oliver', 700, 420, 1.2, -1, -70), bucket(682, 372, .9), bucket(740, 368, .9)]
    save('6-kettle.svg', 800, 440, b, 'A kettle nearly as large as a bathtub stands on a stove, and a pigeon sits on its edge. Three brothers of three sizes stand on the left. On the right the night watch in his shirt holds the lid like a shield, and Oliver has two buckets')

    # ---- 2: too much, too little, in turn
    runs = [sum((-1)**j/factorial(j) for j in range(t+1)) for t in range(8)]
    X, Y = lambda k: 62+k*96, lambda v: 322-v*270
    b = ['<rect width="800" height="396" fill="#fffdf7"/>']
    b += [f'<path d="M{X(k)} {Y(runs[k]):.1f} H{X(k+1)} V{Y(runs[k+1]):.1f} H{X(k)} Z" fill="{LIT}" opacity=".55"/>' for k in range(7)]
    b += [f'<path d="M30 {Y(runs[-1]):.1f} H772" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="8 6"/>', '<path d="M' + ' L'.join(f'{X(k)} {Y(v):.1f}' for k, v in enumerate(runs)) + f'" fill="none" stroke="{INK}" stroke-width="1.5"/>']
    for k, v in enumerate(runs):
        c = RED if k % 2 else BLUE
        b += [f'<circle cx="{X(k)}" cy="{Y(v):.1f}" r="8" fill="{c}" stroke="#fff" stroke-width="1.6"/>', text(X(k), Y(v)+(30 if k % 2 else -18), f'{v:.4f}'.rstrip('0').rstrip('.'), 21, c)]
        b += [text(X(k), 380, '1' if k == 0 else ('\u2212' if k % 2 else '+')+(f'1/{factorial(k)}' if k > 1 else '1'), 19, '#6b665c')]
    save('6-swing.svg', 800, 396, b, 'Eight points from left to right: 1, 0, 0.5, 0.3333, 0.375, 0.3667, 0.3681 and 0.3679. They lie above and below a dashed line in turn, and they come closer to it each time')

    # ---- 3: the two plates
    b, cnt = [f'<rect width="800" height="420" fill="{WOOD}" opacity=".35"/>', line(20, 210, 780, 210, '#a89878', 1.4), line(267, 16, 267, 404, '#a89878', 1.4), line(533, 16, 533, 404, '#a89878', 1.4)], 0
    for t in range(6):
        x, y, d = 133.5+(t % 3)*266.5, (t//3)*210, comb(5, t)
        cnt += (-1)**t*d
        b += [text(x, y+40, ('\u2212' if t % 2 else '+')+str(d), 30, RED if t % 2 else BLUE), plate(x-54, y+104, max(cnt, 0), BLUE), plate(x+54, y+104, max(-cnt, 0), RED), text(x, y+190, str(cnt).replace('-', '\u2212'), 30)]
    save('6-plates.svg', 800, 420, b, 'Six steps, each with a left plate and a right plate. The left plates hold 1, 0, 6, 0, 1 and 0 walnuts, and the right plates hold 0, 4, 0, 4, 0 and 0')

    # ---- 4: the tenth hole
    b = [f'<rect width="800" height="440" fill="{NIGHT}"/><rect y="376" width="800" height="64" fill="#6d5f55"/>', f'<circle cx="462" cy="196" r="190" fill="{LIT}" opacity=".16"/>', f'<circle cx="462" cy="196" r="110" fill="{LIT}" opacity=".2"/>']
    b += [f'<rect x="24" y="66" width="266" height="288" rx="6" fill="{OAK}" stroke="#7a5830" stroke-width="2.5"/>']
    for i in range(9):
        x, y = 74+(i % 3)*88, 152+(i//3)*92
        b += [hole(x, y)] + ([pigeon(x-2, y-3, .72, GREYS[i % 5], 1 if i % 2 else -1)] if i != 4 else []) + [f'<circle cx="{x-34}" cy="{y-62}" r="9" fill="{GOLD}" stroke="#7a5830"/>', text(x-34, y-57, i+1, 13)]
    b += [f'<rect x="322" y="96" width="166" height="152" rx="6" fill="{OAK}" stroke="#7a5830" stroke-width="2.5"/>', hole(404, 234, 152, 112), pigeon(374, 231, .95, GREYS[3], 1)]
    b += [f'<rect x="362" y="106" width="84" height="26" rx="3" fill="{GOLD}" stroke="#7a5830" stroke-width="2"/><path d="M376 125 V115 M432 125 V115 M370 120 C386 110 422 110 438 120" fill="none" stroke="#6d4f30" stroke-width="2.4"/>']
    b += [f'<g transform="translate(436 214) rotate(-6)"><rect x="-26" y="-17" width="52" height="34" fill="#c9a06a" stroke="{INK}" stroke-width="1.5"/><path d="M-26 -17 L0 4 L26 -17" fill="none" stroke="{INK}" stroke-width="1.4"/></g>']
    b += [watch(1, 'straw', 536, 408, 1.45, -1, False, (56, -128)), person('oliver', 634, 412, 1.2, -1, 20), person('alice', 722, 414, 1.2, -1, 40)]
    b += [f'<g transform="translate(596 312)"><path d="M0 0 V8" stroke="{INK}" stroke-width="2"/><circle cx="0" cy="22" r="30" fill="{LIT}" opacity=".4"/><rect x="-10" y="8" width="20" height="28" rx="3" fill="#fff3bf" stroke="{INK}" stroke-width="2.2"/></g>']
    save('6-tenth.svg', 800, 440, b, 'Night in the pigeon post. Nine holes with numbers are on the left. In a tenth one, with a small brass plate above it, a pigeon has moved to one side, and the night watch in his blue coat and straw hat pushes in an old brown envelope. Oliver and Alice look on')

    # ---- the play, before it starts
    b = ['<rect width="420" height="130" fill="#fffdf7"/>', line(20, 66, 400, 66, '#6b665c', 1.8), f'<rect x="262" y="50" width="70" height="32" fill="{LIT}" stroke="#a88a2c"/>']
    b += [f'<circle cx="{x}" cy="66" r="{r}" fill="{c}" opacity="{o}"/>' for x, r, c, o in ((40, 6, RED, .45), (386, 6, BLUE, .45), (262, 9, RED, 1), (332, 9, BLUE, 1))]
    b += [text(262, 108, '0.3333', 20), text(332, 38, '0.375', 20)]
    save('play-still.svg', 420, 130, b, 'A line with four points. The last two are red and blue, and the strip between them is yellow')
