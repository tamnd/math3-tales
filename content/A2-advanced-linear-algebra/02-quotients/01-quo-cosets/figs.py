"""The pictures of A2 2.1: the signal table in the steam, the line of light, and the blind with twenty slats."""
from kit import BLUE, GOLD, INK, PAPER, RED, arrow, line, person, save, text

DARK, FLOOR, STEAM, IRON, SHADE = '#3f454d', '#2f343b', '#eef2f3', '#6d7680', '#7b828a'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
GERDISK = ('officer', dict(h=146, coat='#3d4f6b', hair='#77736c'))
GILMIRK = ('magnus', dict(h=126, coat='#8a7345', hair='#6b4a2f'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def minus(n):
    return str(n).replace('-', '−')


def gallery(w, h, floor):
    """The dark gallery with the white steam behind."""
    b = [rect(0, 0, w, h, DARK), rect(0, 34, w, floor-34, STEAM)]
    b += [f'<path d="M0 {y} C{w*.2:.0f} {y-14} {w*.35:.0f} {y+12} {w*.5:.0f} {y} S{w*.85:.0f} {y-12} {w} {y+4}" fill="none" stroke="#dde4e6" stroke-width="5"/>' for y in range(60, floor, 44)]
    return b+[rect(0, 0, w, 34, DARK), rect(0, floor, w, h-floor, FLOOR)]


def chain(at, y, marks, size=14, hot=None):
    """The chain with the numbers: at(s) is the place of the mark s."""
    b = [line(at(marks[0])-14, y, at(marks[-1])+14, y, INK, 2)]
    for s in marks:
        c = RED if s == hot else INK
        b += [rect(at(s)-13, y+3, 26, 20, '#fffdf7', f'rx="3" stroke="{c}" stroke-width="{2.4 if s == hot else 1}"'), text(at(s), y+18, minus(s), size, c)]
    return b


if __name__ == '__main__':
    # ---- 1: the gallery with the table, the lamp and the shadow on the mark 3
    W, H, K, X0, FL = 760, 440, 35, 392, 286
    b = gallery(W, H, FL)
    at = lambda s: X0+K*s
    hole = lambda x, y: (X0+K*x, 306+17*y)
    b += chain(at, 66, range(-10, 10), 14, 3)
    px, py = hole(5, 1)
    b += [f'<path d="M{at(3)-5} {FL} L{at(3)-4} 214 Q{at(3)} 206 {at(3)+4} 214 L{at(3)+5} {FL} Z" fill="{SHADE}"/>', line(at(3), 92, at(3), 200, SHADE, 1.4, 'stroke-dasharray="3 6"')]
    b += [poly([(X0-20, 294), (736, 294), (736, 402), (X0-20, 402)], IRON, f'stroke="{INK}" stroke-width="2"'), rect(X0-12, 402, 12, 34, IRON, f'stroke="{INK}"'), rect(716, 402, 12, 34, IRON, f'stroke="{INK}"')]
    b += [f'<ellipse cx="{hole(x, y)[0]:.1f}" cy="{hole(x, y)[1]:.1f}" rx="6" ry="3.4" fill="#23272c"/>' for x in range(10) for y in range(6)]
    top = py-62
    b += [poly([(735, 190), (735, 214), (px, top+10), (px, top-2)], '#ffe9a8', 'opacity=".7"'), poly([(px, top-2), (px, py), (at(3), FL), (at(3), 210)], '#ffe9a8', 'opacity=".35"')]
    b += [line(px, py, px, top, INK, 5), dot(px, top, 5, GOLD, f'stroke="{INK}" stroke-width="1.4"')]
    b += [rect(722, 176, 38, 50, '#7a5a35', f'rx="5" stroke="{INK}" stroke-width="2"'), f'<ellipse cx="724" cy="202" rx="7" ry="20" fill="#fff3c4" stroke="{INK}" stroke-width="2"/>']
    b += [line(20, 34, 20, 250, '#8b6a3c', 9), line(20, 250, 60, 250, '#8b6a3c', 9)]
    b += [person(DUNMIRRA, 60, 430, 1.1, 1, -30), person('oliver', 142, 432, 1.1, 1, 8), person('abel', 206, 428, 1.05, 1), person('alice', 268, 432, 1.1, 1, 30), person(GERDISK, 336, 430, 1.05, 1, 12)]
    b += [rect(376, 340, 26, 32, '#efe6cf', f'rx="2" stroke="{INK}" stroke-width="1.4" transform="rotate(-8 389 356)"')]
    save('1-gallery.svg', W, H, b, 'A dark gallery with a wall of white steam. On the right an iron table with sixty holes, a pin in one of them, and a lamp at the right edge. The shadow of the pin stands on the steam under the number 3 of a long chain with numbers. A tall woman, the children, the professor and a man with a book look at it')

    # ---- 2: the table from above, with the line of light through the slat of 3
    W, H, K, R = 760, 380, 34, 44
    at = lambda s: 383+K*s
    hole = lambda x, y: (at(x), 104+R*y)

    def table(hot, c):
        t = [rect(0, 0, W, H, FLOOR), rect(0, 0, W, 92, STEAM)]+chain(at, 14, range(-10, 10), 14, hot)
        t += [rect(at(0)-19, 92, 9*K+38, 5*R+26, c, f'stroke="{INK}" stroke-width="2"')]
        t += [text(hole(x, 0)[0], 358, str(x), 15, PAPER) for x in range(10)]+[text(at(0)-33, hole(0, y)[1]+5, str(y), 15, PAPER) for y in range(6)]
        return t
    b = table(3, '#dfe3e6')
    b += [rect(at(3)-4, 40, 8, 56, SHADE), line(*hole(9.55, 3.275), *hole(3, 0), '#ffd95e', 15, 'opacity=".75"'), arrow(*hole(9.55, 3.275), *hole(3.3, .15), GOLD, 3, 13)]
    b += [dot(*hole(x, y), 4.2, '#8b939b') for x in range(10) for y in range(6)]
    b += [dot(*hole(*p), 9, INK, f'stroke="{PAPER}" stroke-width="2"') for p in ((3, 0), (5, 1), (7, 2), (9, 3))]
    for x, y in ((5, 1), (7, 2)):
        (u, v), (m, n) = hole(x, y), hole(x+2, y+1)
        b += [f'<path d="M{u+2:.0f} {v+14:.0f} C{u+12:.0f} {n+20:.0f} {u+34:.0f} {n+16:.0f} {m-13:.0f} {n+5:.0f}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5"/>']
    b += [person('oliver', 90, 362, 1.35, 1, 26), person('alice', 200, 364, 1.35, 1, 40)]
    save('2-line.svg', W, H, b, 'The table from above, ten holes wide and six rows deep, with the steam and the numbers at the upper edge. A beam of light comes from the right and goes through the holes (9, 3), (7, 2), (5, 1) and (3, 0) to the number 3. Two dashed blue bows show how the pin was moved')

    # ---- 3: the blind: all the slats
    b = table(0, '#eef0ee')
    for s in range(-10, 10):
        ps = [(x, y) for x in range(10) for y in range(6) if x-2*y == s]
        (a, c), (d, e) = ps[0], ps[-1]
        p, q = hole(a-.36, c-.18), hole(d+.36, e+.18)
        tone = RED if s == 0 else (BLUE if s % 2 else '#4d7c5a')
        b += [line(*p, *q, tone, 13 if s == 0 else 9, f'opacity="{.6 if s == 0 else .34}"')]
    b += [dot(*hole(x, y), 4.2, INK) for x in range(10) for y in range(6)]
    b += [dot(*hole(0, 0), 8, 'none', f'stroke="{INK}" stroke-width="2.4"')]
    b += [person(GERDISK, 90, 362, 1.25, 1, 20), rect(130, 214, 32, 40, '#efe6cf', f'rx="2" stroke="{INK}" stroke-width="1.4" transform="rotate(-8 146 234)"'), person(GILMIRK, 240, 364, 1.25, -1)]
    save('3-blind.svg', W, H, b, 'The table from above. Twenty slats lie side by side over the sixty holes, like the slats of a blind. The one through the corner (0, 0) is broader and red. No hole is on two slats. The two signallers stand beside it, one with a book and one without')

    # ---- the play
    W, H, K, R = 460, 250, 21, 28
    at = lambda s: 241+K*s
    hole = lambda x, y: (at(x), 70+R*y)
    b = [rect(0, 0, W, H, FLOOR), rect(0, 0, W, 58, STEAM)]
    b += [text(at(s), 22, minus(s), 12, RED if s == 3 else INK, 'middle', 'font-weight="700"' if s == 3 else '') for s in range(-10, 10)]
    b += [rect(at(0)-14, 58, 9*K+28, 5*R+26, '#dfe3e6', f'stroke="{INK}" stroke-width="1.6"'), rect(at(3)-3, 28, 6, 32, SHADE)]
    b += [dot(*hole(x, y), 3.4, '#8b939b') for x in range(10) for y in range(6)]
    b += [arrow(*hole(5, 1), *hole(3.1, .05), GOLD, 2.4, 9), dot(*hole(5, 1), 7, INK), text(110, 150, '3 = ?', 30, PAPER)]
    b += [text(hole(x, 0)[0], 243, str(x), 12, PAPER) for x in range(10)]+[text(at(0)-24, hole(0, y)[1]+4, str(y), 12, PAPER) for y in range(6)]
    save('play-still.svg', W, H, b, 'The table from above with one pin in the hole (5, 1), whose shadow falls on the number 3. Which other holes give 3?')
