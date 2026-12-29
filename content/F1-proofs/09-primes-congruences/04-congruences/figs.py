"""The pictures of F1 9.4: the ring of nine, three answers and three clocks, steps of four on two clocks, the still of the play."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text


def at(x, y, r, k, n, f=1.0): return x+r*sin(2*pi*k/n), y-f*r*cos(2*pi*k/n)


def clock(x, y, r, n, hand=None, c=GOLD, size=None, on=()):
    """A clock with n hours at (x, y). The hand stands at one hour, and the hours in `on` are marked."""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="{r-4}" fill="none" stroke="{c}" stroke-width="3"/>'
    for k in range(n):
        a, b = at(x, y, r*.72, k, n); s = size or r*.3
        if k in on: g += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{s*.72:.1f}" fill="{GOLD}" fill-opacity=".5"/>'
        g += text(round(a, 1), round(b+s*.33, 1), str(k), round(s), INK)
    if hand is not None:
        a, b = at(x, y, r*.46, hand, n); g += line(x, y, round(a, 1), round(b, 1), INK, max(2.4, r/16))
    return g+f'<circle cx="{x}" cy="{y}" r="{max(3, r/14):.1f}" fill="{INK}"/>'


def cross(x, y, s=11): return f'<path d="M{x-s} {y-s} l{2*s} {2*s} M{x+s} {y-s} l{-2*s} {2*s}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'


def tick(x, y): return f'<path d="M{x-11} {y+1} l8 9 l15 -20" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'


def chord(x, y, r, a, b, n, c):
    """An arrow inside the clock from hour a to hour b."""
    p, q = at(x, y, r, a, n), at(x, y, r, b, n)
    return arrow(*(round(v, 1) for v in (p[0]+(q[0]-p[0])*.08, p[1]+(q[1]-p[1])*.08, p[0]+(q[0]-p[0])*.93, p[1]+(q[1]-p[1])*.93)), c, 2.4)


if __name__ == '__main__':
    # ---- 1: the ring on the floor
    b = ['<rect width="760" height="430" fill="#e9e2d2"/><rect y="118" width="760" height="312" fill="#c9bda6"/>']
    b += [line(380+(i-6)*66, 118, 380+(i-6)*150, 430, '#b5a78c', 1.2) for i in range(13)]+[line(0, y, 760, y, '#b5a78c', 1.2) for y in (150, 196, 258, 340)]
    b += [clock(650, 62, 46, 7, 3)]
    cx, cy, R, f = 330, 272, 200, .6
    b += [f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{R*f}" fill="none" stroke="{PAPER}" stroke-width="7"/>']
    for k in range(9):
        a, q = at(cx, cy, R*1.17, k, 9, f); m = at(cx, cy, R*.95, k, 9, f); o = at(cx, cy, R*1.05, k, 9, f)
        b += [line(*(round(v, 1) for v in (*m, *o)), PAPER, 6), text(round(a, 1), round(q+10, 1), str(k), 30, INK)]
    pts = [at(cx, cy, R*(.84-.012*i), i/4, 9, f) for i in range(41)]
    b += ['<path d="M'+' L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p in pts)+f'" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>', f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="8" fill="{BLUE}"/>', text(330, 268, '10', 40, BLUE), text(330, 304, '9 + 1', 24, BLUE)]
    b += [person('oliver', 452, 200, .98, -1, 40), person('alice', 640, 330, 1.1, -1), cat(80, 404, 1.0, 1), text(610, 392, '1  ·  10  ·  100  ·  1000', 22, BLUE)]
    save('1-ring.svg', 760, 430, b, 'On the tiles of a hall there is a chalk ring with nine strokes from 0 to 8. A blue line goes once round from the 0 and one step on to the 1. Oliver stands there. Under it stand 1, 10, 100 and 1000. A clock with seven hours hangs on the wall')

    # ---- 2: three witnesses
    b = [f'<rect width="760" height="440" fill="{PAPER}"/>']
    ans = ((3255076, 330), (3525006, 480), (3255006, 630))
    b += [text(120, 46, '4738 · 687', 27, INK)]+[f'<rect x="{x-68}" y="16" width="136" height="44" rx="4" fill="#f4ecd8" stroke="{INK}" stroke-width="2"/>'+text(x, 47, f'{v:,}'.replace(',', ' '), 24, INK) for v, x in ans]
    for i, (n, h, c) in enumerate(((10, 6, BLUE), (9, 3, GREEN), (7, 6, GOLD))):
        y = 134+i*122
        b += [clock(160, y, 54, n, h, c, 15 if n > 7 else 17), text(66, y+12, str(h), 36, c)]
        b += [line(236, y+61, 720, y+61, '#d8cdb6', 1.4)] if i < 2 else []
        for v, x in ans: b += [text(x-26, y+11, str(v % n), 32, INK), tick(x+22, y) if v % n == h else cross(x+22, y)]
    save('2-witness.svg', 760, 440, b, 'A table. At the top stand the answers 3255076, 3525006 and 3255006. The clock with ten hours wants a 6 and has nothing against any of them. The clock with nine hours wants a 3 and crosses out the first. The clock with seven hours wants a 6 and crosses out the second')

    # ---- 3: steps of four
    b = [f'<rect width="760" height="420" fill="{PAPER}"/>']
    for x, n, c in ((196, 10, RED), (564, 7, BLUE)):
        on = {4*k % n for k in range(n)}
        b += [clock(x, 200, 172, n, None, GOLD, 32, on)]+[chord(x, 200, 97, 4*k % n, 4*(k+1) % n, n, c) for k in range(5 if n == 10 else 7)]
    b += [text(196, 406, '4 · 3   =   12,   4 · 8   =   32', 23, RED), text(564, 406, '4   1   5   2   6   3   0', 25, BLUE)]
    save('3-fours.svg', 760, 420, b, 'On the left a clock with ten hours. Arrows in steps of four join only 0, 4, 8, 2 and 6. On the right a clock with seven hours. Arrows in steps of four come to all the seven hours')

    # ---- the still of the play
    b = ['<rect width="420" height="236" fill="#e9e2d2"/>', text(210, 34, '23 · 46', 25, INK)]
    b += [clock(60+i*100, 98, 42, n, 1058 % n if i == 1 else None, (GOLD, GREEN, BLUE, RED)[i], 11 if n > 9 else 13) for i, n in enumerate((7, 9, 10, 11))]
    for i, v in enumerate((1058, 1085, 1168)):
        b += [f'<rect x="{26+i*128}" y="164" width="112" height="48" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(82+i*128, 197, f'{v:,}'.replace(',', ' '), 25, INK)]
    b += [cross(338, 188, 17), f'<rect x="20" y="222" width="380" height="7" rx="3" fill="{WOOD}"/>']
    save('play-still.svg', 420, 236, b, 'The bill 23 times 46, four clocks with 7, 9, 10 and 11 hours, and the answers 1058, 1085 and 1168. The clock with nine hours has crossed out 1168')
