"""The pictures of F1 2.6. The locks, the seven keys and the blue columns are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, line, person, save, text

LIT, DOORS = '#ffd36b', ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']
LOCKS = ('.3. .3. 23. 2.4 ..4 2.1 2.. 3.2 23. .12 .3. 5.. 2.4 5.. .3. 2.. ..4 2.4 2.4 2.. 3.. 23. 2.4 5.5 ..4 2.4 ..3 2.4 23. 2.. '
         '2.. 2.. 2.. .34 ..4 2.4 .34 32. 2.. .3. ..2 .3. 23. .2. 2.. 14. 23. ..4 13. ..4 1.. .34 .34 ..4 .55 ..4 2.. 2.. 23. .3.').split()
RING, SEVEN = ('234', '221', '322', '512', '143', '555', '131'), (4, 6, 10, 38, 46, 49, 55)


def fits(k, d): return all(w in ('.', t) for t, w in zip(k, LOCKS[d-1], strict=True))


def door(x, y, w, h, c, s=None, lit=False):
    """A door on hinges; (x, y) is the left end of its sill."""
    g = f'<rect x="{x-3}" y="{y-h-3}" width="{w+6}" height="{h+3}" fill="{PAPER}" stroke="{INK}"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{LIT if lit else c}" stroke="{INK}"/>'
    g += ''.join(f'<rect x="{x-2}" y="{y-h*k-3:.1f}" width="6" height="6" fill="{INK}"/>' for k in (.82, .2))+f'<circle cx="{x+w-6}" cy="{y-h*.45:.1f}" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width=".6"/>'
    return g+(text(x+w/2, y-h*.62, s, 14 if w < 40 else 17 if len(s) > 2 else 20, INK if lit else PAPER) if s is not None else '')


def kennax(x, y, s=1.0, look=1, arm=None):
    """The locksmith: a dark green dress, a leather apron, black hands and three files in the belt."""
    g = person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{k} -62 l2 -18" stroke="#c9cdd2" stroke-width="2.6"/><path d="M{k} -62 l-1 8" stroke="{WOOD}" stroke-width="4"/>' for k in (-9, -4, 1))+f'<path d="M-15 -60 L15 -60" stroke="{INK}" stroke-width="3"/></g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def mayor(x, y, s=1.0, look=1, arm=None, lean=7):
    """The mayor: a wine red coat, a chain, and a pocket full of keys that pulls to one side."""
    g = person(('abel', dict(h=132, coat='#8f2f3f', hair='#7d5a3c')), 0, 0, 1, 1, arm)
    g += f'<path d="M-9 -94 Q1 -66 11 -94" fill="none" stroke="{GOLD}" stroke-width="3.4"/><circle cx="1" cy="-78" r="5" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    if lean: g += f'<path d="M-26 -46 L-10 -46 L-7 -16 C-10 -8 -25 -8 -28 -16 Z" fill="#6f2230" stroke="{INK}"/>'+''.join(f'<path d="M{k} -46 v-7" stroke="{GOLD}" stroke-width="2.4"/><circle cx="{k}" cy="-56" r="3.4" fill="none" stroke="{GOLD}" stroke-width="2"/>' for k in (-24, -18, -12))
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate({-lean})">{g}</g>'


def key(x, y, teeth, s=1.0, turn=0, c=GOLD):
    """A key that lies with its ring at (x, y); the three teeth have heights from 1 to 5."""
    g = f'<circle cx="0" cy="0" r="9" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="4.6"/><rect x="11" y="-3" width="52" height="6" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<rect x="{31+i*11}" y="2" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def lamp(x, y, s=1.0):
    """A hand lamp that hangs from the point (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="26" r="44" fill="{LIT}" opacity=".28"/><path d="M-8 12 C-10 -4 10 -4 8 12" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-9 12 H9 L12 38 H-12 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><rect x="-13" y="37" width="26" height="6" fill="{INK}"/><rect x="-10" y="8" width="20" height="5" fill="{INK}"/></g>'


def tick(x, y, s=1.0): return f'<path d="M{x-9*s:.1f} {y} l{7*s:.1f} {8*s:.1f} l{13*s:.1f} {-18*s:.1f}" fill="none" stroke="{GREEN}" stroke-width="{5*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(x, y, s=1.0): return line(x-8*s, y-8*s, x+8*s, y+8*s, RED, 5*s)+line(x+8*s, y-8*s, x-8*s, y+8*s, RED, 5*s)


def hat(x, y, s, h, kind, c):
    """A hat for a person of the height h who stands at (x, y)."""
    g = {'top': f'<path d="M-12 0 L-10 -26 H12 L13 0 Z" fill="{c}" stroke="{INK}"/><path d="M-12 -5 H13" stroke="{PAPER}" stroke-width="3"/><path d="M-21 0 H22" stroke="{INK}" stroke-width="4.4" stroke-linecap="round"/>',
         'round': f'<path d="M-14 0 C-14 -22 16 -22 15 0 Z" fill="{c}" stroke="{INK}"/><path d="M-19 0 H20" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
         'wide': f'<path d="M-13 -1 C-12 -17 13 -17 14 -1 Z" fill="{c}" stroke="{INK}"/><ellipse cx="1" cy="0" rx="29" ry="5" fill="{c}" stroke="{INK}"/><circle cx="-11" cy="-7" r="4.5" fill="{RED}"/><circle cx="-4" cy="-8" r="3.6" fill="{GOLD}"/>',
         'cone': f'<path d="M-13 1 L2 -34 L15 1 Z" fill="{c}" stroke="{INK}"/><circle cx="2" cy="-35" r="4" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'}[kind]
    return f'<g transform="translate({x} {y-(h-9)*s:.1f}) scale({s})">{g}</g>'


def guest(who, x, y, s, look, coat, h, kind, c, arm=None):
    return person((who, dict(h=h, coat=coat)), x, y, s, look, arm)+hat(x, y, s, h, kind, c)


def window(x, y, w=108, h=66):
    """The court: a window as large as a tea tray, with a grille and a slot; (x, y) is its middle."""
    g = f'<rect x="{x-w/2-9}" y="{y-h/2-9}" width="{w+18}" height="{h+44}" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="#26302b" stroke="{INK}"/>'
    g += f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h*.62:.0f}" fill="#e9dfc6" stroke="{INK}"/>'
    g += ''.join(line(x-w/2+k*w/7, y-h/2, x-w/2+k*w/7, y+h/2, '#59636c', 4) for k in range(1, 7))+line(x-w/2, y, x+w/2, y, '#59636c', 4)
    return g+f'<rect x="{x-32}" y="{y+h/2+10}" width="64" height="11" rx="4" fill="{INK}"/>'


# ---- 1: a quarter to twelve
b = ['<rect width="760" height="420" fill="#dcd2bd"/>', '<path d="M0 356 H760 V420 H0 Z" fill="#c3b697"/>']
b += [f'<rect x="{x}" y="{y}" width="58" height="22" fill="#cdc1a6" opacity=".8"/>' for x, y in ((30, 60), (118, 108), (560, 74), (664, 120), (214, 40), (480, 30), (24, 168), (690, 204), (210, 160), (508, 170))]
b += [f'<rect x="{x}" y="0" width="44" height="356" fill="#e9e1ce" stroke="{INK}"/><rect x="{x-8}" y="340" width="60" height="18" fill="#d6ccb4" stroke="{INK}"/>' for x in (-14, 730)]
b += [f'<circle cx="380" cy="62" r="42" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>', *(line(380+36*u, 62+36*v, 380+30*u, 62+30*v, INK, 2) for u, v in ((0, 1), (0, -1), (1, 0), (-1, 0), (.5, .866), (.866, .5), (-.5, .866), (-.866, .5), (.5, -.866), (.866, -.5), (-.5, -.866), (-.866, -.5)))]
b += [line(380, 62, 351, 62, INK, 3), line(380, 62, 377, 41, INK, 5), f'<circle cx="380" cy="62" r="3.6" fill="{GOLD}"/>', window(380, 176)]
b += [guest('bernard', 40, 366, 1.02, 1, '#5a4a72', 130, 'top', '#26211f'), guest('nell', 98, 362, 1.02, 1, '#a8742e', 128, 'wide', '#4d7c5a'), guest('edmund', 156, 366, 1.0, 1, '#35557a', 124, 'round', '#8f2f3f')]
b += [guest('clara', 604, 364, 1.02, -1, '#2f6b5e', 122, 'cone', '#5a4a72'), guest('bernard', 660, 366, 1.04, -1, '#7a4a2b', 134, 'round', '#35557a'), guest('nell', 718, 362, 1.02, -1, '#5b6f8a', 126, 'top', '#8f2f3f')]
b += [kennax(236, 396, 1.24, 1, -30), hat(236, 396, 1.24, 130, 'round', '#7a4a2b'), f'<rect x="258" y="350" width="66" height="44" fill="#b98a52" stroke="{INK}" stroke-width="1.6"/>', *(f'<path d="M{268+i*12} 350 v-{22+i%3*6}" stroke="#c9cdd2" stroke-width="4"/><path d="M{268+i*12} 351 v-9" stroke="{WOOD}" stroke-width="7"/>' for i in range(5)), line(258, 366, 324, 366, '#7d5a34', 2)]
b += [mayor(528, 398, 1.24, -1, -40, 9), f'<g transform="translate(528 398) scale(-1.24 1.24) rotate(-9)">{hat(0, 0, 1, 132, "top", "#5a4a72")}</g>']
b += [person('alice', 66, 412, 1.1, 1, 24), person('oliver', 132, 414, 1.12, 1, -20), hat(66, 412, 1.1, 104, 'cone', '#d9a41c'), hat(132, 414, 1.12, 118, 'round', '#4a4a55')]
b += [vernaxa(632, 414, 1.16, -1, 30), person('abel', 712, 416, 1.08, -1, -50), hat(712, 416, 1.08, 146, 'wide', '#cfc6b0')]
save('1-court.svg', 760, 420, b, 'The front of the town hall with a clock at a quarter to twelve; under it a window as small as a tea tray with a grille and a slot; on the left the locksmith with a box of files, on the right the mayor, who leans to one side; between them the ground is empty; behind them people with all kinds of hats, and in front the children, the guard of the train and the professor')

# ---- 2: three papers, three orders
b = ['<rect width="720" height="380" fill="#efe8d8"/>']


def move(x, y, n, ours, what):
    """One move in a ring: blue for the clerk, golden for us."""
    c, pale = (GOLD, '#fbeecb') if ours else (BLUE, '#dfe7f8')
    return f'<rect x="{x-78}" y="{y-50}" width="156" height="100" rx="14" fill="{pale}" stroke="{c}" stroke-width="4"/>{what}<circle cx="{x-78}" cy="{y-50}" r="15" fill="{c}" stroke="{INK}"/>'+text(x-78, y-44, str(n), 18, '#fff' if not ours else INK)


for i, (x, yes) in enumerate(((124, 1), (360, 0), (596, 1))):
    b.append(f'<rect x="{x-108}" y="14" width="216" height="352" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>')
    b += [arrow(x, 134, x, 164, INK, 3, 13), arrow(x, 268, x, 290, INK, 3, 13), f'<circle cx="{x}" cy="326" r="30" fill="none" stroke="{GREEN if yes else RED}" stroke-width="4"/>', (tick if yes else cross)(x, 327, 1.5)]
    if i == 0: b += [move(x, 82, 1, False, door(x-20, 124, 40, 82, DOORS[3], '8')), move(x, 218, 2, True, key(x-46, 210, (3, 1, 2), 1.5))]
    if i == 1: b += [move(x, 82, 1, True, key(x-46, 74, (3, 1, 2), 1.5)), move(x, 218, 2, False, ''.join(door(x-64+j*34, 252, 26, 58, DOORS[j], s) for j, s in enumerate(('7', '8', '9', '10'))))]
    if i == 2: b += [move(x, 82, 1, False, key(x-46, 74, (3, 1, 2), 1.5)), move(x, 218, 2, True, door(x-50, 260, 40, 82, DOORS[1], '7')+key(x+6, 212, (3, 1, 2), .92)+cross(x+36, 220, 1.7))]
save('2-papers.svg', 720, 380, b, 'Three sheets of paper with two moves each; on the first a blue 1 with door 8 and then a golden 2 with a key that fits, and a green tick; on the second a golden 1 with a key and then a blue 2 with a row of doors, and a red cross; on the third a blue 1 with a key and then a golden 2 with door 7, which this key does not open, and a green tick')

# ---- 3: four o'clock, sixty hooks
b = ['<rect width="760" height="440" fill="#e8dcc2"/>', '<rect y="376" width="760" height="64" fill="#b99b6d"/>', *(line(x, 376, x-30, 440, '#9c7f52', 1.6) for x in range(40, 800, 76))]
b.append(f'<rect x="22" y="14" width="716" height="276" fill="#f6efdf" stroke="{WOOD}" stroke-width="7"/>')
for d in range(1, 61):
    x, y = 53+(d-1) % 15*46.7, 36+(d-1)//15*64
    k = '131' if d == 60 else ''.join(w if w != '.' else str((d*(3+2*i)+i) % 5+1) for i, w in enumerate(LOCKS[d-1]))
    assert fits(k, d)
    b += [text(x, y+5, str(d), 14), line(x-1, y+9, x+3, y+15, INK, 2.4), key(x, y+19, tuple(map(int, k)), .52, 90+(d*7 % 5-2)*1.5+(9 if d == 60 else 0), '#d9b75a' if d == 60 else GOLD)]
    if d == 60: b.append(f'<path d="M{x-4} {y+20} q-14 10 -11 30 q2 8 -4 9" fill="none" stroke="{RED}" stroke-width="1.8"/>')
b += [kennax(470, 430, 1.04, 1, -70), mayor(292, 430, 1.1, 1, -66, 0), person('alice', 178, 430, 1.05, 1, 60), person('oliver', 92, 430, 1.05, 1, 22), person('abel', 616, 431, .94, -1, -40)]
b += [f'<rect x="662" y="386" width="62" height="42" fill="#b98a52" stroke="{INK}"/>', *(line(676+i*11, 398+i % 2*9, 682+i*11, 412+i % 2*4, '#59636c', 2.4) for i in range(4)), f'<path d="M384 428 l26 -5 M396 416 v14" stroke="#5f4526" stroke-width="5"/><rect x="404" y="416" width="16" height="11" fill="#59636c" stroke="{INK}"/>']
save('3-shelf.svg', 760, 440, b, 'A wall with sixty numbered hooks in four rows, and on each hook hangs a key; the key on hook 60 is crooked and still has its string; in front stand the children, the mayor, who stands straight, the locksmith, who looks at the wall, and the professor beside an empty box of nails')

# ---- 4: seven keys and sixty doors
b = ['<rect width="760" height="292" fill="#fffdf7"/>']
for d in range(1, 61):
    x = 104+(d-1)*10.8
    if d in SEVEN: b += [f'<rect x="{x-5.4:.1f}" y="30" width="10.8" height="250" fill="#a9c0ee"/>', text(x, 23, str(d), 14, BLUE)]
for r, k in enumerate(RING):
    y = 50+r*34
    b += [line(98, y, 748, y, '#ddd5c3', 1), key(18, y-4, tuple(map(int, k)), .98)]
    for d in range(1, 61):
        if fits(k, d): b.append(f'<circle cx="{104+(d-1)*10.8:.1f}" cy="{y}" r="4.4" fill="{BLUE if d in SEVEN else GOLD}" stroke="{INK}" stroke-width=".8"/>')
save('4-seven.svg', 760, 292, b, 'Seven rows, each with a key at its left end, and sixty columns for the doors; a dot shows that the key opens the door; the row of the key 2 3 4 has 45 dots; no column is empty; the columns 4, 6, 10, 38, 46, 49 and 55 are blue and have one dot each, every one in another row')

# ---- 5: Saturday night, the rails end
b = ['<rect width="760" height="420" fill="#27324a"/>', *(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f3ecd9"/>' for x, y, r in ((300, 40, 1.6), (356, 92, 1.2), (420, 30, 1.8), (476, 74, 1.2), (560, 116, 1.4), (640, 150, 1.6), (706, 112, 1.2), (508, 150, 1), (590, 190, 1.2), (330, 140, 1), (724, 186, 1.4)))]
b += ['<path d="M530 420 L540 336 L522 306 H760 V420 Z" fill="#151b29"/>', '<path d="M650 420 L668 330 L694 306 L720 312 L760 296 V420 Z" fill="#1d2536" opacity=".8"/>']
b += [f'<path d="M0 306 H524 L534 330 L522 352 L532 384 L520 420 H0 Z" fill="#4a4638" stroke="{INK}" stroke-width="2"/>', '<path d="M524 306 L534 330 L522 352 L532 384" fill="none" stroke="#6d6753" stroke-width="3"/>']
b += [*(line(x, 304, x-5, 316, '#7d5a34', 7) for x in range(16, 524, 34)), '<path d="M0 303 H566 q10 1 15 8" fill="none" stroke="#aeb4b8" stroke-width="5"/>', f'<rect x="452" y="290" width="236" height="11" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M470 295 h60 M560 296 h90" stroke="#8a6a40" stroke-width="1.4"/>']
b += [f'<rect x="-10" y="150" width="190" height="112" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M-10 150 Q88 120 180 150 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M-10 230 H180" stroke="{GOLD}" stroke-width="3"/>', *(f'<rect x="{x}" y="168" width="44" height="46" rx="4" fill="{LIT}" stroke="{INK}"/>' for x in (16, 76, 130)), f'<rect x="-10" y="262" width="196" height="9" fill="{INK}"/>', *(f'<circle cx="{x}" cy="280" r="21" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="280" r="5" fill="{INK}"/>' for x in (36, 134))]
b += [f'<circle cx="378" cy="262" r="128" fill="{LIT}" opacity=".10"/>', person('abel', 226, 330, 1.02, 1, -30), vernaxa(312, 336, 1.12, 1, 30), lamp(362, 238, .9), person('alice', 418, 336, 1.08, 1, 8), person('oliver', 494, 334, 1.08, 1, -14)]
b += [f'<path d="M556 340 q10 6 14 18" fill="none" stroke="#8f979c" stroke-width="1.4" stroke-dasharray="3 5"/><ellipse cx="573" cy="368" rx="6" ry="4.6" fill="#aeb4b8" stroke="{INK}"/>']
b += [f'<g transform="rotate(-3 590 52)"><rect x="438" y="26" width="306" height="54" rx="4" fill="#9cc49a" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="{462+i*23.4:.1f}" cy="53" r="8.4" fill="{"#27324a" if i < 2 else "none"}" stroke="{INK}" stroke-width="1.6" {"" if i < 2 else "stroke-dasharray=" + chr(34) + "3 3" + chr(34)}/>' for i in range(12)), '</g>']
save('5-gorge.svg', 760, 420, b, 'Night; a green railway coach with lit windows has stopped, the rails run out over an edge and end in the air, and one single plank lies across the edge; the guard holds a lamp, the professor stands behind and the children stand at the edge, and a pebble falls into the dark; above it a long green ticket with twelve places, two of them punched')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>']
for i, (n, k) in enumerate(((4, '234'), (5, '514'), (7, '231'), (8, '312'), (12, None))):
    x = 20+i*80
    b += [door(x, 118, 58, 100, DOORS[i], str(n)), f'<rect x="{x+6}" y="76" width="46" height="24" rx="3" fill="#c9cdd2" stroke="{INK}"/>', text(x+29, 94, LOCKS[n-1].replace('.', '•'), 18)]
    b += [line(x+26, 132, x+32, 140, INK, 3)]
    if k: b.append(key(x+29, 150, tuple(map(int, k)), 1.0, 90))
    else: b.append(text(x+29, 188, '?', 40, RED))
save('play-still.svg', 420, 236, b, 'Five doors with the numbers 4, 5, 7, 8 and 12, and on each door a sign with what its lock wants; under each door is a hook; on four hooks hang keys, and under door 12 is a question mark')
