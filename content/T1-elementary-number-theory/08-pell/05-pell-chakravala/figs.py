"""The pictures of T1 8.5: the wheel in the barn, the cross that shrinks, the settings that fit, and the ring of misses."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, RED, person, save, text

BOLD, BARN, PALE = 'font-weight="700"', '#a9764a', '#e3c188'


def middle(x, y, s=1.0, look=1, arm=-40):
    """The middle cousin: a brick red shirt and dark hair."""
    return person(('nell', dict(coat='#a4553f', hair='#3a2c26')), x, y, s, look, arm).replace('#f3ecd9', '#a4553f')


def box(x, y, w, h, s, size=34, fill='#fff', c=INK, sw=2.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'+text(x+w/2, y+h/2+size*.34, s, size, c, 'middle', BOLD)


def arrow(x1, y1, x2, y2, c=BLUE):
    n = ((x2-x1)**2+(y2-y1)**2)**.5; u, v = (x2-x1)/n, (y2-y1)/n; p, q = x2-13*u, y2-13*v
    return f'<path d="M{x1} {y1} L{p:.1f} {q:.1f}" stroke="{c}" stroke-width="3.4"/><path d="M{x2} {y2} L{p-8*v:.1f} {q+8*u:.1f} L{p+8*v:.1f} {q-8*u:.1f} Z" fill="{c}"/>'


if __name__ == '__main__':
    # ---- 1: the wheel
    b = ['<rect width="760" height="430" fill="#6b4a30"/><rect y="372" width="760" height="58" fill="#54391f"/>']+[f'<path d="M{u} 0 V372" stroke="#5a3d26" stroke-width="2"/>' for u in range(30, 760, 54)]
    b += [f'<rect y="24" width="760" height="24" fill="{BARN}" stroke="{INK}" stroke-width="2"/>', '<circle cx="380" cy="214" r="260" fill="#f2c14e" opacity=".13"/>']
    cx, cy, R = 380, 214, 142
    b += [f'<path d="M{cx-70} 384 L{cx} {cy} L{cx+70} 384" fill="none" stroke="{BARN}" stroke-width="16" stroke-linejoin="round"/>']
    b += [f'<rect x="-9" y="{-R-13}" width="18" height="24" rx="3" fill="{PALE}" stroke="{INK}" stroke-width="1.8" transform="translate({cx} {cy}) rotate({15*i})"/>' for i in range(24)]
    b += [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{PALE}" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{R-24}" fill="#cfa466" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M0 0 V{-R+24}" stroke="{PALE}" stroke-width="13" transform="translate({cx} {cy}) rotate({60*i+30})"/>' for i in range(6)]
    b += [f'<rect x="{cx-118}" y="{cy-36}" width="236" height="72" rx="8" fill="{BARN}" stroke="{INK}" stroke-width="2.6"/>']
    b += [box(cx-108+74*i, cy-26, 66, 52, s, 34) for i, s in enumerate(('39', '5', '−4'))]
    b += [f'<path d="M{cx-150} {cy} H{cx-178} V{cy+70} H{cx-214}" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><path d="M{cx-150} {cy} H{cx-178} V{cy+70} H{cx-214}" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linejoin="round"/>']
    dx, dy = 622, 170
    b += [f'<path d="M{cx+R} {cy} L{dx} {dy}" stroke="{BARN}" stroke-width="12"/><circle cx="{dx}" cy="{dy}" r="70" fill="#f8f3e4" stroke="{INK}" stroke-width="3"/>']
    P = lambda n, r: (dx+r*sin(2*pi*n/20), dy-r*cos(2*pi*n/20))
    b += [f'<circle cx="{P(n, 62)[0]:.1f}" cy="{P(n, 62)[1]:.1f}" r="2" fill="{INK}"/>' for n in range(20)]+[text(P(n, 47)[0], P(n, 47)[1]+7, n, 20, INK, 'middle', BOLD) for n in (1, 4, 7, 10, 13, 16, 19)]
    b += [f'<path d="M{dx} {dy} L{P(7, 34)[0]:.1f} {P(7, 34)[1]:.1f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="{dx}" cy="{dy}" r="7" fill="{RED}"/>']
    b += [middle(112, 408, 1.24, 1, 8), person('oliver', 706, 410, 1.14, -1, 44), person('alice', 578, 410, 1.14, -1, 60)]
    save('1-wheel.svg', 760, 430, b, 'A large wooden wheel in a dark barn; in its three windows stand 39, 5 and minus 4; the middle cousin holds the crank on the left, on the right a dial with a red hand at 7, and Alice and Oliver in front of it')

    # ---- 2: the cross that shrinks
    b = [box(24, 40, 70, 56, 8), box(100, 40, 70, 56, 1), box(186, 40, 70, 56, '+3', 30, '#f8efd9'), box(24, 116, 70, 56, 7), box(100, 116, 70, 56, 1), box(186, 116, 70, 56, '−12', 28, '#f8efd9')]
    b += [f'<path d="M80 86 L114 126 M114 86 L80 126" stroke="{BLUE}" stroke-width="3.4"/>', arrow(266, 106, 306, 106)]
    b += [box(316, 78, 82, 56, 117), box(404, 78, 66, 56, 15), box(484, 78, 76, 56, '−36', 28, '#f8efd9')]
    b += [arrow(357, 142, 357, 208), arrow(437, 142, 437, 208), arrow(522, 142, 522, 208), text(341, 184, ': 3', 26, BLUE, 'end', BOLD), text(421, 184, ': 3', 26, BLUE, 'end', BOLD), text(540, 184, ': 9', 26, RED, 'start', BOLD)]
    b += [box(316, 216, 82, 56, 39), box(404, 216, 66, 56, 5), box(484, 216, 76, 56, '−4', 30, '#f4d9a8', RED)]
    x, y, u = 600, 78, 40
    b += [f'<rect x="{x+u*i}" y="{y+u*j}" width="{u}" height="{u}" fill="{"#dbe7fb" if (i, j) == (0, 0) else "#fff"}" stroke="{INK}" stroke-width="2"/>' for i in range(3) for j in range(3)]
    b += [text(x+60, y-14, 117, 26, INK, 'middle', BOLD), text(x+20, y+28, 39, 24, INK, 'middle', BOLD)]
    save('2-shrink.svg', 760, 292, b, 'The pairs 8 and 1 and 7 and 1 are crossed and give 117 and 15 with the miss minus 36; divided by 3, 3 and 9 this is 39, 5 and minus 4; beside it a square of side 117 cut into nine squares of side 39')

    # ---- 3: which settings fit
    X = lambda n: 44+52*n
    b = [f'<path d="M60 150 H746" stroke="{INK}" stroke-width="3"/>']
    r = 61**.5
    b += [f'<path d="M{X(r):.1f} 34 V206" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 5"/>', text(X(r)-10, 34, '√61', 30, BLUE, 'end', BOLD)]
    for n in range(1, 14):
        fit = (39+5*n) % 4 == 0
        b += [f'<circle cx="{X(n)}" cy="150" r="{15 if fit else 9}" fill="{GOLD if fit else "#fff"}" stroke="{INK}" stroke-width="2.6"/>', text(X(n), 196, n, 28 if fit else 22, INK, 'middle', BOLD if fit else '')]
    b += [f'<path d="M{X(8)-11} 139 l22 22 m0 -22 l-22 22" stroke="{RED}" stroke-width="5"/>', f'<path d="M{X(9)} 126 V98" stroke="{INK}" stroke-width="2.6"/>', text(X(9), 88, '84 = 4 · 21', 27, INK, 'start', BOLD)]
    b += [text(X(5), 118, 64, 24, INK, 'middle', BOLD), text(X(1), 118, 44, 24, INK, 'middle', BOLD), text(X(13), 118, 104, 24, INK, 'middle', BOLD)]
    save('3-fit.svg', 760, 220, b, 'The settings 1 to 13 on a line; 1, 5, 9 and 13 are large gold dots that fit; the 8, nearest to the root of 61, has a red cross; over the 9 stands 84 = 4 times 21')

    # ---- 4: the ring of misses
    K, H = [1, 3, -4, -5, 5, 4, -3, -1, -3, 4, 5, -5, -4, 3], [8, 7, 9, 6, 9, 7, 8, 8, 7, 9, 6, 9, 7, 8]
    cx, cy, R = 380, 226, 172
    Q = lambda t, r: (cx+r*sin(2*pi*t/14), cy-r*cos(2*pi*t/14))
    b = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3"/><path d="M{cx} {cy-R} V{cy+R}" stroke="#b9b09a" stroke-width="2.4" stroke-dasharray="8 7"/>']
    for i, k in enumerate(K):
        x, y = Q(i, R); one = abs(k) == 1
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{31 if one else 26}" fill="{GOLD if k == 1 else "#f8efd9" if k > 0 else "#fff"}" stroke="{RED if one else INK}" stroke-width="{4 if one else 2.4}"/>', text(x, y+10, str(k).replace('-', '−'), 30, INK, 'middle', BOLD)]
        x, y = Q(i+.5, 112)
        b += [text(x, y+9, H[i], 27, BLUE, 'middle', BOLD)]
    b += [f'<path d="M{cx+44} {cy-R-32} Q{cx+92} {cy-R-28} {cx+118} {cy-R-2}" fill="none" stroke="{BLUE}" stroke-width="3.4"/><path d="M{cx+126} {cy-R+8} l-17 -7 l12 -10 Z" fill="{BLUE}"/>']
    save('4-ring.svg', 760, 444, b, 'Fourteen misses in a ring: 1 at the top, minus 1 at the bottom, and the same numbers 3, minus 4, minus 5, 5, 4, minus 3 down on both sides; inside stand the settings 8, 7, 9, 6, 9, 7, 8 on each side')

    # ---- the still picture of the play
    b = [box(20, 26, 110, 56, 39), box(140, 26, 90, 56, 5), box(240, 26, 100, 56, '−4', 34, '#f8efd9')]
    b += [f'<path d="M20 140 H340" stroke="{INK}" stroke-width="2.6"/>']+[f'<path d="M{20+32*n} 133 V147" stroke="{INK}" stroke-width="2"/>'+text(20+32*n, 172, n, 20, INK, 'middle', BOLD) for n in range(1, 11)]
    b += [f'<path d="M{20+32*9} 134 l-12 -24 h24 Z" fill="{BLUE}"/>']
    save('play-still.svg', 360, 196, b, 'Three windows with 39, 5 and minus 4, and a line of settings with a hand at 9')
