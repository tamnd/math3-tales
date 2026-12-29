"""The pictures of P1 3.7: a height on the wall, twenty Sundays, the ferry in the evening, the stairs of twenty ships, and the play."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text
from sums import BACK, MARKS, clock, home, rope, ship

GREY, LAMP, WALL, FOG = '#8b8f98', '#f5cf5b', '#e6d8bd', '#d9dbe0'
PEGS = [0, 30, 60, 90, 120, 150, 180]


def ferryman(x, y, s=1.0, look=1, arm=None):
    """Broad, with a brown beard and a yellow oilskin hat."""
    return person(('boris', dict(h=146, coat='#56685f', hair='#7a5230')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -136 C-18 -158 14 -160 16 -137 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>'
        f'<path d="M-27 -128 C-20 -139 14 -141 25 -134 C16 -133 -12 -133 -27 -128 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g>')


def lid(x, y, r, turn, marks=20):
    """The lid of a herring tin with a needle that turns; turn is 0 to 100."""
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfd4d8" stroke="{INK}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="{r*.8:.1f}" fill="#e6e9eb" stroke="{GREY}" stroke-width="1.4"/>'
    b += ''.join(f'<path d="M{x} {y-r} v{r*.13:.1f}" stroke="{INK}" stroke-width="1.6" transform="rotate({360*k/marks} {x} {y})"/>' for k in range(marks))
    return b + f'<g transform="rotate({3.6*turn} {x} {y})"><path d="M{x-3} {y+r*.4:.1f} L{x} {y-r*.86:.1f} L{x+3} {y+r*.4:.1f} Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g><circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>'


def cord(points, c='#a9773c'):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"/>'


def disc(x, y, full):
    return f'<circle cx="{x}" cy="{y}" r="8" fill="{LAMP if full else PAPER}" stroke="{INK}" stroke-width="2.4"/>'


def fog(x, y, w, h, c=FOG, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{c}" opacity="{o}"/>' for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


def lit(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-17" r="34" fill="{LAMP}" opacity=".35"/><circle cx="0" cy="-17" r="22" fill="{LAMP}" opacity=".5"/><path d="M-9 0 L-11 -26 H11 L9 0 Z" fill="#fff3b8" stroke="{INK}" stroke-width="2"/><path d="M-13 -26 L0 -37 L13 -26 Z M-12 0 H12" fill="{INK}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/></g>'


if __name__ == '__main__':
    # ---- 1: the wall
    def X(m): return 190 + 80 * m / 30
    def Y(p): return 292 - 230 * float(p)
    b = [f'<rect width="720" height="470" fill="{WALL}"/>', *(line(0, y, 720, y, '#cdbb97', 1.4) for y in range(38, 440, 38)), '<rect y="440" width="720" height="30" fill="#b9a57d"/>']
    b += [f'<path d="M112 {Y(k/100):.1f} h{14 if k % 25 == 0 else 9 if k % 5 == 0 else 5}" stroke="#fff" stroke-width="{2.4 if k % 25 == 0 else 1.2}"/>' for k in range(0, 101)] + [text(102, Y(k/100) + 6, k, 17, INK, 'end') for k in (25, 50, 75, 100)]
    b += [f'<rect x="126" y="{Y(.25)}" width="{X(0)-126}" height="{Y(0)-Y(.25)}" fill="{SOFT}" opacity=".8"/>', cord([(126, Y(0)), (X(0), Y(0)), (X(0), Y(.25)), (X(180), Y(1)), (712, Y(1))])]
    b += [line(X(m), Y(0) + 3, X(m), Y(0) + 9, INK, 2) + text(X(m), Y(0) + 28, clock(m / 60), 16, INK) for m in PEGS]
    b += [disc(X(0), Y(.25), True), disc(X(0), Y(0), False)]
    b += [arrow(128, Y(.7), X(108) - 7, Y(.7), RED, 3.2, 10), arrow(X(108), Y(.7) + 8, X(108), Y(0) - 3, RED, 3.2, 10), text(X(108) + 4, Y(0) + 48, '5.58', 19, RED, extra=' font-weight="700"')]
    b += [arrow(128, Y(p), X(0) - 7, Y(p), BLUE, 2.6, 9) for p in (.19, .13, .05)]
    b += [lid(52, 388, 42, 70), person('oliver', 134, 458, .92, -1, 20), person('alice', 270, 458, .92, 1, 60), ferryman(420, 462, .8, -1), cat(560, 456, .8, look=-1)]
    save('7-wall.svg', 720, 470, b, 'A needle on the lid of a tin points at seventy; on the wall a red arrow goes to the right at the height seventy, meets the rope and falls down to 5.58; three blue arrows at low heights all meet the piece of the rope that goes straight up at 4.10')

    # ---- 2: twenty Sundays
    def U(t): return 70 + 104 * float(t)
    b = ['<rect width="720" height="440" fill="#faf8f3"/>', f'<rect x="{U(BACK)}" y="18" width="{706-U(BACK):.1f}" height="376" fill="#f1ddd3"/>']
    for i, (p, q) in enumerate(MARKS):
        y = 30 + 18.6 * i
        s, one, two = ship(p), home(p, q, 2), home(p, q, 4)
        bad = one > BACK
        b += [text(46, y + 5, i + 1, 14, RED if bad else INK, 'end'), line(U(s), y, U(one), y, GREY, 1.6), f'<rect x="{U(s)-3:.1f}" y="{y-6:.1f}" width="6" height="12" fill="{INK}"/>']
        b += [f'<circle cx="{U(one):.1f}" cy="{y:.1f}" r="7.4" fill="{PAPER}" stroke="{RED if bad else INK}" stroke-width="{3 if bad else 2}"/>', f'<circle cx="{U(two):.1f}" cy="{y:.1f}" r="4.2" fill="{BLUE}"/>']
    b += [line(U(BACK), 18, U(BACK), 402, RED, 3.4), line(60, 402, 706, 402, INK, 2), *(line(U(t), 402, U(t), 408, INK, 2) + text(U(t), 426, clock(t), 16, INK) for t in range(0, 6) if t != 5), text(U(BACK), 426, '9.00', 17, RED, extra=' font-weight="700"')]
    save('7-evenings.svg', 720, 440, b, 'Twenty lines, one for each rehearsed Sunday: a black mark for the ship, a ring for the last way home without the barge, a blue dot for the way home with the barge; three rings lie to the right of the red line at nine, and no blue dot does')

    # ---- 3: the ferry in the evening
    b = ['<rect width="720" height="400" fill="#5c6a78"/>', '<rect y="290" width="720" height="110" fill="#46545f"/>', fog(-30, 20, 780, 210, '#8f99a0', .5), fog(60, 120, 480, 190, '#e8cf7f', .28)]
    b += [f'<path d="M60 286 H410 L388 344 H82 Z" fill="#6f7f74" stroke="{INK}" stroke-width="2.6"/><path d="M60 286 H410" stroke="{INK}" stroke-width="5"/>', *(line(x, 286, x, 128, INK, 5) for x in (78, 392)), f'<path d="M56 130 Q235 84 414 130 Z" fill="{SOFT}" stroke="{INK}" stroke-width="2.4"/>']
    b += [ferryman(108, 286, .98, -1, 20), lit(154, 284, 1.25), person('oliver', 194, 285, .84, -1), person('alice', 230, 285, .84, 1)]
    b += [person(('boris', dict(h=134, coat='#e9e6de', hair='#8a5a2b')), 272, 285, .86, 1), f'<path d="M258 176 C246 162 260 154 268 160 C274 150 290 156 286 166 C294 170 288 176 285 177 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', person(('clara', dict(coat='#4f7f9a', hair='#a8492e')), 322, 285, .9, 1), person(('edmund', dict(coat='#55753a')), 370, 285, .86, -1), lit(298, 284, .7), lit(346, 284, .7)]
    b += [f'<path d="M410 292 Q440 318 472 306" fill="none" stroke="{GOLD}" stroke-width="3.4"/>', f'<path d="M468 304 H704 L690 348 H484 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.6"/><path d="M468 304 H704" stroke="{INK}" stroke-width="5"/>', cat(588, 302, .8, look=-1)]
    b += [f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="{c}" stroke-width="2.2"/>' for x, y, c in ((150, 364, LAMP), (230, 380, LAMP), (320, 362, LAMP), (40, 384, '#8f99a0'), (520, 376, '#8f99a0'), (640, 366, '#8f99a0'))]
    b += [fog(420, 340, 340, 80, '#8f99a0', .35)]
    save('7-lamps.svg', 720, 400, b, 'The ferry in the evening fog with three lamps burning; the ferryman steers, and behind on a rope the wide barge carries only the cat')

    # ---- 4: the stairs of twenty ships
    def P(t): return 150 + 150 * float(t)
    def Q(p): return 320 - 260 * float(p)
    xs = sorted(ship(p) for p, _ in MARKS)
    path, n = f'M{P(-.45)} {Q(0)} H{P(0)}', 0
    for x in sorted(set(xs)):
        n = sum(v <= x for v in xs)
        path += f' H{P(x):.1f} V{Q(n/20):.1f}'
    b = ['<rect width="720" height="390" fill="#faf8f3"/>', arrow(60, 320, 706, 320, INK, 2, 9), arrow(100, 336, 100, 34, INK, 2, 9)]
    b += [line(94, Q(k/4), 106, Q(k/4), INK, 2) + text(86, Q(k/4) + 6, s, 18, INK, 'end') for k, s in ((1, '¼'), (2, '½'), (3, '¾'), (4, '1'))]
    b += [line(P(t), 314, P(t), 326, INK, 2) + text(P(t), 350, clock(t), 17, INK) for t in range(4)]
    b += [cord([(P(-.45), Q(0)), (P(0), Q(0)), (P(0), Q(.25)), (P(3), Q(1)), (690, Q(1))], '#d9bd92'), f'<path d="{path} H690" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linejoin="round"/>']
    b += [line(P(x), 304, P(x), 319, BLUE, 2.4) for x in set(xs)] + [disc(P(0), Q(rope(0)), True), text(P(0) + 20, 300, '5', 18, BLUE)]
    save('7-stairs.svg', 720, 390, b, 'Blue stairs with twenty steps climb close along the rope from 4.10 to 7.10; at 4.10 they jump by five steps at once')

    # ---- the play
    def V(m): return 260 + 1.75 * m
    def W(p): return 214 - 172 * float(p)
    b = ['<rect width="640" height="270" fill="#faf8f3"/>', lid(96, 134, 72, 55), line(204, 214, 204, 36, INK, 2)]
    b += [cord([(204, W(0)), (V(0), W(0)), (V(0), W(.25)), (V(180), W(1)), (624, W(1))]), disc(V(0), W(.25), True), disc(V(0), W(0), False), arrow(206, W(.55), V(72) - 6, W(.55), RED, 3.2, 10), arrow(V(72), W(.55) + 8, V(72), W(0), RED, 3.2, 10), text(V(72), 242, '?', 28, RED, extra=' font-weight="700"')]
    b += [text(V(0), 240, '4.10', 17, INK), text(V(180), 240, '7.10', 17, INK)]
    save('play-still.svg', 640, 270, b, 'A lid with a needle, and beside it the rope; an arrow goes from the height of the needle to the rope and down to a question mark')
