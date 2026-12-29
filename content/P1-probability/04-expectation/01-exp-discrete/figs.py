"""The pictures of P1 4.1: the board in the office, the rod with eight rings, three fingers under it, and the play."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text
from sums import DAYS, pull

GREY, LAMP, WALL, GREEN = '#8b8f98', '#f5cf5b', '#e3dfe6', '#3f6b57'
BOLD = ' font-weight="700"'


def edmund(x, y, s=1.0, look=1, arm=None):
    """Edmund of the Branch for Perhaps, in his grey coat."""
    return person(('edmund', dict(coat=GREY)), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M0 -82 L12 -82 L15 -19.2 L-4 -19.2 Z" fill="{GREY}"/><path d="M4 -92 V-20" stroke="{INK}" stroke-width="1.4"/>'
        + ''.join(f'<circle cx="8" cy="{v}" r="1.8" fill="{PAPER}"/>' for v in (-82, -66, -50)) + '</g>')


def customer(x, y, s=1.0, look=1, arm=None):
    """The lady with the string bag: small and upright, white hair, a green hat."""
    return person(('clara', dict(h=112, coat=GREEN, hair='#e9e6de')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M0 -62 L12 -62 L15 -16.7 L-5 -16.7 Z" fill="{GREEN}"/><path d="M-15 -103 C-16 -122 13 -123 14 -103 Z" fill="#2f5a3a" stroke="{INK}" stroke-width="1.4"/>'
        f'<path d="M-22 -102 H21" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M-4 -118 q-12 -10 -14 -2 q4 6 14 4" fill="{RED}"/></g>')


def bag(x, y, s=1.0):
    """A string bag that hangs from (x, y)."""
    b = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-4 10 -12 12 -12 24 C-12 44 12 44 12 24 C12 12 4 10 0 0" fill="{PAPER}" stroke="{WOOD}" stroke-width="2"/>'
    return b + ''.join(f'<path d="M{-11+u} 20 L{-3+u} 38 M{11-u} 20 L{3-u} 38" stroke="{WOOD}" stroke-width="1.2"/>' for u in (0, 7)) + '</g>'


def hand(x, y, s=1.0):
    """A finger from below, with its tip at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 8 C-6 -3 6 -3 6 8 V30 H-6 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.8"/><path d="M-13 30 H13 V46 H-13 Z" fill="{SOFT}" stroke="{INK}" stroke-width="1.8"/></g>'


def rod(x0, y, step, values, tilt=0, about=0, marks=16, numbers=True):
    """A rod with the marks 0 to marks and a ring for each value; it is tilted about the mark `about`."""
    X = lambda v: x0 + step * v                          # noqa: E731
    b = f'<g transform="rotate({tilt} {X(about):.1f} {y})"><path d="M{x0-20} {y} H{X(marks)+20}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M{x0-20} {y} H{X(marks)+20}" stroke="{WOOD}" stroke-width="6.4" stroke-linecap="round"/>'
    for v in range(marks + 1):
        b += line(X(v), y - 4, X(v), y + 4, PAPER, 1.8) + (text(X(v), y + 26, v, 16, INK) if numbers and v % 2 == 0 else '')
    for v in set(values):
        for k in range(values.count(v)):
            b += f'<circle cx="{X(v):.1f}" cy="{y-13-19*k}" r="9.5" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="{X(v):.1f}" cy="{y-13-19*k}" r="9.5" fill="none" stroke="{GOLD}" stroke-width="4"/>'
    return b + '</g>'


BOARD = [('There is a tiger', '1'), ('There is no tiger', '1'), ('Umbrella', '2'), ('Brass band', '1½'), ('Turning lamp', '5'), ('Lamp goes out', '3'), ('Town clock', '2'), ('Harbour fee', '½'), ('A letter', '2')]

if __name__ == '__main__':
    # ---- 1: the office; the names of the lines are drawn as strokes, so that both languages can use the picture
    b = [f'<rect width="720" height="440" fill="{WALL}"/>', '<rect y="392" width="720" height="48" fill="#b8a98f"/>', *(line(x, 392, x - 24, 440, '#a3947a', 1.4) for x in range(40, 760, 70))]
    b += [f'<rect x="262" y="26" width="216" height="230" rx="4" fill="#37423d" stroke="{WOOD}" stroke-width="8"/>']
    signs = {2: '<path d="M0 0 C2 -13 26 -13 28 0 Z M14 -1 V8 q0 4 5 3" fill="none" stroke="#fff" stroke-width="2.2"/>', 3: '<path d="M0 0 H16 L28 -8 V6 L16 0 M6 0 v5 M11 0 v5" fill="none" stroke="#fff" stroke-width="2.2"/>',
             4: '<path d="M14 4 L2 -8 M14 4 L26 -8 M14 4 V-11 M9 5 H19" fill="none" stroke="#fff" stroke-width="2.2"/>', 5: '<path d="M8 5 L6 -7 H22 L20 5 Z M5 -7 L14 -13 L23 -7" fill="none" stroke="#fff" stroke-width="2.2"/>',
             6: '<circle cx="14" cy="-3" r="9" fill="none" stroke="#fff" stroke-width="2.2"/><path d="M14 -9 V-3 L19 -1" fill="none" stroke="#fff" stroke-width="2.2"/>', 7: '<path d="M2 0 H26 L21 7 H7 Z M14 0 V-12 L23 -3 H14" fill="none" stroke="#fff" stroke-width="2.2"/>',
             8: '<path d="M2 -10 H26 V5 H2 Z M2 -10 L14 -1 L26 -10" fill="none" stroke="#fff" stroke-width="2.2"/>'}
    for i, (_, price) in enumerate(BOARD):
        y = 56 + 23.4 * i
        paws = ''.join(f'<circle cx="{8+u}" cy="{v}" r="{r}" fill="#fff"/>' for u, v, r in ((6, 0, 5), (-2, -6, 2.3), (3, -9, 2.3), (9, -9, 2.3), (14, -6, 2.3)))
        b += [f'<g transform="translate(284 {y+2:.1f}) scale(.82)">{signs.get(i, paws)}' + ('<path d="M-2 5 L28 -13" stroke="#c2410c" stroke-width="3"/>' if i == 1 else '') + '</g>']
        b += [line(322, y - 2, 322 + (62, 78, 58, 74, 84, 66, 70, 60, 46)[i], y - 2, '#9fb0a6', 3), f'<ellipse cx="440" cy="{y-3:.1f}" rx="22" ry="8" fill="#6d7a72" opacity=".55"/>', text(440, y + 4, price, 18, '#fff', extra=BOLD)]
    # window with the short curtain on its rod
    b += [f'<rect x="548" y="60" width="138" height="150" fill="#cfd4dc" stroke="{INK}" stroke-width="3"/>', line(617, 60, 617, 210, INK, 2.4), line(548, 135, 686, 135, INK, 2.4), f'<path d="M534 48 H700" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M534 48 H700" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>']
    b += [f'<path d="M546 58 Q560 66 566 58 Q578 66 588 58 L584 150 Q566 142 548 152 Z" fill="#8a7a9c" stroke="{INK}" stroke-width="1.8"/>', *(f'<circle cx="{x}" cy="50" r="7" fill="none" stroke="{GOLD}" stroke-width="3.4"/>' for x in (548, 566, 586, 668, 684))]
    # the open door on the left
    b += [f'<rect x="26" y="96" width="110" height="298" fill="#b9bdc6" stroke="{INK}" stroke-width="3"/>', f'<path d="M136 96 L166 116 V392 H136 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>', *(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="16" fill="#d9dbe0"/>' for x, y in ((72, 200), (92, 260), (68, 330)))]
    b += [edmund(374, 356, 1.06, -1, 24)]
    b += [f'<rect x="250" y="306" width="250" height="90" fill="{WOOD}" stroke="{INK}" stroke-width="2.6"/><rect x="240" y="296" width="270" height="13" fill="#c8a272" stroke="{INK}" stroke-width="2.4"/>']
    b += [f'<rect x="{x}" y="{294-5*k}" width="38" height="4.4" fill="{PAPER}" stroke="{INK}" stroke-width=".9"/>' for x in (412, 458) for k in range(7)] + [f'<rect x="254" y="272" width="44" height="24" fill="#6b5b4a" stroke="{INK}" stroke-width="2"/><path d="M268 279 h16" stroke="{GOLD}" stroke-width="3"/>']
    b += [customer(208, 402, 1.06, 1, -40), bag(238, 344, 1), person('alice', 562, 402, 1, -1, 50), person('oliver', 606, 402, 1, -1), person('abel', 680, 402, .98, -1, -20), f'<path d="M634 308 q-9 6 -6 15 q6 8 13 0 q3 -9 -7 -15 l2 -7" fill="#b9c25a" stroke="{INK}" stroke-width="1.6"/>', cat(318, 294, .62, look=-1)]
    save('1-board.svg', 720, 440, b, 'An office with a price board of nine lines; a man in a grey coat stands behind the counter with two equally high piles of paper, a small lady with a green hat and an empty string bag reads the board, and Alice points at it')

    # ---- 2: Alice and the rod
    x0, st, y = 74, 36, 196
    b = [f'<rect width="720" height="430" fill="{WALL}"/>', '<rect y="396" width="720" height="34" fill="#b8a98f"/>', rod(x0, y, st, DAYS)]
    fx = x0 + 3 * st
    b += [f'<path d="M{fx-64} 361 H{fx+30} M{fx-56} 361 V398 M{fx+22} 361 V398" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M{fx-64} 361 H{fx+30} M{fx-56} 361 V398 M{fx+22} 361 V398" stroke="{WOOD}" stroke-width="5.4" stroke-linecap="round"/>', f'<path d="M{fx-4} 268 L{fx} 214" stroke="#d9a41c" stroke-width="11" stroke-linecap="round"/><circle cx="{fx}" cy="209" r="6.6" fill="#f0cba8"/>', person('alice', fx - 22, 358, 1.3, 1), person('oliver', 352, 400, 1.3, -1, 40), edmund(486, 402, 1.3, -1, 0), cat(640, 398, 1, look=-1)]
    b += [arrow(fx, 58, fx, 172, RED, 3, 10), text(fx, 46, '3', 30, RED, extra=BOLD), text(x0 + 16 * st, 160, '16', 18, INK, extra=BOLD)]
    b += [f'<path d="M424 300 h52 v34 h-52 Z M450 300 v34" fill="{GREY}" stroke="{INK}" stroke-width="2"/>']
    save('1-rod.svg', 720, 430, b, 'Alice holds one finger under a rod with marks from 0 to 16; four rings hang at 0, two at 2, one at 4 and one far out at 16, and the rod lies level on the mark 3 where no ring is')

    # ---- 3: three fingers
    b = ['<rect width="720" height="536" fill="#faf8f3"/>']
    for i, (m, tilt) in enumerate(((8, -9), (2, 7), (3, 0))):
        y, left_right = 112 + 170 * i, pull(DAYS, m)
        st, x0 = 27, 150
        b += [rod(x0, y, st, DAYS, tilt, m), hand(x0 + st * m, y + 6, .9), text(x0 + st * m, y + 72, m, 22, RED if m == 3 else INK, extra=BOLD)]
        hot = [BLUE if left_right[0] >= left_right[1] else GREY, BLUE if left_right[1] >= left_right[0] else GREY]
        b += [text(66, y - 6, left_right[0], 30, hot[0], extra=BOLD), arrow(96, y + 14, 36, y + 14, hot[0], 3, 9), text(662, y - 6, left_right[1], 30, hot[1], extra=BOLD), arrow(632, y + 14, 692, y + 14, hot[1], 3, 9)]
        b += [line(20, y + 90, 700, y + 90, SOFT, 1.6)] if i < 2 else []
    save('1-pulls.svg', 720, 536, b, 'The same rod on three fingers: under 8 the pulls are 48 to the left and 8 to the right, under 2 they are 8 and 16, and under 3 they are 14 and 14, and only there it is level')

    # ---- the play
    b = ['<rect width="640" height="270" fill="#faf8f3"/>', rod(64, 150, 32, DAYS, 5, 2), hand(128, 157, 1), text(128, 232, '?', 30, RED, extra=BOLD), arrow(150, 226, 196, 226, RED, 3, 9), arrow(106, 226, 60, 226, RED, 3, 9)]
    save('play-still.svg', 640, 270, b, 'A rod with eight rings lies on a finger and tips to the right; a question mark and two arrows ask where the finger has to go')
