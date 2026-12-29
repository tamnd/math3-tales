"""The pictures of D1 4.1: the pigeon post, its nine holes and its ten pigeons."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, line, person, save, text

OAK, DARK, WALL, NIGHT = '#c49a6a', '#3a2c20', '#efe4cc', '#46506e'
GREYS = ['#8e99a8', '#a9b1ba', '#7c8796', '#b8a99a', '#96a0ad', '#c3c7cb', '#858f9b', '#a39488', '#9aa6b5', '#707b8a']


def pigeon(x, y, s=1.0, c='#8e99a8', look=1, legs=True):
    """A pigeon; (x, y) is the point between its feet."""
    g = (f'<path d="M-3 -9 L-5 0 H-1 M5 -9 L5 0 H9" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>' if legs else '')
    g += f'<path d="M-14 -18 L-36 -11 L-34 -5 L-12 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M-20 -14 C-14 -30 6 -32 13 -44 C20 -48 26 -42 24 -34 C22 -18 12 -6 -4 -7 C-12 -7 -18 -9 -20 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
    g += f'<path d="M-24 -12 C-14 -25 0 -25 6 -20 C2 -11 -10 -9 -24 -12 Z" fill="#fff" opacity=".38"/><path d="M12 -36 C16 -30 21 -30 24 -33 C22 -24 18 -20 14 -18 C10 -24 10 -30 12 -36 Z" fill="#4d7c5a" opacity=".55"/><path d="M24 -41 L32 -38 L24 -36 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="19" cy="-41" r="1.9" fill="{INK}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def eyes(x, y, s=1.0):
    return ''.join(f'<circle cx="{x+d*s:.1f}" cy="{y:.1f}" r="{2.6*s:.1f}" fill="#ffd76a"/>' for d in (-5, 5))


def gurrisk(x, y, s=1.0, look=1, arm=-40):
    """The postmaster: small, in a grey coat and a flat cap."""
    return person(('officer', dict(h=112, coat='#7b7f77', hair='#d5d2ca', legs='#4a4a45')), x, y, s, look, arm)


def mid(i, x, y, w, h):
    """The middle of the floor of hole i (1 to 9)."""
    r, c = divmod(i-1, 3)
    return x+(c+.5)*w, y+(r+1)*h-10


def holes(x, y, w, h, wood=OAK):
    """The nine holes in the oak, in three rows."""
    b = [f'<rect x="{x-14}" y="{y-12}" width="{3*w+28}" height="{3*h+22}" rx="6" fill="{wood}" stroke="#7a5830" stroke-width="2.5"/>']
    for i in range(1, 10):
        u, v = mid(i, x, y, w, h); a = w*.37
        b += [f'<path d="M{u-a:.1f} {v:.1f} V{v-h*.42:.1f} C{u-a:.1f} {v-h*.76:.1f} {u+a:.1f} {v-h*.76:.1f} {u+a:.1f} {v-h*.42:.1f} V{v:.1f} Z" fill="{DARK}" stroke="#6d4f30" stroke-width="2"/>',
              line(u-a-5, v+1, u+a+5, v+1, '#8a6436', 4), f'<circle cx="{u-w*.41:.1f}" cy="{v-h*.72:.1f}" r="9.5" fill="{GOLD}" stroke="#7a5830"/>', text(u-w*.41, v-h*.72+5, i, 14, INK)]
    return ''.join(b)


def shelf(x, y, w, h, rows=7, cols=4):
    """The letter shelf that nobody has ever moved."""
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8a6238" stroke="#5d4122" stroke-width="3"/>']
    a, d = (w-12)/cols, (h-12)/rows
    for r in range(rows):
        for c in range(cols):
            u, v = x+6+c*a, y+6+r*d
            b += [f'<rect x="{u+3:.1f}" y="{v+3:.1f}" width="{a-6:.1f}" height="{d-6:.1f}" fill="#5d4122"/>']
            b += [f'<rect x="{u+6+j*5:.1f}" y="{v+d*.32-(r*3+c*5+j)%4*2:.1f}" width="4" height="{d*.68-5+(r*3+c*5+j)%4*2:.1f}" fill="{("#fffdf7", "#f3e2b8", "#dfe8ee")[(r+c+j) % 3]}"/>' for j in range((r*5+c*3) % 4+1)]
    return ''.join(b)


def cap(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 4 C-18 -12 14 -14 15 4 Z" fill="#2f5fa8" stroke="{INK}" stroke-width="1.2"/><path d="M-17 4 H-26" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="-9" cy="-3" r="2.4" fill="{DARK}"/></g>'


if __name__ == '__main__':
    # ---- 1: the long room under the roof
    b = [f'<rect width="800" height="450" fill="{WALL}"/><path d="M0 0 H800 V34 H0 Z" fill="#a07a4a"/><rect y="386" width="800" height="64" fill="#c9a473"/>']
    b += [line(0, y, 800, y, '#a9834f', 1.4) for y in (402, 422)] + [f'<path d="M{x} 34 L{x+34} 0" stroke="#7a5830" stroke-width="7"/>' for x in (20, 210, 430, 650)]
    H = (48, 76, 88, 94); b += [holes(*H), shelf(356, 34, 128, 352)]
    b += ['<rect x="560" y="84" width="118" height="128" fill="#cfe6f2" stroke="#7a5830" stroke-width="7"/><path d="M619 84 V212 M560 148 H678" stroke="#7a5830" stroke-width="4"/><path d="M566 196 C590 184 640 190 672 180 V208 H566 Z" fill="#a9cfdd"/>']
    b += [pigeon(*mid(i, *H), .84, GREYS[i], d) for i, d in ((2, 1), (6, -1), (7, 1))]
    b += [pigeon(590, 80, .8, GREYS[1]), pigeon(642, 80, .8, GREYS[4], -1), pigeon(752, 428, .85, GREYS[5], -1), pigeon(772, 440, .85, GREYS[8], -1), pigeon(452, 436, .85, GREYS[9])]
    b += [person('oliver', 592, 424, 1.3, 1, -20), person('alice', 516, 420, 1.3, 1, 30), gurrisk(694, 422, 1.35, -1, 5), pigeon(492, 336, .7, GREYS[0], -1, False)]
    b += [f'<circle cx="{x}" cy="{y}" r="2" fill="#8a6436"/>' for x, y in ((640, 440), (652, 434), (668, 443), (717, 441), (661, 433), (728, 445))]
    save('1-post.svg', 800, 450, b, 'A long room under a roof. On the left are nine holes with the numbers 1 to 9 in an oak wall, and close beside them a letter shelf goes up to the ceiling. An old man in a cap talks to Oliver and Alice, and pigeons sit everywhere')

    # ---- 2: nine in bed and one in the hand
    b = [f'<rect width="800" height="420" fill="{NIGHT}"/><rect y="366" width="800" height="54" fill="#6b5a48"/><circle cx="560" cy="250" r="190" fill="#ffe9a8" opacity=".20"/><circle cx="560" cy="250" r="110" fill="#ffe9a8" opacity=".24"/>']
    H = (40, 60, 100, 96); b += [holes(*H, '#94744f')]
    b += [pigeon(*mid(i, *H), .9, GREYS[i-1], 1 if i % 2 else -1) for i in range(1, 10)]
    b += [person('oliver', 440, 392, 1.15, -1, 8), pigeon(388, 304, 1, GREYS[9], -1, False), person('alice', 560, 392, 1.1, 1, -4)]
    b += [f'<path d="M599 300 C599 282 623 282 623 300" fill="none" stroke="{GOLD}" stroke-width="3"/><rect x="600" y="300" width="22" height="30" rx="4" fill="#ffe08a" stroke="{GOLD}" stroke-width="3"/><path d="M611 324 C605 316 611 312 611 306 C617 313 616 318 611 324 Z" fill="{RED}"/>']
    b += [person('abel', 710, 404, 1.1, -1, -20), f'<path d="M656 406 C640 362 668 344 708 346 C752 342 772 364 762 406 Z" fill="#d9c69a" stroke="{INK}"/>', pigeon(664, 316, .75, GREYS[2], 1, False)]
    save('1-tenth.svg', 800, 420, b, 'The pigeon post at night. In each of the nine holes sits one pigeon. Oliver stands in front of them with the tenth one in his hands. Alice holds a lamp and turns her back to the wall, and the professor sits with a pigeon in his arm')

    # ---- 3: at most one in each hole
    H = (40, 34, 104, 92); b = [holes(*H)]
    b += [pigeon(*mid(i, *H), .9, GREYS[i-1], 1 if i % 2 else -1) for i in range(1, 10)]
    b += [arrow(392, 170, 452, 170, INK, 4, 14)]
    b += [text(480+i*32, 182, 1, 32) for i in range(9)] + [text(496+i*32, 180, '+', 22, '#7a7568') for i in range(8)]
    b += [line(470, 200, 748, 200, INK, 2.5), text(608, 258, '9', 60), pigeon(690, 300, 1.25, GREYS[9], -1), text(752, 270, '?', 44, RED), text(752, 300, '10', 26, RED)]
    save('1-nine.svg', 800, 334, b, 'On the left are nine holes with one pigeon in each. On the right the nine ones are added, and the sum is 9. The tenth pigeon stands beside the sum with a question mark')

    # ---- 4: the cap
    b = [f'<rect width="800" height="400" fill="{WALL}"/><rect y="350" width="800" height="50" fill="#c9a473"/>']
    H = (40, 50, 100, 94); b += [holes(*H)] + [pigeon(*mid(i, *H), .9, GREYS[i-1], -1 if i % 2 else 1) for i in range(1, 10)]
    b += [person('oliver', 486, 380, 1.5, 1, -80), cap(486, 212, 1.55), pigeon(486, 201, 1.15, GREYS[9], 1), person('alice', 610, 380, 1.4, -1, 40), gurrisk(714, 380, 1.4, -1, -60)]
    b += [text(552, 170, '10', 30, RED)]
    save('1-cap.svg', 800, 400, b, 'Each of the nine holes has one pigeon. The tenth one sits on Oliver with his cap and makes itself comfortable. Oliver stands very straight, Alice points at him, and the postmaster looks on')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{WALL}"/>']
    for i in range(10):
        x, y, on = 37+(i % 5)*70, 36+i//5*82, i+1 in (1, 3, 6, 7)
        b += [f'<rect x="{x}" y="{y}" width="62" height="70" rx="9" fill="{"#f3dfa6" if on else PAPER}" stroke="{RED if i in (5, 6) else "#8a6436"}" stroke-width="{4 if i in (5, 6) else 1.6}"/>', text(x+31, y+(25 if on else 45), i+1, 20 if on else 28)]
        if on: b += [pigeon(x+31, y+65, .8, GREYS[i])]
    b += [text(209, 228, '?', 40, RED), line(40, 216, 180, 216, WOOD, 4), line(238, 216, 378, 216, WOOD, 4)]
    save('play-still.svg', 418, 250, b, 'Ten cards with the numbers 1 to 10. A pigeon sits on the 1, the 3, the 6 and the 7, and the 6 and the 7 have a red edge')
