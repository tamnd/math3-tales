"""The pictures of T1 8.2: the chalk rows on the barn door, the edge as a strip, and the rule of the cross."""
from kit import BLUE, GOLD, GREEN, INK, RED, line, person, save, text

GRASS, BARN = '#9dbb7d', '#a9764a'
BOLD = 'font-weight="700"'


def notary(x, y, s=1.0, look=1, arm=20, shade=True):
    """The notary: small, a dark blue dress, a grey knot of hair and a green umbrella."""
    g = person(('clara', dict(h=112, coat='#39475c', hair='#b9b4a8')), 0, 0, 1, 1, arm).replace('#b98a55', '#39475c')
    u = f'<path d="M-14 -66 V-150" stroke="{INK}" stroke-width="3"/><path d="M-62 -142 Q-14 -196 34 -142 Q22 -150 10 -142 Q-2 -150 -14 -142 Q-26 -150 -38 -142 Q-50 -150 -62 -142 Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>' if shade else ''
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{u}{g}</g>'


def middle(x, y, s=1.0, look=1, arm=-40):
    """The middle cousin: a brick red shirt and dark hair."""
    return person(('nell', dict(coat='#a4553f', hair='#3a2c26')), x, y, s, look, arm).replace('#f3ecd9', '#a4553f')


if __name__ == '__main__':
    # ---- 1: the barn door in the morning
    b = [f'<rect width="760" height="420" fill="{BARN}"/>']+[f'<path d="M{x} 0 V372" stroke="#8a5d38" stroke-width="2.4"/>' for x in range(24, 760, 52)]
    b += [f'<rect y="356" width="760" height="64" fill="{GRASS}"/><rect x="236" y="18" width="300" height="344" fill="#8f6137" stroke="{INK}" stroke-width="3"/>']
    b += [f'<path d="M{x} 20 V360" stroke="#7a5230" stroke-width="2"/>' for x in (296, 356, 416, 476)]+[f'<path d="M236 {y} h34" stroke="{INK}" stroke-width="7"/>' for y in (54, 330)]
    b += [text(306, y, d, 34, '#fff', 'middle', BOLD)+text(368, y, s, 34, '#fff', 'start', BOLD) for y, d, s in ((74, 2, '3 | 2'), (126, 2, '17 | 12'), (178, 2, '99 | 70'))]
    b += ['<rect x="336" y="206" width="192" height="42" rx="8" fill="#f1e3c8"/>', text(306, 238, 61, 34, '#fff', 'middle', BOLD)]
    b += [middle(82, 392, 1.06, 1, -46), f'<circle cx="138" cy="374" r="24" fill="none" stroke="{INK}" stroke-width="4"/><path d="M138 374 V350 M138 374 V398 M114 374 H162 M116 318 L138 374" stroke="{INK}" stroke-width="3" fill="none"/>']
    b += [person('oliver', 206, 398, 1.02, 1, -8), person('alice', 574, 398, 1.08, -1, 38), notary(672, 392, 1.1, -1, 16)]
    save('1-door.svg', 760, 420, b, 'A barn door with chalk rows 3 and 2, 17 and 12, 99 and 70; the row of 61 is a pale smooth patch and Alice points to it; a woman with a measuring wheel and Oliver on the left, a small woman with a green umbrella on the right')

    # ---- 2: the edge and the strip
    u, x, y = 66, 60, 26
    e, r = .172*u, 2.828*u
    HOT = f'fill="{GOLD}" stroke="{INK}" stroke-width="1.6"'
    b = [f'<rect x="{x}" y="{y}" width="{3*u}" height="{3*u}" fill="#fff"/><rect x="{x}" y="{y+e:.1f}" width="{r:.1f}" height="{r:.1f}" fill="#7fa8c4" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M{x} {y} H{x+3*u} V{y+3*u} H{x+r:.1f} V{y+e:.1f} H{x} Z" {HOT}/>', text(x+r/2, y+e+r/2+14, 8, 44, INK, 'middle', BOLD), text(x-18, y+1.5*u+10, 3, 30, INK, 'middle', BOLD), text(x+1.5*u, y+3*u+34, 3, 30, INK, 'middle', BOLD)]
    b += [f'<path d="M290 126 H322 m-11 -9 l11 9 l-11 9" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>']
    X = 346
    b += [f'<rect x="{X}" y="{120}" width="{3*u}" height="{e:.1f}" {HOT}/><rect x="{X+3*u}" y="{120}" width="{r:.1f}" height="{e:.1f}" {HOT}/>', text(X+2.9*u, 104, 1, 34, INK, 'middle', BOLD), text(X+2.9*u, 196, '9 = 8 + 1', 32, INK, 'middle', BOLD)]
    save('2-strip.svg', 760, 270, b, 'Left a square of side 3 with a blue square of area 8 in its corner and a narrow gold edge round two sides; right the same gold edge as one long narrow strip of area 1')

    # ---- 3: the rule of the cross
    b = [line(390, 20, 390, 300, '#d8d2c2', 2)]
    for k, (x1, x2) in enumerate(((110, 270), (510, 670))):
        ends = ((x1, x1), (x2, x2)) if k == 0 else ((x1, x2), (x2, x1))
        for i, (p, q) in enumerate(ends):
            d = 0 if p == q else (22 if q > p else -22)
            b += [line(p+d, 74, q-d, 142, RED if i == 0 else BLUE, 5, '' if i == 0 else 'stroke-dasharray="10 7"')]
        b += [text(x1, 58, 3, 42, INK, 'middle', BOLD), text(x2, 58, 2, 42, INK, 'middle', BOLD), text(x1, 184, 17, 42, INK, 'middle', BOLD), text(x2, 184, 12, 42, INK, 'middle', BOLD), line(x1-50, 204, x2+50, 204, INK, 3)]
    b += [text(300, 118, '2 ·', 32, BLUE, 'start', BOLD), text(190, 246, '51 + 2 · 24', 30, INK, 'middle', BOLD), text(190, 294, '= 99', 42, INK, 'middle', BOLD)]
    b += [text(590, 246, '36 + 34', 30, INK, 'middle', BOLD), text(590, 294, '= 70', 42, INK, 'middle', BOLD)]
    save('3-cross.svg', 780, 312, b, 'The pairs 3, 2 and 17, 12 stand one under the other twice; left straight lines join 3 to 17 and 2 to 12, and 51 and twice 24 make 99; right crossed lines join 3 to 12 and 2 to 17, and 36 and 34 make 70')

    # ---- the still picture of the play
    b = [line(134, 62, 216, 92, RED, 4), line(216, 62, 134, 92, BLUE, 4, 'stroke-dasharray="8 6"'), line(60, 136, 300, 136, INK, 3)]
    b += [text(a, h, s, 30, INK, 'middle', BOLD) for a, h, s in ((112, 56, 8), (238, 56, 1), (112, 122, 39), (238, 122, 5), (112, 174, 617), (238, 174, 79))]
    b += [text(338, h, s, 24, RED, 'end', BOLD) for h, s in ((54, '+3'), (120, '−4'), (172, '−12'))]
    save('play-still.svg', 360, 196, b, 'Two rows, 8 and 1 over 39 and 5, joined by a cross; below them the new row 617 and 79, and at the right the misses')
