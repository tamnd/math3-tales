"""The pictures of P1 3.3: the rope on the wall of the hut, the washing on it, the exact curve, and the play."""
from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import PEGS, clock, rope

GREY, LAMP, WALL = '#8b8f98', '#f5cf5b', '#e6d8bd'


def ferryman(x, y, s=1.0, look=1, arm=None):
    """Broad, with a brown beard and a yellow oilskin hat."""
    return person(('boris', dict(h=146, coat='#56685f', hair='#7a5230')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -136 C-18 -158 14 -160 16 -137 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>'
        f'<path d="M-27 -128 C-20 -139 14 -141 25 -134 C16 -133 -12 -133 -27 -128 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g>')


def murloda(x, y, s=1.0, look=1):
    """The keeper of the gong: broad and slow, in a violet coat with large pockets, with a lantern."""
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -20 V-3 H-4 M13 -20 V-3 H22" fill="none" stroke="#2b2b30" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-24 -116 C-38 -90 -42 -50 -42 -16 H42 C42 -50 38 -90 24 -116 Z" fill="#5b3a8c" stroke="{INK}" stroke-width="2"/><path d="M2 -114 V-18" stroke="{INK}" stroke-width="1.4"/><path d="M-32 -56 h26 v24 h-26 Z M10 -56 h24 v24 h-24 Z" fill="#6f4ba5" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M-20 -52 v-14 h16 v14" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/><path d="M20 -106 L52 -78" stroke="#5b3a8c" stroke-width="13" stroke-linecap="round"/><circle cx="55" cy="-75" r="6" fill="{SKIN}"/>'
            f'<ellipse cx="2" cy="-134" rx="18" ry="19" fill="{SKIN}"/><path d="M-17 -130 C-22 -162 24 -164 21 -138 C10 -148 -4 -148 -17 -130 Z" fill="#8d8a86"/><circle cx="-13" cy="-150" r="9" fill="#8d8a86"/>'
            f'<circle cx="8" cy="-134" r="1.8" fill="{INK}"/><circle cx="16" cy="-134" r="1.8" fill="{INK}"/><path d="M6 -123 q6 4 11 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/></g>')


def wall(w, h):
    return [f'<rect width="{w}" height="{h}" fill="{WALL}"/>', *(line(0, y, w, y, '#cdbb97', 1.4) for y in range(38, h, 38))]


def X(m): return 130 + 88 * m / 30          # minutes after 4.10
def Y(p): return 262 - 200 * float(p)       # the height on the wall


def knots(skip=()):
    out = []
    for m in PEGS:
        out += [line(X(m), 262, X(m), 268, INK, 2), text(X(m), 288, clock(m), 17, INK)]
        if m not in skip:
            out += [f'<circle cx="{X(m)}" cy="{Y(rope(m/60)):.1f}" r="4.5" fill="{INK}"/>']
    return out


def height():
    return [line(52, 262, 52, 62, INK, 2), *(line(47, Y(k/4), 57, Y(k/4), INK, 2) + text(40, Y(k/4) + 6, s, 17, INK, 'end') for k, s in enumerate(('0', '¼', '½', '¾', '1')))]


def disc(x, y, full):
    return f'<circle cx="{x}" cy="{y}" r="9" fill="{LAMP if full else PAPER}" stroke="{INK}" stroke-width="2.4"/>'


def cord(points, c='#a9773c'):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"/>'


START, END = [(62, 262), (X(0), 262), (X(0), Y(.25))], (704, Y(1))

if __name__ == '__main__':
    # ---- 1: the rope on the wall
    b = [*wall(720, 440), '<rect y="410" width="720" height="30" fill="#b9a57d"/>', *height(), cord([*START, (X(180), Y(1)), END]), *knots(), disc(X(0), Y(.25), True), disc(X(0), 262, False)]
    b += [ferryman(66, 428, .84, 1), person('oliver', 270, 428, .98, 1, 60), person('alice', 470, 428, .98, -1, 30), cat(585, 428, .8)]
    b += [f'<path d="M618 426 c-14 -14 60 -22 58 -4 c-4 14 -62 12 -52 -2 c8 -12 42 -10 40 -2" fill="none" stroke="{INK}" stroke-width="6"/><path d="M618 426 c-14 -14 60 -22 58 -4 c-4 14 -62 12 -52 -2 c8 -12 42 -10 40 -2" fill="none" stroke="#a9773c" stroke-width="3.6"/>']
    save('3-rope.svg', 720, 440, b, 'A rope on the wall of the hut: it lies on the ground, goes straight up to one quarter at 4.10 and climbs over seven nails to the full height at 7.10; the ferryman, Oliver, Alice and the cat look at it')

    # ---- 2: the washing
    x0, x1, y0, y1 = X(60), X(90), Y(.5), Y(rope(1.5))
    b = [*wall(720, 440), '<rect y="410" width="720" height="30" fill="#b9a57d"/>', *height(), cord([*START, (x0, y0)]), cord([(x1, y1), (X(180), Y(1)), END])]
    sag = f'M{x0} {y0} Q{x0+38} {y0+62} {x1} {y1}'
    b += [f'<path d="{sag}" fill="none" stroke="{INK}" stroke-width="7"/><path d="{sag}" fill="none" stroke="#a9773c" stroke-width="4.4"/>', *knots(), disc(X(0), Y(.25), True), disc(X(0), 262, False)]
    shirt = f'<path d="M-9 0 L-23 7 L-19 20 L-12 17 V42 H12 V17 L19 20 L23 7 L9 0 Q0 7 -9 0 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    b += [f'<g transform="translate({x0+22} {y0+22}) rotate(18) scale(.85)">{shirt}</g>', f'<g transform="translate({x0+62} {y0+13}) rotate(-24) scale(.85)">{shirt}</g>']
    b += [text(x0 + 34, y0 - 22, '?', 34, RED, extra=' font-weight="700"')]
    b += [murloda(230, 428, .82, 1), person('alice', 420, 428, .98, -1, 70), person('oliver', 520, 428, .98, -1), cat(610, 428, .8, look=-1)]
    save('3-shirts.svg', 720, 440, b, 'Two wet shirts hang on the rope just after 5.10, and there the rope hangs lower than before; Murloda, Alice and Oliver look at it')

    # ---- 3: the curve
    def U(t): return 180 + 130 * t
    def V(p): return 300 - 230 * float(p)
    b = ['<rect width="720" height="380" fill="#faf8f3"/>', f'<rect x="{U(1)}" y="{V(.75)}" width="{U(2)-U(1)}" height="{300-V(.75)}" fill="{SOFT}"/>']
    b += [arrow(60, 300, 700, 300, INK, 2, 9), arrow(110, 318, 110, 40, INK, 2, 9), text(694, 326, 't', 20, INK, extra=' font-style="italic"'), text(134, 50, 'F(t)', 20, INK, 'start', ' font-style="italic"')]
    b += [line(105, V(k/4), 115, V(k/4), INK, 2) + text(98, V(k/4) + 6, s, 18, INK, 'end') for k, s in ((1, '¼'), (2, '½'), (3, '¾'), (4, '1'))]
    b += [line(U(t), 295, U(t), 305, INK, 2) + text(U(t), 326, str(t), 18, INK) + text(U(t), 350, clock(60 * t), 15, GREY) for t in range(4)]
    b += [line(115, V(p), U(t), V(p), BLUE, 1.6, ' stroke-dasharray="5 5"') for p, t in ((.5, 1), (.75, 2))]
    b += [line(U(t), 300, U(t), V(p), BLUE, 1.6, ' stroke-dasharray="5 5"') for p, t in ((.5, 1), (.75, 2))]
    b += [line(62, 300, U(0) - 7, 300, RED, 4.5), line(U(0), V(.25), U(3), V(1), RED, 4.5), line(U(3), V(1), 690, V(1), RED, 4.5)]
    b += [f'<circle cx="{U(0)}" cy="{V(.25)}" r="7" fill="{RED}" stroke="{RED}" stroke-width="3"/><circle cx="{U(0)}" cy="300" r="7" fill="#fff" stroke="{RED}" stroke-width="3"/>']
    b += [arrow(146, V(.5), 146, V(.75) + 1, BLUE, 3, 8), text(156, V(.625) + 7, '¼', 20, BLUE, 'start')]
    b += [arrow(U(0) + 22, 296, U(0) + 22, V(.25) + 2, GREEN, 3, 8), text(U(0) + 32, V(.125) + 7, '¼', 20, GREEN, 'start')]
    save('3-curve.svg', 720, 380, b, 'The distribution function: nought before 4.10, a jump to one quarter with a full dot above and a hollow dot below, then a straight climb to one after three hours; between one and two hours it climbs by one quarter')

    # ---- the play
    def P(q): return 60 + 34 * q
    def Q(n): return 210 - 10.5 * n
    b = ['<rect width="640" height="270" fill="#faf8f3"/>', f'<rect x="{P(4)}" y="{Q(12)}" width="{P(10)-P(4)}" height="{210-Q(12)}" fill="{SOFT}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>']
    b += [line(20, 210, 610, 210, INK, 2), *(line(P(q), 206, P(q), 214, INK, 1.6) for q in range(13)), *(text(P(q), 238, clock(15 * q), 17, INK) for q in range(0, 13, 4))]
    b += [line(22, 210, P(0) - 6, 210, RED, 4), line(P(0), Q(4), P(12), Q(16), RED, 4), line(P(12), Q(16), 600, Q(16), RED, 4)]
    b += [f'<circle cx="{P(0)}" cy="{Q(4)}" r="6" fill="{RED}"/><circle cx="{P(0)}" cy="210" r="6" fill="#fff" stroke="{RED}" stroke-width="2.6"/>']
    b += [f'<circle cx="{P(q)}" cy="255" r="9" fill="{BLUE}"/>' for q in (4, 10)] + [line(P(4), 255, P(10), 255, BLUE, 3), text(560, 262, '⅜ ?', 24, BLUE)]
    save('play-still.svg', 640, 270, b, 'The curve of the ship with a window that can be moved')
