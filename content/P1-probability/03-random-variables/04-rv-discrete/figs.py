"""The pictures of P1 3.4: the wrong pour and the right one, the nine bowls on the jetty, bars and stairs, and the play."""
from kit import BLUE, GREEN, INK, RED, WOOD, arrow, cat, line, person, save, text
from sums import BARS, GAME, STAIRS, F, pour

LAMP, SHELL, WATER = '#f5cf5b', '#5d6b8a', '#b9c9cf'


def bowl(x, y, w=54):
    return f'<path d="M{x-w/2} {y-20} C{x-w/2+4} {y+6} {x+w/2-4} {y+6} {x+w/2} {y-20} Z" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M{x-9} {y} H{x+9}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'


def shell(x, y, s=1.0, c=SHELL):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-9 0 C-9 -9 7 -10 10 -2 C8 5 -7 6 -9 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'


def heap(x, y, n, unit, w=40, c=SHELL):
    """A heap of n shells, drawn as a block whose height is n times unit."""
    return f'<rect x="{x-w/2}" y="{y-n*unit:.1f}" width="{w}" height="{n*unit:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


if __name__ == '__main__':
    # ---- 1: the two ways to pour
    b = ['<rect width="720" height="420" fill="#faf8f3"/>', line(20, 210, 700, 210, '#c9c3b4', 1.6)]
    start = [F(128), F(128)]
    for top, right, c, mark in ((0, False, RED, '✗'), (210, True, GREEN, '✓')):
        base, order = top + 168, ('2', '1') if right else ('1', '2')
        b += [text(38, top + 116, mark, 40, c)]
        for x0, hs in ((130, [*start, F(0)]), (470, pour(start, right_first=right))):
            for k, n in enumerate(hs):
                b += [heap(x0 + 80 * k, base, int(n), .58), text(x0 + 80 * k, base - float(n) * .58 - 8, int(n), 18, INK), bowl(x0 + 80 * k, base + 18), text(x0 + 80 * k, base + 37, k, 15, INK)]
        b += [arrow(338, base - 40, 402, base - 40, INK, 3, 10)]
        for k in (0, 1):
            xa, n = 130 + 80 * k, order[k]
            b += [f'<path d="M{xa+12} {base-108} Q{xa+42} {base-146} {xa+70} {base-112 if k == 0 else base-96}" fill="none" stroke="{c}" stroke-width="3"/><path d="M{xa+70} {(base-112 if k == 0 else base-96)+6} l-9 -11 l13 -1 Z" fill="{c}"/>']
            b += [f'<circle cx="{xa+42}" cy="{base-140}" r="12" fill="#fff" stroke="{c}" stroke-width="2.4"/>', text(xa + 42, base - 134, n, 17, c)]
    save('4-pour.svg', 720, 420, b, 'Two ways to ask Corlod: with the left bowl first the heaps become 64, 96 and 96, which is wrong; with the right bowl first they become 64, 128 and 64')

    # ---- 2: the nine bowls on the jetty
    b = ['<rect width="720" height="400" fill="#e4ebec"/>', f'<rect y="300" width="720" height="100" fill="{WATER}"/>', *(f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((40, 384), (250, 390), (470, 380), (640, 388)))]
    b += [f'<rect x="0" y="296" width="720" height="44" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>', *(line(x, 297, x, 339, '#8d6d45', 1.6) for x in range(60, 720, 60)), *(f'<rect x="{x}" y="340" width="15" height="60" fill="#8d6d45" stroke="{INK}" stroke-width="1.8"/>' for x in (70, 350, 630))]
    for k, n in enumerate(BARS):
        x = 180 + 54 * k
        b += [heap(x, 280, n, 2.4, 32) if k else '', bowl(x, 294, 46), text(x, 326, k, 19, '#fff')]
        if k:
            b += [text(x, 280 - 2.4 * n - 8, n, 18, INK)]
    b += [text(180, 266, '?', 24, RED), person('oliver', 40, 296, 1.05, 1, 10), person('alice', 100, 296, 1.05, 1, 20), cat(660, 296, .95, look=-1), shell(664, 296, 1.1, '#c2410c')]
    save('4-bowls.svg', 720, 400, b, 'Nine bowls on the jetty with 1, 8, 28, 56, 70, 56, 28 and 8 shells for eight to one people; the bowl for nobody is empty, and the cat sits on a shell')

    # ---- 3: bars and stairs
    def X(k): return 116 + 66 * k
    def Y(n): return 470 - .94 * n
    b = ['<rect width="720" height="520" fill="#faf8f3"/>', line(70, 170, 690, 170, INK, 2), line(70, 470, 690, 470, INK, 2)]
    b += [text(28, 60, 'p', 24, INK, extra=' font-style="italic"'), text(28, 260, 'F', 24, INK, extra=' font-style="italic"')]
    for k, n in enumerate(BARS):
        c = RED if k == 3 else SHELL
        b += [heap(X(k), 170, n, 1.8, 30, c), text(X(k), 170 - 1.8 * n - 7, n, 17, c), text(X(k), 190, k, 17, INK), text(X(k), 494, k, 17, INK)]
    lo = [0, *STAIRS]
    b += [line(60, 470, X(0) - 5, 470, BLUE, 4.5)]
    for k, n in enumerate(STAIRS):
        end = X(k + 1) - 5 if k < 8 else 696
        b += [line(X(k), Y(lo[k]), X(k), Y(n), RED if k == 3 else '#b9b3a4', 4 if k == 3 else 1.6, '' if k == 3 else ' stroke-dasharray="4 4"'), line(X(k), Y(n), end, Y(n), BLUE, 4.5)]
        b += [f'<circle cx="{X(k)}" cy="{Y(lo[k]):.1f}" r="4.6" fill="#fff" stroke="{BLUE}" stroke-width="2"/><circle cx="{X(k)}" cy="{Y(n):.1f}" r="5" fill="{BLUE}"/>', text(X(k) - 9, Y(n) - 7, n, 16, INK, 'end')]
    b += [text(X(3) + 10, (Y(37) + Y(93)) / 2 + 22, '56', 18, RED, 'start')]
    save('4-stairs.svg', 720, 520, b, 'Above nine bars with the heights 1, 8, 28, 56, 70, 56, 28, 8, 1; below a staircase with the heights 1, 9, 37, 93, 163, 219, 247, 255, 256; the step at three is 56 high')

    # ---- the play
    h = [F(64)]
    for p, q in GAME[:2]:
        h = pour(h, F(p, q))
    b = ['<rect width="640" height="260" fill="#faf8f3"/>', line(20, 214, 620, 214, INK, 2)]
    for k in range(5):
        n = int(h[k]) if k < len(h) else 0
        x = 90 + 115 * k
        b += [heap(x, 190, n, 3.4, 56) if n else '', bowl(x, 212, 80), text(x, 244, k, 20, INK), text(x, 190 - 3.4 * n - 9, n, 20, INK)]
    b += [arrow(346, 96, 412, 150, GREEN, 3.4, 11), text(398, 104, '¼ ?', 24, GREEN)]
    save('play-still.svg', 640, 260, b, 'Five bowls with 16, 32 and 16 shells; the next person comes one time in four')
