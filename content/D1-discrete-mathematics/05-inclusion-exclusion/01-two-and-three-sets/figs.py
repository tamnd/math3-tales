"""The pictures of D1 5.1: envelopes on the floor, two rings, three rings and the worst letter."""
import random

from kit import GOLD, INK, PAPER, RED, SKIN, arrow, person, save, text

OAK, DARK, WALL, HEMP, FLOOR = '#c49a6a', '#3a2c20', '#efe4cc', '#c9a66b', '#c9a473'
GREYS = ['#8e99a8', '#a9b1ba', '#7c8796', '#b8a99a', '#96a0ad', '#c3c7cb', '#858f9b', '#a39488', '#9aa6b5', '#707b8a']
TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'


def pigeon(x, y, s=1.0, c='#8e99a8', look=1, legs=True):
    """A pigeon; (x, y) is the point between its feet."""
    g = (f'<path d="M-3 -9 L-5 0 H-1 M5 -9 L5 0 H9" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>' if legs else '')
    g += f'<path d="M-14 -18 L-36 -11 L-34 -5 L-12 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M-20 -14 C-14 -30 6 -32 13 -44 C20 -48 26 -42 24 -34 C22 -18 12 -6 -4 -7 C-12 -7 -18 -9 -20 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
    g += f'<path d="M-24 -12 C-14 -25 0 -25 6 -20 C2 -11 -10 -9 -24 -12 Z" fill="#fff" opacity=".38"/><path d="M12 -36 C16 -30 21 -30 24 -33 C22 -24 18 -20 14 -18 C10 -24 10 -30 12 -36 Z" fill="#4d7c5a" opacity=".55"/><path d="M24 -41 L32 -38 L24 -36 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="19" cy="-41" r="1.9" fill="{INK}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def gurrisk(x, y, s=1.0, look=1, arm=-40):
    """The postmaster: small, in a grey coat and a flat cap."""
    return person(('officer', dict(h=112, coat='#7b7f77', hair='#d5d2ca', legs='#4a4a45')), x, y, s, look, arm)


def watch(x, y, s=1.0, look=1, arm=(24, -62), c='#b8372e', hat=True):
    """The night watch in one of his coats."""
    ax, ay = arm
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    g += ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-119" r="14" fill="{SKIN}"/><path d="M13 -121 l6 5 l-6 2 Z" fill="{SKIN}"/><path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 -111 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{TALL if hat else ""}</g>'


def toes(x, y, s=1.0, turn=0):
    """One footprint of a pigeon."""
    return f'<path transform="translate({x} {y}) rotate({turn}) scale({s})" d="M0 5 L0 -6 M0 0 L-5 -5 M0 0 L5 -5" fill="none" stroke="#7a5a3c" stroke-width="1.8" stroke-linecap="round"/>'


def envelope(x, y, s=1.0, wet=0, torn=0, feet=0, slips=0, turn=0):
    """A closed envelope with its damages; (x, y) is its middle, and it is 60 wide and 38 high."""
    edge = 'M-30 -19 H30 V19 H12 L7 9 L1 19 L-4 12 L-9 19 H-30 Z' if torn else 'M-30 -19 H30 V19 H-30 Z'
    g = f'<path d="{edge}" fill="#fffaf0" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/><path d="M-30 -19 L0 3 L30 -19" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cx="0" cy="2" r="4" fill="{RED}"/>'
    if wet: g += '<path d="M-29 18 V-8 C-22 -14 -12 -6 -14 2 C-6 6 -8 14 -10 18 Z" fill="#7fb2d6" opacity=".72"/><path d="M-20 25 c-4 6 4 6 0 0 M-26 29 c-4 6 4 6 0 0" fill="#7fb2d6" stroke="#7fb2d6"/>'
    if feet: g += toes(12, -9, .9, 60)+toes(19, 2, .9, 60)+toes(24, 11, .9, 75)
    g += ''.join(f'<g transform="translate({-24+i*17} -33)"><rect width="15" height="17" fill="#ffe58a" stroke="{INK}" stroke-width=".9"/><path d="M3 5 H12 M3 9 H12 M3 13 H9" stroke="{INK}" stroke-width="1"/><circle cx="7.5" cy="1" r="2" fill="{RED}"/></g>' for i in range(slips))
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def rope(x, y, r, c=HEMP):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="8"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#7a5a34" stroke-width="6" stroke-dasharray="1.5 7"/>'


if __name__ == '__main__':
    # ---- 1: Sunday morning
    rnd = random.Random(5)
    b = [f'<rect width="800" height="440" fill="{WALL}"/><rect y="214" width="800" height="226" fill="{FLOOR}"/><rect width="800" height="26" fill="#a07a4a"/>']
    b += ['<rect x="330" y="56" width="110" height="112" fill="#cfe6f2" stroke="#7a5830" stroke-width="7"/><path d="M385 56 V168 M330 112 H440" stroke="#7a5830" stroke-width="4"/>']
    b += [f'<rect x="38" y="42" width="256" height="156" rx="6" fill="{OAK}" stroke="#7a5830" stroke-width="2.5"/>']
    for i in range(9):
        x, y = 80+i % 3*84, 88+i//3*49
        b += [f'<path d="M{x-24} {y} V{y-20} C{x-24} {y-40} {x+24} {y-40} {x+24} {y-20} V{y} Z" fill="{DARK}"/>', pigeon(x, y-1, .62, GREYS[i], 1 if i % 2 else -1)]
    spots = [(40+i*52+rnd.uniform(-12, 12), 252+j*34+rnd.uniform(-7, 7)) for j in range(6) for i in range(15)]
    b += [envelope(x, y, .52, rnd.random() < .6, rnd.random() < .5, 0, 0, rnd.uniform(-40, 40)) for x, y in spots if not (x > 470 and y > 330) and not (250 < x < 330 and y > 290)]
    b += [f'<path d="M560 440 V398 H620 V356 H680 V314 H800 V440 Z" fill="#a9834f" stroke="{INK}" stroke-width="1.5"/>']
    b += [watch(728, 314, 1.35, -1, (36, -70)), f'<path d="M668 226 h34 l-3 28 h-28 Z" fill="#6b7280" stroke="{INK}"/><path d="M685 226 l-10 -26" stroke="{INK}" stroke-width="3"/><ellipse cx="685" cy="226" rx="17" ry="4" fill="#f3e2b8" stroke="{INK}"/>']
    b += [gurrisk(520, 420, 1.35, 1, 30), person('alice', 290, 420, 1.3, 1, 20)]
    save('1-floor.svg', 800, 440, b, 'The room of the pigeon post in the morning. Closed envelopes lie all over the floor, many of them wet and torn. On the stairs stands the night watch with a pot of glue, and Gurrisk and Alice look at him')

    # ---- 2: two rings
    b = [f'<rect width="800" height="390" fill="{FLOOR}"/>', rope(300, 195, 158), rope(480, 195, 158)]
    b += [envelope(x, y, .74, 1, 0, 0, 1, t) for x, y, t in ((218, 110, -12), (190, 180, 8), (226, 262, -4))]
    b += [envelope(x, y, .74, 1, 1, 0, 2, t) for x, y, t in ((390, 112, 6), (390, 286, -6))]
    b += [envelope(x, y, .74, 0, 1, 0, 1, t) for x, y, t in ((566, 114, 10), (596, 188, -8), (556, 268, 5))]
    b += [envelope(x, y, .74, 0, 0, 0, 0, t) for x, y, t in ((66, 340, 14), (738, 60, -16))]
    b += [text(272, 214, 42, 46), text(390, 214, 60, 46, RED), text(506, 214, 28, 46), text(738, 350, 30, 46)]
    save('1-two.svg', 800, 390, b, 'Two rings of rope that overlap. On the left are 42 wet letters with one slip, in the middle 60 letters that are wet and torn and have two slips, on the right 28 torn letters with one slip, and 30 lie outside')

    # ---- 3: three rings, slips after the pairs
    b = [f'<rect width="800" height="470" fill="{FLOOR}"/>', rope(318, 172, 138), rope(482, 172, 138), rope(400, 306, 138)]
    b += [envelope(110, 90, 1.1, 1), envelope(690, 90, 1.1, 0, 1), envelope(610, 410, 1.1, 0, 0, 1)]
    b += [arrow(150, 104, 184, 122, INK, 3, 10), arrow(650, 104, 616, 122, INK, 3, 10), arrow(568, 398, 534, 378, INK, 3, 10)]
    for x, y, two in ((258, 140, 0), (542, 140, 0), (400, 398, 0), (400, 104, 1), (322, 254, 1), (478, 254, 1)):
        b += [text(x, y, '2 − 1', 20), text(x, y+30, 1, 34)] if two else [text(x, y, 1, 42)]
    b += [text(400, 206, '3 − 3', 24, RED), text(400, 248, '0', 48, RED)]
    save('1-three.svg', 800, 470, b, 'Three rings of rope for wet, torn and walked on. A letter in one ring has one slip. A letter in two rings has 2 less 1, which is one. A letter in the middle has 3 less 3, which is none')

    # ---- 4: three on, three off, one back
    b = [f'<rect width="800" height="250" fill="{WALL}"/>']
    for k, (n, t) in enumerate(((3, '+3'), (0, '−3'), (1, '+1'))):
        x = 130+k*270
        b += [envelope(x, 128, 2.5, 1, 1, 1, n), text(x, 226, t, 36, RED if k == 1 else INK)]
        if k: b += [arrow(x-172, 128, x-104, 128, INK, 4, 14)]
    save('1-worst.svg', 800, 250, b, 'The worst letter, wet, torn and walked on, three times. First it has three slips, then it has none, and at the end it has one')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{FLOOR}"/>', rope(170, 92, 76), rope(248, 92, 76), rope(209, 160, 76)]
    b += [text(x, y, n, 28, INK if n == 1 else RED) for x, y, n in ((136, 84, 1), (282, 84, 1), (209, 216, 1), (209, 62, 2), (160, 144, 2), (258, 144, 2), (209, 122, 3))]
    b += [text(50, 60, 0, 28)]
    save('play-still.svg', 418, 250, b, 'Three rings that overlap, with the number of slips in each part: one in a single ring, two where two rings meet, three in the middle and none outside')
