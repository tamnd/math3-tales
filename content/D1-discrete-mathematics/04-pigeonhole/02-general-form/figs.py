"""The pictures of D1 4.2: ninety guests, nine cups of tea and one plank."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, line, person, save, text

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


COUNT = (9, 14, 11, 12, 8, 15, 10, 11, 10)
MOVED = (11, 11, 11, 11, 11, 12, 11, 11, 11)
CUPS = (.62, .80, .55, .72, .90, .60, .70, .50, .66)


def cup(x, y, w, h, full, c):
    """A cup without a front: one sees how high the tea stands."""
    t = y-h*full
    g = f'<path d="M{x+w/2-1:.1f} {y-h*.75:.1f} c16 -2 16 {h*.5:.1f} -3 {h*.5:.1f}" fill="none" stroke="{c}" stroke-width="5"/>'
    g += f'<path d="M{x-w/2:.1f} {y-h:.1f} L{x-w*.36:.1f} {y:.1f} H{x+w*.36:.1f} L{x+w/2:.1f} {y-h:.1f} Z" fill="#fffdf7" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
    a, b = w*(.36+.14*full)-3, w*.36-2
    return g + f'<path d="M{x-a:.1f} {t:.1f} L{x-b:.1f} {y-2:.1f} H{x+b:.1f} L{x+a:.1f} {t:.1f} Z" fill="#b5702c"/>'


def stack(x, y, n, over, c=BLUE, w=17):
    """n small marks in a column that stands on (x, y); the marks after the first `over` are red."""
    return ''.join(f'<rect x="{x-w/2:.1f}" y="{y-(k+1)*15:.1f}" width="{w}" height="12" rx="4" fill="{c if k < over else RED}"/>' for k in range(n))


if __name__ == '__main__':
    # ---- 1: a hundred pigeons
    b = [f'<rect width="800" height="470" fill="{WALL}"/><path d="M0 0 H800 V22 H0 Z" fill="#a07a4a"/><rect y="406" width="800" height="64" fill="#c9a473"/>']
    b += [f'<rect y="{y}" width="800" height="9" fill="#a07a4a" stroke="#7a5830"/>' for y in (62, 108)] + [line(0, 432, 800, 432, '#a9834f', 1.4)]
    H = (48, 148, 88, 82); b += [holes(*H), shelf(356, 117, 128, 289, 6)]
    n = 0
    for y, m in ((62, 24), (108, 24)):
        for k in range(m):
            b += [pigeon(22+k*33, y, .62, GREYS[(k*7+y) % 10], 1 if (k*k+y) % 3 else -1)]; n += 1
    for i in range(1, 10):
        u, v = mid(i, *H)
        for d in ((-12, 12) if i % 2 else (0,)): b += [pigeon(u+d, v, .55, GREYS[(i+d) % 10], 1 if d < 1 else -1)]; n += 1
    b += [person('oliver', 560, 436, 1.3, 1, 60), person('alice', 640, 436, 1.3, -1, 10), gurrisk(734, 440, 1.35, -1, -10)]
    b += [pigeon(734, 283, .7, GREYS[3], -1)]
    for x, y, k, d in ((40, 440, 1, 1), (92, 458, 5, 1), (140, 436, 8, -1), (190, 460, 2, 1), (238, 440, 0, -1), (290, 458, 6, 1), (340, 440, 4, 1), (392, 460, 9, -1), (438, 440, 7, 1), (484, 462, 3, -1), (600, 462, 5, 1), (676, 462, 1, -1), (782, 462, 8, -1), (508, 400, 6, 1), (520, 200, 1, 1), (560, 205, 7, -1)):
        if y > 210: b += [pigeon(x, y, .7, GREYS[k], d)]; n += 1
    save('2-guests.svg', 800, 470, b, 'The room of the pigeon post is full of pigeons. They sit in two long rows on the rafters, in the holes, on the floor and on the cap of the postmaster. Oliver points up at them')

    # ---- 2: the tea
    b = [f'<rect width="800" height="330" fill="{WALL}"/><rect y="236" width="800" height="94" fill="#b98a55"/><rect y="236" width="800" height="7" fill="#8a6238"/>']
    b += [person('oliver', 118, 300, 1.6, 1, 24), person('alice', 430, 300, 1.6, -1, 0), person('abel', 610, 330, 1.6, -1, 0), '<rect y="240" width="800" height="90" fill="#b98a55"/><rect y="236" width="800" height="7" fill="#8a6238"/>']
    b += [f'<g transform="translate(196 158) rotate(16)"><path d="M-34 -22 C-46 24 46 24 34 -22 Z" fill="#7d99a8" stroke="{INK}" stroke-width="2"/><path d="M34 -8 C52 -8 50 -26 64 -30" fill="none" stroke="#7d99a8" stroke-width="9"/><path d="M-36 -14 C-62 -16 -56 16 -34 8" fill="none" stroke="#7d99a8" stroke-width="7"/><path d="M-30 -24 C-24 -38 24 -38 30 -24 Z" fill="#93adba" stroke="{INK}" stroke-width="2"/><circle cx="0" cy="-39" r="5" fill="{GOLD}"/></g>', '<path d="M264 156 C272 170 272 190 272 206" fill="none" stroke="#b5702c" stroke-width="4"/>']
    for i, (f, w, h, c) in enumerate(zip(CUPS, (54, 42, 60, 46, 38, 56, 44, 62, 48), (52, 60, 44, 62, 58, 48, 66, 42, 54), ('#4d7c5a', '#a63d2f', '#3b6fa0', '#c79a2b', '#6b5b8c', '#4d7c5a', '#a63d2f', '#3b6fa0', '#c79a2b'), strict=True)):
        b += [cup(280+i*58, 262+(i % 2)*42, w, h, f, c)]
    save('2-tea.svg', 800, 330, b, 'Oliver pours tea from a pot. Alice and the professor stand behind the table and look on. On the table are nine cups, and each has another shape. The tea stands at another height in each of them')

    # ---- 3: the night count
    b = [line(40, 290, 780, 290, INK, 2)]
    for i, c in enumerate(COUNT):
        x = 84+i*80; b += [stack(x, 288, c, 11, '#7c8796', 34), text(x, 288-c*15-(28 if c == 10 else 9), c, 26, RED if c > 11 else INK), f'<circle cx="{x}" cy="312" r="13" fill="{GOLD}" stroke="#7a5830"/>', text(x, 318, i+1, 17)]
    y = 288-100/9*15
    b += [line(36, y, 786, y, RED, 2.5, 'stroke-dasharray="9 6"')]
    save('2-count.svg', 800, 336, b, 'Nine columns for the nine holes, with 9, 14, 11, 12, 8, 15, 10, 11 and 10 marks. A dashed red line lies a little above the eleventh mark. The columns with 14, 12 and 15 go above it')

    # ---- 4: seven pigeons move, and the plank goes under hole 6
    b = [line(40, 290, 780, 290, INK, 2)]
    for i, (old, new) in enumerate(zip(COUNT, MOVED, strict=True)):
        x = 84+i*80; keep = min(old, new)
        b += [stack(x, 288, keep, 99, '#7c8796', 34)] + [f'<rect x="{x-17}" y="{288-(k+1)*15}" width="34" height="12" rx="4" fill="{GREEN}"/>' for k in range(keep, new)] + [f'<rect x="{x-17}" y="{288-(k+1)*15}" width="34" height="12" rx="4" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>' for k in range(keep, old)]
        b += [text(x, 288-max(old, new)*15-9, new, 26), f'<circle cx="{x}" cy="{322 if i == 5 else 312}" r="13" fill="{GOLD}" stroke="#7a5830"/>', text(x, 328 if i == 5 else 318, i+1, 17)]
    b += [f'<rect x="{84+5*80-32}" y="292" width="64" height="12" fill="#b08a5b" stroke="#6d4f30" stroke-width="1.6"/><circle cx="{84+5*80-24}" cy="298" r="2" fill="{INK}"/><circle cx="{84+5*80+24}" cy="298" r="2" fill="{INK}"/>']
    save('2-plank.svg', 800, 344, b, 'The nine columns after the change. Seven marks have gone from the second, the fourth and the sixth column to four others. Now eight columns have 11 marks, and the sixth has 12. A plank lies under it')

    # ---- the play, before it starts
    from math import cos, pi, sin
    ring = (10, 1, 4, 9, 5, 3, 7, 8, 2, 6)
    b = [f'<rect width="418" height="250" fill="{WALL}"/><circle cx="209" cy="125" r="66" fill="#c49a6a" stroke="#7a5830" stroke-width="3"/>']
    for i, v in enumerate(ring):
        x, y = 209+98*cos(2*pi*i/10-pi/2), 125+98*sin(2*pi*i/10-pi/2)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="{"#f3dfa6" if i in (6, 7, 8) else PAPER}" stroke="#8a6436" stroke-width="2"/>', text(x, y+7, v, 20)]
    b += [text(209, 137, '?', 40, RED)]
    save('play-still.svg', 418, 250, b, 'A round table with the numbers 1 to 10 in a mixed order. Three neighbours are yellow, and a question mark stands in the middle')
