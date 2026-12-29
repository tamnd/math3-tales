"""The pictures of T1 8.6: the paper with seven signatures, the nuts in three shares, the table of numbers, and the half of the way."""
from kit import BLUE, GOLD, GREEN, INK, RED, person, save, text

BOLD, BARN = 'font-weight="700"', '#a9764a'


def notary(x, y, s=1.0, look=1, arm=20, shade=True):
    """The notary: small, a dark blue dress, a grey knot of hair and a green umbrella."""
    g = person(('clara', dict(h=112, coat='#39475c', hair='#b9b4a8')), 0, 0, 1, 1, arm).replace('#b98a55', '#39475c')
    u = f'<path d="M-14 -66 V-150" stroke="{INK}" stroke-width="3"/><path d="M-62 -142 Q-14 -196 34 -142 Q22 -150 10 -142 Q-2 -150 -14 -142 Q-26 -150 -38 -142 Q-50 -150 -62 -142 Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>' if shade else ''
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{u}{g}</g>'


def eldest(x, y, s=1.0, look=1, arm=-62):
    """The eldest cousin: a hat, a waistcoat and a moustache with wax."""
    return person(('dealer', dict(coat='#55604a', hair='#3d332b')), x, y, s, look, arm)


def middle(x, y, s=1.0, look=1, arm=-40):
    """The middle cousin: a brick red shirt and dark hair."""
    return person(('nell', dict(coat='#a4553f', hair='#3a2c26')), x, y, s, look, arm).replace('#f3ecd9', '#a4553f')


def youngest(x, y, s=1.0, look=1, arm=-62):
    """The youngest cousin: tall and thin, a light green jacket and boots that are too large."""
    g = person(('oliver', dict(h=140, coat='#7f9a4e', hair='#c08a45', legs='#5a5148')), 0, 0, 1, 1, arm).replace('stroke="#fff" stroke-width="3" opacity=".75"', 'stroke="none"')
    g += ''.join(f'<path d="M{d} -26 h13 l1 14 q12 1 13 12 h-27 Z" fill="#4a3a2c" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>' for d in (-14, 1))
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def box(x, y, w, h, s, size=34, fill='#fff', c=INK, sw=2.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'+text(x+w/2, y+h/2+size*.34, s, size, c, 'middle', BOLD)


def arrow(x1, y1, x2, y2, c=BLUE):
    n = ((x2-x1)**2+(y2-y1)**2)**.5; u, v = (x2-x1)/n, (y2-y1)/n; p, q = x2-13*u, y2-13*v
    return f'<path d="M{x1} {y1} L{p:.1f} {q:.1f}" stroke="{c}" stroke-width="3.4"/><path d="M{x2} {y2} L{p-8*v:.1f} {q+8*u:.1f} L{p+8*v:.1f} {q-8*u:.1f} Z" fill="{c}"/>'


if __name__ == '__main__':
    # ---- 1: the paper
    b = ['<rect width="760" height="430" fill="#6b4a30"/><rect y="372" width="760" height="58" fill="#54391f"/>']+[f'<path d="M{u} 0 V372" stroke="#5a3d26" stroke-width="2"/>' for u in range(30, 760, 54)]
    b += [f'<rect y="0" width="760" height="22" fill="{BARN}" stroke="{INK}" stroke-width="2"/>', '<circle cx="352" cy="200" r="250" fill="#f2c14e" opacity=".13"/>']
    b += [f'<rect x="222" y="44" width="262" height="306" rx="4" fill="#fffdf6" stroke="{INK}" stroke-width="2.6"/>']
    b += [text(464, 92, '883 159 525', 32, INK, 'end', BOLD), text(464, 134, '883 159 524', 32, INK, 'end', BOLD), f'<path d="M244 148 H466" stroke="{INK}" stroke-width="2.6"/>', text(464, 186, 1, 34, RED, 'end', BOLD)]
    S = ['M0 0 q8 -16 16 0 t16 0 t16 0 q12 -14 16 0 q-6 12 -12 2', 'M0 4 q10 -22 14 -2 q8 -16 20 0 q14 -10 30 -4', 'M0 0 q6 -18 12 0 q6 -18 12 0 q10 -8 38 2', 'M0 2 h10 q6 -24 12 0 q12 -12 18 0 h22',
         'M0 0 q14 -18 10 2 q14 -14 20 -2 q12 10 30 -6', 'M0 2 q12 -20 22 -2 q10 -10 14 2 q8 -12 24 -4', 'M0 0 a8 8 0 1 1 16 0 a8 8 0 1 1 16 0 a8 8 0 1 1 16 0 h14']
    for i, d in enumerate(S):
        x, y = (246, 224+34*i) if i < 4 else (372, 224+34*(i-4))
        b += [f'<path d="{d}" transform="translate({x} {y}) scale(1.25)" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linecap="round"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b5533c" opacity=".55"/>' for x, y, r in ((384, 246, 5), (420, 266, 4), (446, 248, 3.4), (402, 268, 2.6), (436, 262, 2.4))]
    b += [eldest(168, 410, 1.2, 1, 34), notary(98, 412, 1.02, 1, -60, False), person('alice', 548, 410, 1.14, -1, 40), person('oliver', 620, 410, 1.14, -1, -62), youngest(702, 410, 1.12, -1)]
    save('1-paper.svg', 760, 430, b, 'In the barn the eldest cousin shows a tall sheet of paper with the numbers 883 159 525 and 883 159 524, the difference 1 in red, and seven signatures; the notary, Alice, Oliver and the youngest cousin look at it')

    # ---- 2: nuts shared among three
    nut = lambda x, y, c='#b98652', w=1.6: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9.5" ry="10.5" fill="{c}" stroke="{INK}" stroke-width="{w}"/><path d="M{x-7:.1f} {y-4:.1f} q7 -7 14 0" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    b = []
    for a, x0 in ((2, 40), (3, 196), (4, 372), (5, 566)):
        n = a*a+1; q, r = divmod(n, 3); s = 24
        b += [nut(x0+s*i+12, 140-s*j, '#b98652') for i in range(a) for j in range(a)]+[nut(x0+s*a+18, 140, GOLD, 3)]
        w = 160 if q > 3 else 104; u = w/3
        b += [f'<path d="M{x0+u*k+3:.1f} 262 q{(u-6)/2:.1f} 18 {u-6:.1f} 0" fill="none" stroke="{INK}" stroke-width="2.6"/>' for k in range(3)]
        cols = 2 if q > 3 else 1
        b += [nut(x0+u*(k+.5)+(0 if cols == 1 else 21*(m % 2)-10.5), 256-21*(m//cols)) for k in range(3) for m in range(q)]
        b += [nut(x0+w/2+(24*m-12*(r-1)), 312, '#f4d9a8', 3).replace(f'stroke="{INK}" stroke-width="3"', f'stroke="{RED}" stroke-width="3.4"') for m in range(r)]
    b += ['<path d="M20 162 H740" stroke="#b9b09a" stroke-width="2" stroke-dasharray="7 6"/>']
    save('2-nuts.svg', 760, 338, b, 'Squares of 4, 9, 16 and 25 nuts, each with one more nut in gold; below them the same nuts in three equal shares, and in red what is left: two, one, two, two')

    # ---- 3: the table
    YES, sq = (2, 5, 10, 13, 17, 26, 29, 37, 41), (1, 4, 9, 16, 25, 36)
    b, u, v = [], 98, 62
    for n in range(1, 43):
        x, y = 37+u*((n-1) % 7), 14+v*((n-1)//7); cx, cy = x+u/2, y+v/2
        shut = 4 if n % 4 == 0 else next((p for p in (3, 7, 11, 19, 23, 31) if n % p == 0), 0)
        b += [f'<rect x="{x}" y="{y}" width="{u}" height="{v}" fill="{"#e4dfd2" if n in sq else "#fff"}" stroke="{INK}" stroke-width="1.4"/>']
        if n in YES: b += [f'<circle cx="{cx}" cy="{cy}" r="26" fill="{GOLD}" stroke="{INK}" stroke-width="2.6"/>']
        if n == 34: b += [f'<path d="M{cx} {cy-29} L{cx+34} {cy} L{cx} {cy+29} L{cx-34} {cy} Z" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="7 5"/>']
        b += [text(cx, cy+10, n, 28, '#8d8573' if n in sq else RED if n == 34 else INK, 'middle', BOLD if n in YES or n == 34 else '')]
        if shut and n not in sq: b += [text(x+u-8, y+20, shut, 19, BLUE, 'end', BOLD)]
    save('3-table.svg', 760, 400, b, 'The numbers 1 to 42 in rows of seven; 2, 5, 10, 13, 17, 26, 29, 37 and 41 have gold discs; squares are grey; the others have a small 3, 4, 7, 11, 19, 23 or 31 in the corner, except 34, which stands in a red dashed diamond')

    # ---- 4: the half of the way
    b = []
    for y in (30, 106): b += [box(30, y, 130, 58, '29 718', 32), box(168, y, 104, 58, '3 805', 32), box(280, y, 64, 58, '−1', 32, '#f8efd9')]
    b += [f'<path d="M150 80 L188 114 M188 80 L150 114" stroke="{BLUE}" stroke-width="3.6"/>', arrow(352, 97, 386, 97)]
    b += [text(598, 60, '883 159 524', 29, INK, 'end', BOLD), text(598, 100, '883 159 525', 29, INK, 'end', BOLD), text(406, 100, '+', 30, INK, 'middle', BOLD), f'<path d="M404 116 H596" stroke="{INK}" stroke-width="3"/>']
    b += [box(400, 130, 200, 58, '1 766 319 049', 26, '#f4d9a8'), box(608, 130, 72, 58, '+1', 32, '#f4d9a8', RED)]
    b += [text(612, 60, '= 29 718²', 25, BLUE, 'start', BOLD)]
    b += ['<path d="M30 216 H730" stroke="#b9b09a" stroke-width="2" stroke-dasharray="7 6"/>']
    b += [box(400, 288, 100, 58, 35, 32, '#f4d9a8'), box(508, 288, 72, 58, '+1', 32, '#f4d9a8', RED), text(478, 254, '17 + 18', 32, INK, 'middle', BOLD), text(560, 254, '17 ≠ a²', 28, RED, 'start', BOLD)]
    b += [box(30, 288, 130, 58, '?', 32), box(168, 288, 104, 58, '?', 32), box(280, 288, 64, 58, '−1', 32, '#f8efd9'), f'<path d="M356 317 H390" stroke="{RED}" stroke-width="3.4" stroke-dasharray="6 5"/><path d="M363 307 l20 20 m0 -20 l-20 20" stroke="{RED}" stroke-width="4"/>']
    save('4-half.svg', 760, 364, b, 'Above: the pair 29718 and 3805 with miss minus 1, crossed with itself, gives 883159524 plus 883159525, which is 1766319049 with miss plus 1. Below: 35 is 17 plus 18, and 17 is no square, so nothing leads there')

    # ---- the still picture of the play
    b = [f'<rect x="20" y="20" width="110" height="80" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.6"/>', text(75, 76, 34, 46, INK, 'middle', BOLD), f'<path d="M150 98 H340" stroke="{INK}" stroke-width="2.4"/>']
    b += [f'<path d="{S[0]}" transform="translate(160 86) scale(1.7)" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linecap="round"/>', text(302, 84, '?', 44, RED, 'middle', BOLD)]
    b += [f'<rect x="{20+19*i}" y="{170-h*1.4:.1f}" width="13" height="{h*1.4:.1f}" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate((a*a+1) % 34 for a in range(1, 18)) if h]
    b += [f'<path d="M12 170 H348" stroke="{INK}" stroke-width="2.4"/><circle cx="{20+19*12+6}" cy="170" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2.2"/>']
    save('play-still.svg', 360, 188, b, 'The number 34, a line for a signature with a question mark, and bars for the nuts that are left over, one of them empty')
