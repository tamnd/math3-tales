"""The pictures of P1 3.5: one pat on three slices, three boards at the gate, the density of the mail boat, and the play."""
from kit import BLUE, INK, RED, WOOD, arrow, line, person, save, text
from sums import thick

BUTTER, BREAD, CRUST, WALL, GREY = '#f5cf5b', '#ead2a4', '#a9773c', '#e6d8bd', '#8b8f98'
MASTER = ('sorrel', dict(coat='#2b3a4a', hair='#9a9a9a'))


def slice_(x, y, w, h=34):
    """A slice of bread seen from the side; (x, y) is the left end of its upper edge."""
    holes = ''.join(f'<ellipse cx="{x+u:.0f}" cy="{y+v}" rx="4" ry="2.6" fill="#d6b67c"/>' for u, v in ((q, 12 + 9 * (i % 2)) for i, q in enumerate(range(16, int(w) - 8, 24))))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{BREAD}" stroke="{CRUST}" stroke-width="3"/>{holes}'


def block(x, y, w, h):
    return f'<rect x="{x}" y="{y-h:.1f}" width="{w}" height="{h:.1f}" fill="{BUTTER}" stroke="{INK}" stroke-width="1.8"/>'


def bump(x, y, w, high):
    """Butter with the shape of the density of the mail boat."""
    pts = [(x + w * k / 60, y - high * float(thick((k - 30) / 60)) / 1.5) for k in range(61)]
    return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)


def knife(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-6 -10 V-58 H5 V0 Z" fill="#dfe3e6" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><rect x="-7" y="-92" width="13" height="36" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/></g>'


if __name__ == '__main__':
    # ---- 1: one pat on three slices; every pat has the area 5400
    b = [f'<rect width="720" height="440" fill="{WALL}"/>', '<rect y="396" width="720" height="44" fill="#b9a57d"/>', line(0, 396, 720, 396, INK, 2)]
    b += [slice_(170, 90, 450), block(170, 90, 450, 12), slice_(170, 224, 72), block(170, 224, 72, 75), slice_(170, 346, 300)]
    b += [f'<path d="{bump(170, 346, 300, 27)} Z" fill="{BUTTER}" stroke="{INK}" stroke-width="1.8"/>']
    b += [*(block(56, y, 60, 60) for y in (112, 246, 372)), *(arrow(128, y, 158, y, INK, 2.6, 8) for y in (84, 218, 344))]
    b += [knife(320, 322, .72), knife(454, 338, .72)]
    b += [f'<path d="M{x} {y0} V{y1}" stroke="{RED}" stroke-width="3"/><path d="M{x-6} {y0} h12 M{x-6} {y1} h12" stroke="{RED}" stroke-width="3"/>' for x, y0, y1 in ((640, 78, 90), (262, 149, 224))]
    b += [person('oliver', 660, 424, 1.05, -1, 50), person('alice', 556, 424, 1.05, -1, 30)]
    save('5-butter.svg', 720, 440, b, 'Three slices of bread with the same amount of butter: on the long slice it lies thin, on the short one it stands high, and on the third one it is thick in the middle and thin at the ends, where two knives prick into it')

    # ---- 2: the three boards
    b = ['<rect width="720" height="400" fill="#e4ebec"/>', '<rect y="350" width="720" height="50" fill="#b9a57d"/>', line(0, 350, 720, 350, INK, 2)]
    b += [*(f'<rect x="{x}" y="60" width="18" height="290" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>' for x in (20, 350, 682)), *(f'<rect x="10" y="{y}" width="700" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>' for y in (84, 236))]
    for x, big, small in ((130, '1½', '/ h'), (360, '1/40', '/ min'), (590, '36', '/ 24 h')):
        b += [line(x - 40, 92, x - 40, 120, INK, 2), line(x + 40, 92, x + 40, 120, INK, 2), f'<rect x="{x-86}" y="118" width="172" height="96" rx="6" fill="#3f4a44" stroke="{INK}" stroke-width="3"/>', text(x, 168, big, 44, '#fff'), text(x, 201, small, 24, BUTTER)]
    b += [person('oliver', 110, 372, 1.05, 1, 40), person('alice', 200, 372, 1.05, 1, 50), person(MASTER, 520, 372, 1.12, -1, 55), f'<rect x="478" y="204" width="8" height="66" rx="1" transform="rotate(14 482 268)" fill="#d3a93f" stroke="{INK}" stroke-width="1.4"/>']
    save('5-boards.svg', 720, 400, b, 'Three boards hang at the gate of the harbour: one and a half per hour, one fortieth per minute, thirty-six per day; the harbour master holds up her ruler')

    # ---- 3: the density
    def X(x): return 380 + 460 * x
    def Y(v): return 330 - 170 * v
    curve = 'M' + ' L'.join(f'{X(k/80):.1f} {Y(float(thick(k/80))):.1f}' for k in range(-40, 41))
    strip = f'M{X(-.1)} {Y(0)} ' + ' '.join(f'L{X(k/80):.1f} {Y(float(thick(k/80))):.1f}' for k in range(-8, 9)) + f' L{X(.1)} {Y(0)} Z'
    b = ['<rect width="720" height="400" fill="#faf8f3"/>', f'<path d="{curve} Z" fill="{BUTTER}" opacity=".45"/>', f'<path d="{strip}" fill="{BUTTER}" stroke="{INK}" stroke-width="1.6"/>']
    b += [arrow(70, 330, 700, 330, INK, 2, 9), arrow(100, 350, 100, 40, INK, 2, 9), text(124, 52, 'f(x)', 20, INK, 'start', ' font-style="italic"'), text(694, 356, 'x', 20, INK, extra=' font-style="italic"')]
    b += [line(94, Y(v), 106, Y(v), INK, 2) + text(86, Y(v) + 6, s, 18, INK, 'end') for v, s in ((.5, '½'), (1, '1'), (1.5, '1½'))]
    b += [line(106, Y(1.5), X(0), Y(1.5), BLUE, 1.6, ' stroke-dasharray="5 5"'), line(74, 330, X(-.5), 330, RED, 4.5), f'<path d="{curve}" fill="none" stroke="{RED}" stroke-width="4.5"/>', line(X(.5), 330, 686, 330, RED, 4.5)]
    b += [line(X(v), 324, X(v), 336, INK, 2) + text(X(v), 356, s, 18, INK) + text(X(v), 380, c, 15, GREY) for v, s, c in ((-.5, '−½', '3.40'), (0, '0', '4.10'), (.5, '½', '4.40'))]
    b += [f'<circle cx="{X(0)}" cy="{Y(1.5)}" r="6" fill="{RED}"/>', arrow(X(-.1), 306, X(.1), 306, INK, 2, 7), arrow(X(.1), 306, X(-.1), 306, INK, 2, 7), text(X(0), 296, '12 min', 16, INK)]
    save('5-density.svg', 720, 400, b, 'The density of the mail boat: nought until half an hour early, a hill with the height one and a half at ten past four, nought again from half an hour late; a narrow strip of twelve minutes around ten past four is darker')

    # ---- the play
    b = ['<rect width="640" height="260" fill="#faf8f3"/>', slice_(70, 190, 200), block(70, 190, 200, 100), slice_(400, 190, 100)]
    b += [f'<rect x="400" y="40" width="100" height="150" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>', text(450, 130, '?', 40, RED), text(170, 250, '1 h', 20, INK), text(450, 250, '½ h', 20, INK), arrow(292, 140, 376, 140, INK, 3, 10), knife(566, 190, 1.2)]
    save('play-still.svg', 640, 260, b, 'A slice of one hour with a pat of butter on it, and a slice of half an hour that waits for its pat')
