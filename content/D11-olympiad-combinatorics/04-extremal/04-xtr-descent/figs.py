"""The pictures of D11 4.4. The rulers are the ones of sums.py, and the squares have their true sizes."""
from kit import GOLD, GREEN, INK, RED, line, save, text
from sums import RULERS


def flag(x, y, c, d=1, s=1.0):
    """A signal flag with its rope end at (x, y); d = 1 blows to the right, -1 to the left."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*d} {s})"><path d="M0 -14 C16 -20 30 -8 52 -14 L46 0 L52 14 C30 20 16 8 0 14 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M8 -4 C20 -8 30 2 42 -3" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/></g>'


def mast(x, y0, unit, top, a, b, ink='#f2efe4', size=17):
    """The mast with its rungs, y0 is rung 0; the red flag hangs at rung a on the right, the blue one at rung b on the left."""
    g = f'<path d="M{x-6} {y0+4} L{x-3} {y0-unit*top-10} H{x+3} L{x+6} {y0+4} Z" fill="#a97c4b" stroke="{INK}" stroke-width="1.6"/>'
    g += ''.join(line(x-(13 if n % 10 == 0 else 9), y0-unit*n, x+(13 if n % 10 == 0 else 9), y0-unit*n, '#e2c28e', 2.4 if n % 10 == 0 else 1.4) for n in range(1, top+1))
    for n, c, d in ((a, RED, 1), (b, '#3d8fb0', -1)):
        y = y0-unit*n-(12 if n == 0 else 0); g += flag(x+13*d, y, c, d)+text(x+88*d, y+6, n, size, ink)
    return g


def square(x, y, s, c='#fffdf4', w=2.2):
    """A paper square with its diagonal; (x, y) is the lower left corner."""
    return f'<path d="M{x} {y} h{s:.1f} v{-s:.1f} h{-s:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'+line(x, y, x+s, y-s, RED, w+.6)


if __name__ == '__main__':
    # ---- 1: the plate and the five rulers, all with the plate at the same length
    b = ['<rect width="800" height="380" fill="#6a4a5c"/>', '<path d="M0 340 H800 V380 H0 Z" fill="#4f3645"/>', '<rect x="36" y="66" width="230" height="230" fill="#cfe6ea" stroke="#8fb3bb" stroke-width="6"/><path d="M66 176 L146 96 M84 206 L186 104" stroke="#fff" stroke-width="5" opacity=".8"/>']
    b += ['<path d="M36 296 L138 194 l1 -13 l6 9 l12 -3" fill="none" stroke="#6b4526" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 296 L138 194" stroke="#c99a5b" stroke-width="8" stroke-linecap="round"/><path d="M172 160 L266 66" stroke="#6b4526" stroke-width="12" stroke-linecap="round"/><path d="M172 160 L266 66" stroke="#c99a5b" stroke-width="8" stroke-linecap="round"/>']
    X, L = 320, 272; b += ['<rect x="300" y="36" width="476" height="290" rx="10" fill="#2f4470" stroke="#22325a" stroke-width="4"/>']
    for i, (p, d) in enumerate(RULERS):
        y, u = 62+52*i, L/p
        b += [f'<rect x="{X}" y="{y}" width="436" height="32" rx="3" fill="#e0b95c" stroke="{INK}" stroke-width="1.6"/>', *(line(X+u*n, y, X+u*n, y+(16 if d < 20 else 11), INK, 1.2 if d < 60 else .7) for n in range(1, int(435/u)+1))]
        b += [line(X+L, y, X+L, y+32, '#2c6f93', 4), line(X+u*d, y, X+u*d, y+32, RED, 4), text(X+L-16, y+28, p, 15, '#1f5674'), text(X+u*d+(12 if i == 0 else -17), y+28, d, 15, '#a03008')]
    b += [f'<path d="M{X+L*2**.5:.1f} 44 V318" stroke="#fffdf4" stroke-width="1.6" stroke-dasharray="6 5"/>']
    save('4-rulers.svg', 800, 380, b, 'A square plate of glass with a broken strut from corner to corner, and a case with five brass rulers. Each ruler has a blue mark for the plate and a red mark for the strut: 2 and 3, 5 and 7, 12 and 17, 29 and 41, 70 and 99. A dashed line shows the true length of the strut. The first red mark is too far, the second not far enough, and the last ones are very close')

    # ---- 2: the fold
    s, y0 = 196.0, 256; r = 2**.5; O = (278, y0); T = (O[0]+s/r, y0-s/r); E, C = (O[0]+s, y0-(r-1)*s), (O[0]+s, y0-s); m = (E[0]+C[0])/2, (E[1]+C[1])/2; V = (2*m[0]-T[0], 2*m[1]-T[1])
    b = ['<rect width="800" height="310" fill="#e6d3ad"/>', square(36, y0, s), text(134, y0+26, 70, 19), text(114, y0-110, 99, 19, RED)]
    b += [f'<path d="M{O[0]} {O[1]} H{O[0]+s} V{E[1]:.1f}" fill="none" stroke="#8a7a5a" stroke-width="2" stroke-dasharray="6 5"/>', f'<path d="M{O[0]} {O[1]} V{y0-s} H{C[0]} V{E[1]:.1f} Z" fill="#fffdf4" stroke="{INK}" stroke-width="2.2"/>', f'<path d="M{T[0]:.1f} {T[1]:.1f} L{E[0]:.1f} {E[1]:.1f} L{V[0]:.1f} {V[1]:.1f} L{C[0]:.1f} {C[1]:.1f} Z" fill="#cfe3c4" stroke="{INK}" stroke-width="2.2"/>']
    b += [f'<path d="M{O[0]} {O[1]} L{T[0]:.1f} {T[1]:.1f} L{E[0]:.1f} {E[1]:.1f} Z" fill="#e9dcc0" stroke="{INK}" stroke-width="2.2"/>', line(*T, *C, GREEN, 5), line(*E, *C, RED, 3), text(O[0]+58, y0-88, 70, 19), text((T[0]+C[0])/2-16, (T[1]+C[1])/2-8, 29, 19, GREEN), text(E[0]+22, m[1]+7, 41, 19, RED)]
    x = 566
    for k, (p, d) in enumerate(reversed(RULERS[:-1])):
        z = s*p/70
        if k < 3: b += [square(x, y0, z, '#cfe3c4', 1.8), text(x+z/2, y0+24, p, 17, GREEN), text(x+z/2, y0-z-8, d, 17, RED)]; x += z+26
    b += [text(x+2, y0, '. . .', 20)]
    save('4-fold.svg', 800, 310, b, 'Left: a paper square with side 70 and diagonal 99. Middle: the lower side is folded on to the diagonal, and 29 is left of the diagonal. This is the side of a small green square, whose diagonal is 41. Right: the small squares with 29 and 41, 12 and 17, 5 and 7, and so on')

    # ---- 3: the two flags, three times
    b = ['<rect width="800" height="430" fill="#1f2f4d"/>', *(f'<circle cx="{u}" cy="{v}" r="1.6" fill="#f2efe4"/>' for u, v in ((40, 40), (256, 30), (300, 92), (520, 44), (566, 120), (770, 60), (34, 150), (246, 210), (778, 200), (500, 190))), '<path d="M0 352 H800 V376 H0 Z" fill="#2c4a6b"/>', '<rect y="374" width="800" height="56" fill="#7d5c3e"/><path d="M0 374 H800" stroke="#a97c4b" stroke-width="5"/>']
    for i, (p, q) in enumerate(((30, 8), (2, 8), (2, 0))):
        x = 140+260*i; b += [mast(x, 370, 10.4, 32, p, q), text(x, 412, f'{p*p+q*q} = 4 · {p*q+1}', 20, '#fffdf4')]
        if i: b += [f'<path d="M{x-150} 60 h34 m-12 -8 l12 8 l-12 8" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>']
    save('4-flags.svg', 800, 430, b, 'The mast above the roof at night, three times. First the red flag is at rung 30 and the blue one at rung 8. Then red is at 2 and blue at 8. Then red is at 2 and blue lies on the deck. Below stands 964 = 4 times 241, 68 = 4 times 17, and 4 = 4 times 1')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="372" rx="8" fill="#1f2f4d" stroke="#8a5a2b" stroke-width="3"/>', '<rect x="6" y="350" width="406" height="24" fill="#7d5c3e"/>', mast(209, 350, 10, 32, 30, 8, size=20)]
    save('play-still.svg', 418, 380, b, 'A mast with rungs at night. A red flag hangs at rung 30 on the right, and a blue one at rung 8 on the left')
