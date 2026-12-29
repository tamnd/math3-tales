"""The pictures of F1 2.3. The locks and the walk of the pedlar are the ones of sums.py."""
from kit import GOLD, INK, PAPER, WOOD, arrow, cat, line, person, save, text

SKY, ROAD, STONE, LIT = '#e4ecef', '#cbbfa6', '#8d8a82', '#ffd36b'
WALLS = ['#e9cfae', '#d9b7a0', '#cfd5c0', '#e6d9b8', '#c9c4d4']
DOORS = ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']


def door(x, y, w, h, c, s=None, lit=False):
    """A door on hinges; (x, y) is the left end of its sill."""
    g = f'<rect x="{x-3}" y="{y-h-3}" width="{w+6}" height="{h+3}" fill="{PAPER}" stroke="{INK}"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{LIT if lit else c}" stroke="{INK}"/>'
    g += ''.join(f'<rect x="{x-2}" y="{y-h*k-3:.1f}" width="6" height="6" fill="{INK}"/>' for k in (.82, .2))+f'<circle cx="{x+w-6}" cy="{y-h*.45:.1f}" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width=".6"/>'
    return g+(text(x+w/2, y-h*.62, s, 14 if w < 40 else 17 if len(s) > 2 else 20, INK if lit else PAPER) if s is not None else '')


def paper(x, y, turn=0):
    """A signed paper with lines of writing."""
    g = f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-15" y="-20" width="30" height="40" fill="#fff" stroke="{INK}"/>'
    return g+''.join(line(-10, k, 10 if k < 6 else 2, k, '#8a8678', 1.6) for k in (-12, -5, 2, 9))+'<path d="M-9 15 q4 -5 7 0 t8 -1" fill="none" stroke="#1d4ed8" stroke-width="1.6"/></g>'


def kennax(x, y, s=1.0, look=1, arm=None):
    """The locksmith: a dark green dress, a leather apron, black hands and three files in the belt."""
    g = person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{k} -62 l2 -18" stroke="#c9cdd2" stroke-width="2.6"/><path d="M{k} -62 l-1 8" stroke="{WOOD}" stroke-width="4"/>' for k in (-9, -4, 1))+f'<path d="M-15 -60 L15 -60" stroke="{INK}" stroke-width="3"/></g>'


def mayor(x, y, s=1.0, look=1, arm=None, lean=7):
    """The mayor: a wine red coat, a chain, and a pocket full of keys that pulls to one side."""
    g = person(('abel', dict(h=132, coat='#8f2f3f', hair='#7d5a3c')), 0, 0, 1, 1, arm)
    g += f'<path d="M-9 -94 Q1 -66 11 -94" fill="none" stroke="{GOLD}" stroke-width="3.4"/><circle cx="1" cy="-78" r="5" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    if lean: g += f'<path d="M-26 -46 L-10 -46 L-7 -16 C-10 -8 -25 -8 -28 -16 Z" fill="#6f2230" stroke="{INK}"/>'+''.join(f'<path d="M{k} -46 v-7" stroke="{GOLD}" stroke-width="2.4"/><circle cx="{k}" cy="-56" r="3.4" fill="none" stroke="{GOLD}" stroke-width="2"/>' for k in (-24, -18, -12))
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate({-lean})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def key(x, y, teeth, s=1.0, turn=0, c=GOLD):
    """A key that lies with its ring at (x, y); the three teeth have heights from 1 to 5."""
    g = f'<circle cx="0" cy="0" r="9" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="4.6"/><rect x="11" y="-3" width="52" height="6" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<rect x="{31+i*11}" y="2" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def bucket(x, y, s=1.0):
    """A bucket full of keys; (x, y) is the middle of its base."""
    g = ''.join(key(a, -34+b, t, .5, r) for a, b, t, r in ((-12, 0, (2, 4, 1), -70), (0, -4, (3, 1, 5), -95), (11, 0, (5, 2, 2), -110), (-4, 2, (1, 3, 4), -50), (6, 2, (4, 4, 2), -130)))
    g += f'<path d="M-22 -36 L22 -36 L16 0 L-16 0 Z" fill="#8f979c" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -26 H20 M-17 -8 H17" stroke="#6d757a" stroke-width="2"/><path d="M-21 -34 C-18 -70 18 -70 21 -34" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def pedlar(x, y, s=1.0, look=1, arm=None, bag=True):
    """The key pedlar: a mustard yellow coat, a hat with a feather and a bag that is larger than he is."""
    g = ''
    if bag: g += '<path d="M-16 -104 C-66 -112 -78 -20 -44 -14 C-20 -10 -8 -30 -10 -90 Z" fill="#7d6a4a" stroke="#3b3a36"/><path d="M-60 -70 q20 10 44 2" fill="none" stroke="#5f4f36" stroke-width="3"/>'
    g += person(('dealer', dict(h=128, coat='#b5862f', hair='#4a3a2a')), 0, 0, 1, 1, arm)
    g += '<path d="M-19 -121 Q0 -130 20 -119 L18 -115 Q0 -124 -18 -116 Z" fill="#5a3a3f" stroke="#3b3a36"/><path d="M-13 -121 C-12 -140 12 -140 13 -121 Z" fill="#5a3a3f" stroke="#3b3a36"/><path d="M-9 -128 C-24 -136 -26 -150 -20 -156 C-12 -146 -8 -138 -7 -128 Z" fill="#4d7c5a" stroke="#3b3a36"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def bag(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -92 C-62 -96 -70 -8 -38 -4 C-10 0 0 -20 -4 -80 Z" fill="#7d6a4a" stroke="{INK}"/><path d="M-54 -58 q20 10 44 2" fill="none" stroke="#5f4f36" stroke-width="3"/></g>'


BAD = [6, 8, 10, 12, 14, 21, 24, 27, 38, 41, 44, 46, 49, 51, 55]
SHOWN = [1, 2, 3, 4, 5, 7, 9, 11, 13, 15, 16, 17, 18, 19, 20, 22, 23, 25, 26]

# ---- 1: Monday evening
b = ['<rect width="760" height="390" fill="#34425e"/>', '<circle cx="90" cy="60" r="22" fill="#f6ecc9"/>', *(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#f6ecc9"/>' for x, y in ((160, 40), (230, 78), (300, 30), (420, 56), (520, 24), (30, 120))), '<path d="M0 300 H760 V390 H0 Z" fill="#7d745f"/>']
b += [f'<rect x="452" y="74" width="308" height="228" fill="#b99a86" stroke="{INK}"/><path d="M440 74 L606 12 L772 74 Z" fill="#8a4030" stroke="{INK}"/>', door(560, 286, 74, 150, '#8f2f3f', '19'), *(f'<rect x="{x}" y="138" width="48" height="58" fill="{LIT}" stroke="{INK}" stroke-width="2"/>'+line(x+24, 138, x+24, 196, INK, 2)+line(x, 167, x+48, 167, INK, 2) for x in (482, 672)), f'<path d="M540 286 H654 V296 H670 V308 H524 V296 H540 Z" fill="{STONE}" stroke="{INK}"/>']
b += [f'<rect x="0" y="120" width="236" height="182" fill="#8d8f9b" stroke="{INK}"/><path d="M-10 120 L118 72 L246 120 Z" fill="#6f3a30" stroke="{INK}"/>', door(24, 302, 54, 112, DOORS[1], '6'), door(100, 302, 54, 112, DOORS[3], '7'), door(176, 302, 54, 112, DOORS[5], '8')]
b += ['<circle cx="352" cy="118" r="80" fill="#6d6748" opacity=".5"/><circle cx="352" cy="118" r="48" fill="#a08c4c" opacity=".6"/>', line(352, 372, 352, 132, '#26211f', 6), f'<path d="M338 134 L342 100 H362 L366 134 Z" fill="{LIT}" stroke="{INK}" stroke-width="2"/><path d="M336 100 L352 86 L368 100 Z" fill="#26211f"/>']
b += [mayor(540, 368, 1.22, -1, 4), pedlar(424, 370, 1.24, 1, 0), '<path d="M456 262 h50 l-6 40 l-12 -8 l-14 10 l-12 -8 Z" fill="#5a3a7a" stroke="#3b3a36"/>', key(462, 256, (2, 3, 4), .7)]
b += [person('oliver', 268, 374, 1.25, 1, 42), person('alice', 206, 376, 1.22, 1, 12), person('abel', 146, 376, 1.12, 1), kennax(662, 372, 1.18, -1, -70), bucket(706, 374, .95), cat(312, 380, .8)]
save('1-pedlar.svg', 760, 390, b, 'Evening in the street; under a lamp stands a man with a feather in his hat and a large bag on his back, and he holds out a golden key on a purple cloth to the mayor; Oliver throws up his arm and Alice reaches for his sleeve; the locksmith stands beside her bucket and looks on')


# ---- 2: the walk: odd numbers above, even numbers below, as in a street
def spot(d): return 44+((d-1)//2)*54, 116 if d % 2 else 262


b = [f'<rect width="740" height="300" fill="{ROAD}"/>', f'<rect y="18" width="740" height="104" fill="{WALLS[0]}"/><rect y="186" width="740" height="82" fill="#a9a7b8"/>', line(0, 121, 740, 121, STONE, 5), line(0, 267, 740, 267, STONE, 5)]
for d in range(1, 27):
    x, y = spot(d)
    b.append(door(x-16, y, 32, 66, '#5a5f6b' if d not in SHOWN else GOLD, str(d), d in SHOWN))
path = [(spot(d)[0], 138 if d % 2 else 172) for d in SHOWN]
b += ['<path d="M'+' L'.join(f'{x} {y}' for x, y in path)+'" fill="none" stroke="#c2410c" stroke-width="3.6" stroke-dasharray="1 8" stroke-linecap="round"/>', arrow(path[-1][0]-3, 172, path[-1][0]+28, 172, '#c2410c', 3, 13)]
b.append(f'<ellipse cx="{spot(12)[0]}" cy="230" rx="27" ry="42" fill="none" stroke="#c2410c" stroke-width="3" stroke-dasharray="7 6"/>')
save('2-walk.svg', 740, 300, b, 'A street from above and from the front: the doors 1 to 25 with odd numbers on one side and 2 to 26 with even numbers on the other; nineteen of them are bright and a dotted path joins them; the doors 6, 8, 10, 12, 14, 21 and 24 are dark, and a ring of dashes is around number 12')

# ---- 3: the same key in two locks
b, U = [], 15
for y0, wants, no in ((70, '2..', 7), (270, '5..', 12)):
    b += [f'<rect x="196" y="{y0+18}" width="330" height="110" rx="6" fill="{"#dfe7d8" if no == 7 else "#eed9cf"}" stroke="{INK}" stroke-width="2"/>']
    for i, h in enumerate((2, 3, 4)):
        x = 250+i*88; w = wants[i]; deep = 5 if w == '.' else int(w)
        b.append(f'<rect x="{x-20}" y="{y0+16}" width="40" height="{deep*U+4}" fill="#4c453d"/>')
        if w == '.': b.append(f'<rect x="{x-20}" y="{y0+16}" width="40" height="{deep*U+4}" fill="none" stroke="#fffdf7" stroke-dasharray="4 4"/>')
        ok = w == '.' or int(w) == h
        b.append(f'<rect x="{x-16}" y="{y0+6}" width="32" height="{h*U+(12 if w == "." else 13)}" fill="{GOLD if ok else "#c2410c"}" stroke="{INK}" stroke-width="1.4"/>'+text(x, y0+32, str(h), 20, INK if ok else PAPER))
        if w != '.': b.append(text(x, y0+deep*U+42, w, 22, '#4d7c5a' if ok else '#c2410c'))
    b += [f'<rect x="96" y="{y0-10}" width="390" height="20" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="70" cy="{y0}" r="32" fill="none" stroke="{INK}" stroke-width="15"/><circle cx="70" cy="{y0}" r="32" fill="none" stroke="{GOLD}" stroke-width="12"/>']
    b += [door(556, y0+128, 60, 130, DOORS[no % 6], str(no), no == 7)]
    b.append(f'<path d="M640 {y0+66} l12 14 l24 -32" fill="none" stroke="#4d7c5a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' if no == 7 else line(642, y0+50, 672, y0+80, '#c2410c', 8)+line(672, y0+50, 642, y0+80, '#c2410c', 8))
save('3-teeth.svg', 700, 420, b, 'A key with three teeth of the heights 2, 3 and 4, two times; in lock 7 the first slot is 2 deep and the tooth fills it; in lock 12 the first slot is 5 deep, and the tooth with the height 2 hangs in the empty slot')

# ---- 4: how many of the sixty
X = lambda n: 40+n*11   # noqa: E731
b = [f'<rect x="{X(0)-5.5}" y="84" width="{61*11}" height="30" fill="#fff" stroke="{INK}"/>']
b += [f'<rect x="{X(n)-5}" y="85" width="10" height="28" fill="{"#c2410c" if n == 0 else "#4d7c5a" if n == 60 else "#e4c98a"}"/>' for n in range(61)]
b += [text(X(n), 136, str(n), 16) for n in (0, 10, 20, 30, 40, 50, 60)]
b += [arrow(X(45), 44, X(45), 80, INK, 3, 12), key(X(45)-26, 26, (2, 3, 4), .85), text(X(45)+44, 34, '45', 20)]
b += [f'<path d="M{X(0)-5} 156 v8 H{X(59)+5} v-8" fill="none" stroke="#1d4ed8" stroke-width="3"/>', text(X(29.5), 190, '¬ ∀', 26, '#1d4ed8'), text(X(60), 54, '∀', 26, '#4d7c5a'), text(X(0), 54, '¬ ∃', 26, '#c2410c'), f'<path d="M{X(1)-5} 74 v-8 H{X(45)-14} M{X(45)+14} 66 H{X(60)+5} v8" fill="none" stroke="#8a6a1c" stroke-width="3"/>', text(X(22), 54, '∃', 26, '#8a6a1c')]
save('4-between.svg', 740, 204, b, 'A row of 61 small boxes with the numbers 0 to 60; the box 0 is red, the box 60 is green, all the others are yellow; a key points at 45; a blue bracket goes from 0 to 59 and a brown one from 1 to 60')

# ---- the play, standing still
b = ['<rect width="420" height="190" fill="#e9e2d0"/>']
for i, ok in enumerate((1, 1, 0, 1, 1)):
    x = 128+i*36
    b += [f'<rect x="{x-14}" y="70" width="28" height="48" rx="4" fill="{("#8f2f3f", "#8f2f3f", "#8f2f3f", "#35557a", "#35557a")[i]}" stroke="{INK}"/>', f'<path d="M{x-7} 92 l5 6 l9 -13" fill="none" stroke="#fffdf7" stroke-width="3.4"/>' if ok else line(x-6, 87, x+6, 99, PAPER, 3.4)+line(x+6, 87, x-6, 99, PAPER, 3.4)]
for x, on in ((56, 0), (364, 1)):
    b += [f'<circle cx="{x}" cy="78" r="46" fill="{LIT}" opacity=".45"/>' if on else '', f'<circle cx="{x}" cy="78" r="28" fill="{LIT if on else "#8d8a82"}" stroke="{INK}" stroke-width="2"/><rect x="{x-12}" y="104" width="24" height="20" fill="#5b6472" stroke="{INK}"/>', line(x-12, 111, x+12, 111, INK), line(x-12, 117, x+12, 117, INK)]
b += [text(56, 164, '∀', 30), text(364, 164, '?', 30)]
save('play-still.svg', 420, 190, b, 'Two lamps, and between them five small locks, three red and two blue; one lock does not open; the left lamp is off and the right lamp is on')
