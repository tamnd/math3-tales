"""The pictures of tale 5.5: a sleeve that is wanted twice, the hands of the slips in two rooms, and eight dials at rest."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

DARK, FLOOR, STEAM, IRON, BRICK, TIN = '#3f454d', '#2f343b', '#eef2f3', '#6d7680', '#5b463e', '#c9ced3'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
ISOLKA = ('nell', dict(h=126, coat='#7b5a74', hair='#5b4634'))
IRMIRK = ('dealer', dict(coat='#3f4f5c', hair='#35302c'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def minus(n):
    return str(n).replace('-', '−')


def gauge(x, y, r, n, rim=INK, lo=-10, hi=10, size=None, show=True):
    """A gauge with a hand. Nought is at the top when lo = -hi."""
    a = radians(-130+260*(n-lo)/(hi-lo))
    b = [dot(x, y, r, PAPER, f'stroke="{rim}" stroke-width="{max(2, r*.12):.1f}"')]
    b += [line(x+(r*.76)*sin(t), y-(r*.76)*cos(t), x+(r*.88)*sin(t), y-(r*.88)*cos(t), INK, 1.1) for t in (radians(-130+260*k/10) for k in range(11))]
    b += [line(x, y, x+r*.7*sin(a), y-r*.7*cos(a), INK, max(2, r*.07)), dot(x, y, max(2.5, r*.09), INK)]
    return b+([text(x, y+r*.68, minus(n), size or r*.5, INK, 'middle', 'font-weight="700"')] if show else [])


def tin(x, y, row, w=34, h=30, size=20, c=INK):
    """A label: a strip of tin with one window for each dial. (x, y) is the middle."""
    n = len(row); x0 = x-n*w/2
    b = [rect(x0-7, y-h/2-5, n*w+14, h+10, TIN, f'rx="4" stroke="{INK}" stroke-width="1.6"')]
    for i, v in enumerate(row):
        b += [rect(x0+i*w+3, y-h/2, w-6, h, PAPER, f'stroke="{INK}" stroke-width="1.2"'), text(x0+i*w+w/2, y+size*.35, minus(v), size, c)]
    return b


def hand(x, y, r, a, c, w=3.4):
    """A hand that starts in the middle and points a degrees clockwise from the top."""
    return arrow(x, y, x+r*sin(radians(a)), y-r*cos(radians(a)), c, w, max(8, r*.3))


def clock(x, y, r, a, n, c):
    b = [dot(x, y, r, PAPER, f'stroke="{INK}" stroke-width="2.4"')]
    b += [dot(x+r*.86*sin(radians(360*k/n)), y-r*.86*cos(radians(360*k/n)), 2.4, INK) for k in range(n)]
    return b+([hand(x, y, r*.72, a, c)] if a is not None else [])


def nought(x, y, r):
    return [dot(x, y, r, '#dfe3e6', f'stroke="{INK}" stroke-width="2" stroke-dasharray="4 5"'), text(x, y+9, '0', 27, INK, 'middle', 'font-weight="700"')]


if __name__ == '__main__':
    # ---- 1: the sleeve
    W, H = 760, 400
    b = [rect(0, 0, W, H, '#e9dfcb'), rect(0, 338, W, 62, '#b89b76')]
    b += [rect(40, 40, 120, 128, '#26303d', f'stroke="{WOOD}" stroke-width="8"'), line(100, 44, 100, 164, WOOD, 5), line(44, 104, 156, 104, WOOD, 5)]
    b += [dot(u, v, 2, '#ffffff', 'opacity=".8"') for u, v in ((62, 66), (84, 90), (118, 72), (142, 88), (70, 130), (88, 150), (124, 128), (140, 150))]
    b += [person('oliver', 158, 360, 1.12, 1, 0), person('alice', 540, 362, 1.24, -1, 8)]
    b += [person(DUNMIRRA, 672, 366, 1.12, -1, 12)]
    b += [poly(((696, 326), (752, 326), (744, 380), (704, 380)), '#c9a46a', f'stroke="{INK}" stroke-width="2"')]+[line(699+k*2, 338+k*13, 749-k*2, 338+k*13, '#8a6a3c', 1.6) for k in range(3)]
    b += [dot(u, 322, 12, c, f'stroke="{INK}" stroke-width="1.2"') for u, c in ((706, '#f4f1ea'), (724, '#9fb7c9'), (742, '#c98f8f'))]
    b += [rect(196, 284, 296, 14, WOOD, 'rx="4"'), rect(212, 298, 12, 66, WOOD), rect(462, 298, 12, 66, WOOD)]
    b += [poly(((318, 283), (470, 283), (456, 266), (332, 266)), PAPER, f'stroke="{INK}" stroke-width="1.4"')]
    # what is written on the sleeve, and what lies on the table
    b += [rect(424, 26, 230, 62, PAPER, f'rx="8" stroke="{BLUE}" stroke-width="3"'), text(539, 68, 'x² + x + 1', 32, BLUE, 'middle', 'font-weight="700"'), line(520, 90, 506, 262, BLUE, 2.4, 'stroke-dasharray="5 5"')]
    b += [rect(184, 26, 226, 62, PAPER, f'rx="8" stroke="{INK}" stroke-width="2.4"'), text(297, 52, 't⁷ + t⁶ + 2t⁵', 23, INK, 'middle', 'font-weight="700"'), text(297, 78, '+ t⁴ + t³', 23, INK, 'middle', 'font-weight="700"'), line(384, 90, 390, 262, INK, 2, 'stroke-dasharray="5 5"')]
    b += [dot(262, 250, 30, GOLD, 'opacity=".4"'), cat(262, 284, .76, INK, 1)]
    save('1-sleeve.svg', W, H, b, 'Alice stands at the table and has a paper with the recipe t⁷ + t⁶ + 2t⁵ + t⁴ + t³ in front of her. On her sleeve is written x² + x + 1. Dunmirra stands on the right with a washing basket and stretches out her hand. Oliver looks on from the left, and the cat sits on the table')

    # ---- 2: the hands of the slips
    W, H = 760, 420
    b = [rect(0, 0, W, H, '#f6f1e3')]
    X = (170, 266, 362, 458)
    for i, x in enumerate(X):
        b += [text(x, 40, str(3+i), 26, INK, 'middle', 'font-weight="700"')]
    b += [text(600, 40, '3 + 4 + 5', 21, INK, 'middle', 'font-weight="700"'), text(700, 40, '… + 6', 21, INK, 'middle', 'font-weight="700"')]
    b[-1] = text(700, 40, '3 … 6', 21, INK, 'middle', 'font-weight="700"')
    for y, c, n, name, a in ((126, BLUE, 4, 't² + 1', (270, 0, 90, 180)), (300, GREEN, 3, 't² + t + 1', (0, 120, 240, 0))):
        b += [text(66, y+8, name, 22, c, 'middle', 'font-weight="700"')]
        for x, u in zip(X, a, strict=True):
            b += clock(x, y, 40, u, n, c)
        b += [text(526, y+10, '→', 28, INK, 'middle')]
    b += clock(600, 126, 40, 0, 4, BLUE)+nought(700, 126, 40)+nought(600, 300, 40)+clock(700, 300, 40, 0, 3, GREEN)
    b += [line(20, 212, 740, 212, INK, 1.4, 'stroke-dasharray="6 6"')]
    b += [dot(458, 376, 20, GOLD, 'opacity=".45"'), cat(458, 402, .62, INK, 1)]
    save('2-hands.svg', W, H, b, 'Two rows of clocks for the slips 3, 4, 5 and 6. In the upper row, for t² + 1, the hand points left, up, right, down. The slips 3, 4 and 5 together point up, and all four together give nought. In the lower row, for t² + t + 1, the hand points up, a third further, two thirds further, up. There 3, 4 and 5 give nought, and all four together point up')

    # ---- 3: eight dials at rest
    W, H = 760, 420
    b = [rect(0, 0, W, H, BRICK), rect(0, 352, W, 68, FLOOR)]+[line(0, y, W, y, '#4d3a33', 1.2) for y in range(28, 350, 34)]
    b += [rect(150, 36, 470, 226, DARK, f'rx="10" stroke="{INK}" stroke-width="5"')]
    for k in range(8):
        x, y = 212+(k % 4)*115, 92+(k//4)*112
        b += [dot(x, y, 42, PAPER, f'stroke="{IRON}" stroke-width="6"'), line(x, y, x, y-30, INK, 3), dot(x, y, 4, INK), text(x, y+29, '0.00', 19, INK, 'middle', 'font-weight="700"')]
    b += [person('oliver', 80, 370, 1.12, 1, -72), person('abel', 716, 370, 1.1, -1, -72), person('alice', 420, 392, 1.02, -1, -40), person(DUNMIRRA, 652, 376, 1.06, -1, -76)]
    b += [dot(392, 368, 34, GOLD, 'opacity=".5"'), rect(384, 360, 16, 24, GOLD, f'rx="3" stroke="{INK}" stroke-width="2"'), f'<path d="M385 360 Q392 344 399 360" fill="none" stroke="{INK}" stroke-width="2"/>']
    b += [dot(206, 320, 44, GOLD, 'opacity=".25"'), cat(206, 384, 1.0, INK, 1), dot(199, 344, 3, RED)]
    save('3-quiet.svg', W, H, b, 'The big dark case with eight dials. All hands point straight up, and below each hand stands 0.00. Oliver stands on the left, Dunmirra and the professor on the right, all with their arms down, and Alice holds the lamp in the middle. Nobody moves. The cat sits below the first dial and looks up')

    # ---- the play
    W, H = 460, 200
    b = [rect(0, 0, W, H, '#f6f1e3')]
    b += [rect(20, 30, 124, 140, '#e6e2d6', f'rx="8" stroke="{INK}" stroke-width="2"'), text(82, 116, '?', 50, RED, 'middle', 'font-weight="700"')]
    b += clock(230, 100, 60, 0, 4, BLUE)+clock(382, 100, 60, 120, 3, GREEN)
    save('play-still.svg', W, H, b, 'Three rooms side by side. In the first there is a question mark. The second is a clock with four marks, its hand points up. The third is a clock with three marks, its hand points a third further')
