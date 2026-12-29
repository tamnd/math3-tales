"""The pictures of tale 5.6: two chairs, a drawer with two halves, and the same plate on dials and on lamps."""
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


def plate(x, y, rows, s=30, size=19, c=INK):
    """A small plate with four windows. (x, y) is the corner at the top left."""
    b = [rect(x, y, 2*s, 2*s, TIN, f'rx="4" stroke="{INK}" stroke-width="2.2"')]
    for i, r in enumerate(rows):
        for k, v in enumerate(r):
            b += [rect(x+k*s+3, y+i*s+3, s-6, s-6, PAPER, f'stroke="{INK}" stroke-width="1"'), text(x+k*s+s/2, y+i*s+s/2+size*.36, minus(v), size, c, 'middle', 'font-weight="700"')]
    return b


def chair(x, y, d, c=WOOD):
    """A chair on the floor at height y. d = 1 looks to the right."""
    return [rect(x-24, y-46, 48, 8, c, f'stroke="{INK}" stroke-width="1.4"'), rect(x-24, y-40, 6, 40, c), rect(x+18, y-40, 6, 40, c), rect(x-d*24-(6 if d < 0 else 0), y-104, 6, 62, c), rect(x-d*24-(6 if d < 0 else 0), y-104, 6, 4, INK)]


def lamp(x, y, r, on):
    b = [dot(x, y, r*1.7, GOLD, 'opacity=".35"')] if on else []
    return b+[dot(x, y, r, GOLD if on else '#59626b', f'stroke="{INK}" stroke-width="2.4"'), f'<path d="M{x-r*.4:.1f} {y+r*.3:.1f} L{x:.1f} {y-r*.35:.1f} L{x+r*.4:.1f} {y+r*.3:.1f}" fill="none" stroke="{INK if on else TIN}" stroke-width="2"/>']


if __name__ == '__main__':
    # ---- 1: the chairs, three beats, with the sum and the difference
    W, H = 760, 400
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for k, (l, r) in enumerate(((5, 2), (2, 5), (5, 2))):
        x = 130+k*250
        b += chair(x-48, 178, 1)+chair(x+48, 178, -1)
        for u, n in ((x-46, l), (x+46, r)):
            c = BLUE if n == 5 else RED
            b += [rect(u-(17 if n == 5 else 12), 132-(44 if n == 5 else 26), 34 if n == 5 else 24, 44 if n == 5 else 26, c, f'rx="4" stroke="{INK}" stroke-width="1.6"'), text(u, 132-(15 if n == 5 else 7), str(n), 22 if n == 5 else 18, PAPER, 'middle', 'font-weight="700"')]
        b += [text(x, 240, f'{l} + {r} = 7', 25, GREEN, 'middle', 'font-weight="700"'), text(x, 298, minus(f'{l} − {r} = {l-r}'), 25, RED, 'middle', 'font-weight="700"')]
        if k < 2:
            b += [arrow(x+100, 150, x+150, 150, INK, 3, 12)]
    b += [line(24, 180, 736, 180, WOOD, 4), line(24, 262, 736, 262, INK, 1.2, 'stroke-dasharray="5 6"')]
    b += [text(200, 356, 't − 1', 25, GREEN, 'middle', 'font-weight="700"'), text(560, 356, 't + 1', 25, RED, 'middle', 'font-weight="700"')]
    b += [dot(380, 344, 30, GOLD, 'opacity=".4"'), cat(380, 378, .8, INK, 1)]
    save('1-chairs.svg', W, H, b, 'Three times two chairs with a heavy box 5 and a light box 2. At each beat the boxes change places: 5 and 2, 2 and 5, 5 and 2. Below stands each time the sum, 7, 7, 7, and the difference, 3, −3, 3. Below that are the factors t − 1 and t + 1, and the cat sits between them')

    # ---- 2: the drawer
    W, H = 760, 420
    b = [rect(0, 0, W, H, '#e9dfcb'), rect(0, 372, W, 48, '#b89b76')]
    b += [rect(130, 176, 500, 190, WOOD, f'rx="8" stroke="{INK}" stroke-width="3"'), rect(148, 192, 464, 158, '#6d5231'), rect(374, 192, 12, 158, WOOD)]
    for n, row in (((160, 208), ((0, 1), (1, 0))), ((228, 214), ((2, 1), (1, 2))), ((296, 206), ((3, 0), (0, 3))), ((186, 282), ((-1, 2), (-1, 2))), ((262, 278), ((2, 0), (0, 5)))):
        b += plate(*n, row, 29, 18, BLUE)
    for n, row in (((400, 210), ((1, 1), (0, 1))), ((472, 216), ((2, 5), (0, 2))), ((544, 208), ((0, 1), (0, 0)))):
        b += plate(*n, row, 29, 18, RED)
    b += ['<g transform="rotate(-9 380 172)">']+plate(338, 122, ((0, -1), (1, 0)), 42, 26)+['</g>']
    b += [rect(150, 96, 170, 58, PAPER, f'rx="4" stroke="{INK}" stroke-width="1.6" transform="rotate(-2 235 125)"'), rect(440, 96, 170, 58, PAPER, f'rx="4" stroke="{INK}" stroke-width="1.6" transform="rotate(2 525 125)"')]
    b += [text(235, 134, '(t − 1)(t + 1)', 22, BLUE, 'middle', 'font-weight="700" transform="rotate(-2 235 125)"'), text(525, 134, '(t − 1)(t − 1)', 22, RED, 'middle', 'font-weight="700" transform="rotate(2 525 125)"')]
    b += [person('alice', 70, 386, 1.12, 1, 16), person(DUNMIRRA, 694, 388, 1.12, -1, 12)]
    b += [dot(572, 294, 34, GOLD, 'opacity=".45"'), cat(566, 336, .95, INK, -1)]
    save('2-drawer.svg', W, H, b, 'A wide drawer with two halves. On the left are plates with blue numbers and a label (t − 1)(t + 1), on the right plates with red numbers and a label (t − 1)(t − 1). The plate of the quarter turn, 0, −1, 1, 0, lies across the middle. Alice stands on the left, Dunmirra on the right, and the cat sits in the right half')

    # ---- 3: the same plate twice
    W, H = 760, 400
    b = [rect(0, 0, 380, H, '#f6f1e3'), rect(380, 0, 380, H, '#dfe3e6'), line(380, 0, 380, H, INK, 2)]
    b += plate(160, 20, CH := ((0, 1), (1, 0)), 30, 20, BLUE)+plate(540, 20, CH, 30, 20, RED)
    o = (190, 236)
    b += [line(o[0]-120, o[1], o[0]+120, o[1], '#9aa3ab', 1.4), line(o[0], o[1]-120, o[0], o[1]+120, '#9aa3ab', 1.4)]
    b += [line(o[0]-104, o[1]+104, o[0]+104, o[1]-104, GREEN, 2, 'stroke-dasharray="6 6"'), line(o[0]-104, o[1]-104, o[0]+104, o[1]+104, RED, 2, 'stroke-dasharray="6 6"')]
    b += [arrow(*o, o[0]+74, o[1]-74, GREEN, 5, 15), arrow(*o, o[0]+74, o[1]+74, RED, 5, 15), text(o[0]+128, o[1]-84, '1, 1', 22, GREEN, 'middle', 'font-weight="700"'), text(o[0]+132, o[1]+94, '1, −1', 22, RED, 'middle', 'font-weight="700"')]
    for k, (p, q) in enumerate((((1, 1), (1, 1)), ((1, 0), (0, 1)), ((0, 1), (1, 0)))):
        y = 132+k*82
        for x, v in ((452, p), (620, q)):
            b += [rect(x-12, y-26, 104, 56, '#26303d', f'rx="6" stroke="{INK}" stroke-width="2"')]+lamp(x+18, y+2, 14, v[0])+lamp(x+62, y+2, 14, v[1])
        b += [arrow(554, y+2, 598, y+2, GREEN if k == 0 else INK, 3.4, 12)]
    b += [text(736, 142, '✓', 30, GREEN, 'middle', 'font-weight="700"')]
    b += [dot(424, 364, 24, GOLD, 'opacity=".5"'), cat(424, 392, .66, INK, 1)]
    save('3-lamps.svg', W, H, b, 'On the left is the plate 0, 1, 1, 0 on dials: two axes and two directions, 1, 1 in green and 1, −1 in red. On the right is the same plate on two lamps. Both lamps on stays both on, with a tick. Left lamp on becomes right lamp on, and right lamp on becomes left lamp on. The cat sits on the right side')

    # ---- the play
    W, H = 460, 220
    b = [rect(0, 0, W, H, '#f6f1e3')]
    b += plate(30, 50, CH, 58, 28, BLUE)+[arrow(164, 108, 214, 108, INK, 3, 12), text(330, 72, 't − 1 ?   t + 1 ?', 24, INK, 'middle', 'font-weight="700"')]
    b += [rect(232, 108, 94, 62, WOOD, f'rx="5" stroke="{BLUE}" stroke-width="4"'), rect(338, 108, 94, 62, WOOD, f'rx="5" stroke="{RED}" stroke-width="4"'), text(279, 150, '?', 32, PAPER, 'middle', 'font-weight="700"'), text(385, 150, '?', 32, PAPER, 'middle', 'font-weight="700"')]
    save('play-still.svg', W, H, b, 'The plate 0, 1, 1, 0. An arrow points from it to the factors t − 1 and t + 1, each with a question mark, and to two drawers with a question mark')
