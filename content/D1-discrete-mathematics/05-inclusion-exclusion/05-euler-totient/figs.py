"""The pictures of D1 5.5: midnight on the square, the running account, the three calls, and the door in the tower."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, line, person, save, text

NIGHT, LIT, GREY = '#2c3350', '#ffe08a', '#8d9088'
COATS = ('#b8372e', '#2f5f9e', '#e2b320')   # red, blue, and yellow with a hood
HATS = ('cap', 'straw', 'fur', 'tall')
HEMP = '#c9a66b'


def hat(kind, x, y, s=1.0, look=1):
    """A hat; (x, y) is the middle of the head that wears it. The head has the radius 14."""
    g = {
        'cap': f'<path d="M-16 -4 C-17 -23 14 -24 15 -5 Z" fill="#5f6b52" stroke="{INK}" stroke-width="1.4"/><path d="M4 -5 L26 -3" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><circle cx="0" cy="-19" r="2.2" fill="{INK}"/>',
        'straw': f'<ellipse cx="0" cy="-7" rx="29" ry="6" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -8 C-14 -28 14 -28 14 -8 Z" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -11 H14" stroke="{RED}" stroke-width="4"/>',
        'fur': '<path d="M-20 -3 q-5 -5 0 -9 q-3 -7 4 -10 q3 -6 9 -4 q6 -5 12 0 q7 -1 9 5 q6 4 3 9 q4 5 -1 9 q-18 -5 -36 0 Z" fill="#7a4f33" stroke="#4d3120" stroke-width="1.6"/><path d="M-13 -14 l3 -5 M-3 -18 l2 -5 M7 -16 l4 -4 M-7 -9 l2 -4 M3 -9 l3 -4 M12 -8 l3 -4" stroke="#4d3120" stroke-width="1.3"/>',
        'tall': f'<path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/>',
    }[kind]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


HOOD = '<path d="M-19 16 C-25 -6 -14 -18 1 -44 C9 -18 22 -8 18 16 Z" fill="#e2b320" stroke="#93700c" stroke-width="1.6" stroke-linejoin="round"/>'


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


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat='#26365e', hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def baker(x, y, s=1.0, look=1, arm=None):
    """The baker: a white coat and a soft white hat."""
    hat = f'<path d="M-15 -120 C-30 -128 -22 -146 -8 -142 C-2 -154 14 -150 14 -140 C26 -140 26 -124 14 -120 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -120 H14" stroke="{INK}" stroke-width="3"/>'
    return person(('edmund', dict(h=130, coat='#f3ecd9', hair='#5a4632')), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def pilot(x, y, s=1.0, look=1, arm=None):
    """The pilot of the harbour: a green coat, a white cap and a telescope under her arm."""
    cap = f'<path d="M-17 -115 C-20 -132 14 -134 15 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -115 L21 -113" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    g = person(('clara', dict(h=126, coat='#1f7a70', hair='#5a4632')), x, y, s, look, arm)
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{cap}</g>'


def three(x, y, s=1.0, look=1, arm=20):
    """Counter Three: a small man in office grey with felt slippers and a tin tag."""
    g = person(('officer', dict(h=112, coat=GREY, hair='#c3b59a', legs='#5a5c56')), 0, 0, 1, 1, arm)
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}<path d="M-12 1 h11 q3 0 3 -5 h-14 Z M3 1 h13 q3 0 2 -5 h-15 Z" fill="#a9aca3" stroke="{INK}" stroke-width="1"/><rect x="-6" y="-62" width="12" height="15" rx="2" fill="#dfe4e6" stroke="{INK}"/><g transform="translate(0 -50) scale({look} 1)">{text(0, 0, 3, 13)}</g></g>'


def bell(x, y, s=1.0, tilt=0):
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><path d="M0 -26 V-8" stroke="#6d4f30" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="25" r="5" fill="{INK}"/><path d="M-7 -8 H7 C10 6 12 14 20 22 H-20 C-12 14 -10 6 -7 -8 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/></g>'


def lamp(x, y, s=1.0):
    """A small hand lamp that burns; (x, y) is its handle."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="20" r="26" fill="{LIT}" opacity=".3"/><path d="M0 0 V6" stroke="{INK}" stroke-width="2"/><rect x="-7" y="6" width="14" height="22" rx="3" fill="#fff3bf" stroke="{INK}" stroke-width="2"/></g>'


def house(x, w, h, base, wall, lights, cols=2):
    """A house at night; lights says which windows are lit and where somebody looks out."""
    g = f'<path d="M{x} {base} V{base-h} L{x+w/2} {base-h-w*.42} L{x+w} {base-h} V{base} Z" fill="{wall}" stroke="{NIGHT}" stroke-width="1.5"/>'
    for i, on in enumerate(lights):
        u, v = x+w*(i % cols+.5)/cols-13, base-h+14+(i//cols)*50
        g += f'<rect x="{u}" y="{v}" width="26" height="32" fill="{LIT if on else NIGHT}" stroke="#20243a" stroke-width="2"/>'
        if on == 2: g += f'<path d="M{u+4} {v+32} q9 -14 18 0 Z" fill="#fff"/><circle cx="{u+13}" cy="{v+17}" r="7.5" fill="{SKIN}"/><path d="M{u+5} {v+15} q8 -16 17 0 Z" fill="#9db4c4"/><circle cx="{u+11}" cy="{v+18}" r="1.2" fill="{INK}"/><circle cx="{u+16}" cy="{v+18}" r="1.2" fill="{INK}"/>'
    return g


if __name__ == '__main__':
    # ---- 1: midnight
    b = [f'<rect width="800" height="460" fill="{NIGHT}"/><circle cx="96" cy="66" r="26" fill="#f3ecd9"/>'] + [f'<circle cx="{x}" cy="{y}" r="1.8" fill="#f3ecd9"/>' for x, y in ((180, 40), (252, 78), (330, 28), (402, 60), (486, 24), (560, 70), (640, 30), (716, 62), (770, 24))]
    for x, w, h, wall, lights in ((-20, 130, 170, '#5c6280', (1, 2, 1, 1)), (110, 110, 210, '#6a6480', (2, 1, 1, 2)), (220, 96, 160, '#565d78', (1, 1, 2, 1)), (484, 100, 180, '#6a6480', (1, 2, 1, 1)), (584, 116, 220, '#5c6280', (2, 1, 1, 1, 1, 2)), (700, 124, 160, '#565d78', (1, 2, 1, 1))): b += [house(x, w, h, 330, wall, lights)]
    b += [house(316, 168, 210, 330, '#7a7488', (1, 2, 1, 1, 1, 1), 3), '<rect x="380" y="268" width="40" height="62" fill="#3a2c20" stroke="#20243a" stroke-width="2"/>']
    b += ['<rect y="328" width="800" height="132" fill="#7d7a86"/>'] + [f'<path d="M0 {y} H800" stroke="#6b6874" stroke-width="1.5"/>' for y in (352, 384, 422)]
    b += [f'<ellipse cx="400" cy="408" rx="96" ry="22" fill="#a5a8ab" stroke="{INK}" stroke-width="1.6"/><path d="M304 408 v18 q96 40 192 0 v-18" fill="#93969a" stroke="{INK}" stroke-width="1.6"/><ellipse cx="400" cy="405" rx="80" ry="15" fill="#5f86a3"/>']
    b += [three(550, 440, 1.25, -1, 0), bell(494, 332, 1.15, 18)] + [f'<path d="M{494-r} {318-r*.4} q-8 {r*.7} 0 {r*1.1}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>' for r in (34, 48, 62)]
    b += [person('clara', 118, 436, 1.02, 1, 40), person('bernard', 190, 442, 1.02, 1, 30), person('oliver', 254, 446, 1.02, 1, 50), person('nell', 716, 440, 1.02, -1, 40), person('alice', 654, 446, 1.02, -1, 30)]
    save('5-midnight.svg', 800, 460, b, 'Night. In each house all windows are lit, and people in nightcaps look out. On the square beside a fountain stands a small man in grey felt slippers with a hand bell, and people come from both sides')

    # ---- 2: the running account
    steps, b = [('360', 360, 360)], ['<rect width="800" height="420" fill="#fffdf7"/>']
    for d in (-180, -120, -72, 60, 36, 24, -12): steps.append((('+' if d > 0 else '\u2212')+str(abs(d)), d, steps[-1][2]+d))
    Y = lambda v: 330-v*.76
    for i, (sign, d, v) in enumerate(steps):
        x, top, low = 34+i*96, max(v, v-d) if i else 360, min(v, v-d) if i else 0
        b += [f'<rect x="{x}" y="{Y(top):.1f}" width="66" height="{(top-low)*.76:.1f}" fill="{BLUE if i == 0 else RED if d < 0 else GREEN}" stroke="{INK}" stroke-width="1.4"/>', text(x+33, 396, sign, 26, BLUE if i == 0 else RED if d < 0 else GREEN)]
        if i: b += [line(x-30, Y(v-d), x, Y(v-d), INK, 1.2)]
        if i: b += [text(x+33, Y(low)+24 if v < 0 or d < 0 and v > 50 else Y(top)-8, str(v).replace('-', '\u2212'), 22)]
    b += [line(20, Y(0), 784, Y(0), INK, 2)]
    save('5-account.svg', 800, 420, b, 'Eight steps of an account. It starts at 360, falls by 180, by 120 and by 72 to minus 12, rises by 60, by 36 and by 24 to 108, and falls by 12 to 96')

    # ---- 3: a half, a third, a fifth
    b, left = ['<rect width="800" height="380" fill="#fffdf7"/>'], 360
    for r, p in enumerate((2, 3, 5)):
        y, w, part = 26+r*88, left*2, left*2/p
        b += [f'<rect x="20" y="{y}" width="{w}" height="46" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{20+w-part:.1f}" y="{y}" width="{part:.1f}" height="46" fill="{SOFT}" stroke="{INK}" stroke-width="1.6"/>'] + [line(20+w*k/p, v, 20+w*k/p, v+9, INK, 1.6) for k in range(1, p) for v in (y, y+37)]
        b += [text(20+(w-part)/2, y+33, left-left//p, 30), text(20+w-part/2, y+33, '\u2212'+str(left//p), 26 if r < 2 else 22, RED)]
        b += [f'<path d="M20 {y+48} V{y+86} M{20+w-part:.1f} {y+48} V{y+86}" stroke="#a89878" stroke-width="1.4" stroke-dasharray="4 4"/>']
        left -= left//p
    b += [f'<rect x="20" y="290" width="{left*2}" height="46" fill="{LIT}" stroke="{INK}" stroke-width="2.4"/>', text(20+left, 323, left, 32)]
    for k, (a, c) in enumerate(((1, 2), (2, 3), (4, 5))):
        x = 420+k*84
        b += [text(x-42, 323, '\u00b7', 34), text(x, 306, a, 26), line(x-16, 314, x+16, 314, INK, 2), text(x, 338, c, 26)]
    b += [text(330, 323, '360', 32), text(668, 323, '= 96', 32)]
    save('5-parts.svg', 800, 380, b, 'A long bar of 360 loses a half, the bar of 180 that is left loses a third, and the bar of 120 loses a fifth. A bar of 96 is left')

    # ---- 4: the door in the tower
    b = [f'<rect width="800" height="470" fill="{NIGHT}"/>'] + [f'<circle cx="{x}" cy="{y}" r="1.8" fill="#f3ecd9"/>' for x, y in ((40, 40), (122, 92), (214, 34), (300, 74), (380, 30), (450, 96))]
    b += ['<path d="M520 470 V0 H800 V470 Z" fill="#847a72"/>'] + [f'<path d="M520 {y} H800" stroke="#746a63" stroke-width="1.6"/>' for y in range(28, 470, 36)] + [f'<path d="M588 246 V96 C588 40 712 40 712 96 V246 Z" fill="#4a3524" stroke="{INK}" stroke-width="3"/>']
    b += [f'<path d="M588 246 V96 L566 78 V262 Z" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/>', watch(2, 'cap', 654, 246, 1.05, -1, False, (22, -78))]
    stair = [(470+i*-94, 246+i*52) for i in range(6)]
    b += [f'<path d="M800 246 H{stair[0][0]} ' + ' '.join(f'V{y+52} H{x-94}' for x, y in stair) + ' V470 H800 Z" fill="#a89c8f" stroke="#5e554e" stroke-width="2"/>']
    who = [('oliver', 536, 246, .98), ('alice', 428, 298, .98), ('three', 330, 350, .98), ('bernard', 236, 402, .92), ('clara', 144, 454, .92)]
    for k, x, y, s in who: b += [three(x, y, s, 1, 20) if k == 'three' else person(k, x, y, s, 1, 40)]
    b += [lamp(569, 152, 1.15), lamp(461, 218), lamp(376, 269), lamp(272, 294), lamp(181, 355)]
    b += [f'<circle cx="{14+i*17.5:.0f}" cy="{388+(i*29) % 34:.0f}" r="9" fill="{LIT}" opacity=".25"/><circle cx="{14+i*17.5:.0f}" cy="{388+(i*29) % 34:.0f}" r="3.6" fill="{LIT}"/>' for i in range(5)]
    save('5-lamps.svg', 800, 470, b, 'Night, high up at a tower. A door stands open, and the night watch looks out in his yellow coat with a cap on the hood. Oliver holds up a burning lantern, and behind him Alice, Counter Three and others stand on the stairs, each with a lamp')

    # ---- the play, before it starts
    b = ['<rect width="420" height="190" fill="#fffdf7"/>']
    for m in range(1, 31):
        x, y, gone = 30+(m-1) % 10*40, 34+(m-1)//10*58, [c for p, c in ((2, BLUE), (3, RED), (5, GREEN)) if m % p == 0]
        b += [f'<circle cx="{x}" cy="{y}" r="17" fill="{"#fff" if gone else LIT}" stroke="{INK}" stroke-width="{1 if gone else 2}"/>', text(x, y+6, m, 18, '#8d877c' if gone else INK)]
        b += [line(x-3+8*(k-(len(gone)-1)/2), y+19, x+3+8*(k-(len(gone)-1)/2), y-19, c, 2.4) for k, c in enumerate(gone)]
    save('play-still.svg', 420, 190, b, 'The numbers 1 to 30. The multiples of two, three and five are crossed out, each with a colour of its own, and 1, 7, 11, 13, 17, 19, 23 and 29 are lit')
