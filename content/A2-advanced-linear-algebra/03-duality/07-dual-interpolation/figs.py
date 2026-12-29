"""The pictures of tale 3.7: the slice of the channel, the box of the mean and the two boards, and the three lookout channels."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, arrow, cat, line, person, save, text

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


ROCK, WATER, STONE = '#b59a7a', '#9cc3dd', '#8b8f86'
L = (lambda x: (x-3)*(x-6)/18, lambda x: x*(6-x)/9, lambda x: x*(x-3)/18)


def bed(d, x):
    return sum(v*f(x) for v, f in zip(d, L, strict=True))


def channel(d, x0, y0, ux, uy, bottom, w=3, rock=ROCK):
    """Water and rock of a slice. The surface lies at y0, one pace is ux wide and one mark is uy deep."""
    p = [(x0+k*ux/10, y0+uy*bed(d, k/10)) for k in range(61)]
    b = [poly([(x0, y0)]+[(x, max(y, y0)) for x, y in p]+[(x0+6*ux, y0)], WATER)]
    return b+[poly([(x0, bottom)]+p+[(x0+6*ux, bottom)], rock, f'stroke="{INK}" stroke-width="{w}"'), line(x0, y0, x0+6*ux, y0, BLUE, w*.8)]


if __name__ == '__main__':
    # ---- 1: the channel with the three lookouts
    W, H = 760, 460
    X0, Y0, UX, UY = 210, 232, 68, 42
    b = [rect(0, 0, W, H, DARK), rect(0, Y0-22, X0, H, ROCK, f'stroke="{INK}" stroke-width="3"'), rect(X0+6*UX, Y0-22, W, H, ROCK, f'stroke="{INK}" stroke-width="3"')]
    b += [f'<circle cx="{X0+3*UX}" cy="190" r="170" fill="{GOLD}" opacity=".13"/>']+channel((1, 4, 1), X0, Y0, UX, UY, H)
    b[-2] = b[-2].replace('stroke-width="3"', 'stroke-width="3" stroke-linejoin="round"')
    for x, v, who in ((0, 1, 'alice'), (3, 4, 'oliver'), (6, 1, ('officer', dict(h=146, coat='#3d4f6b', hair='#77736c')))):
        px = X0+x*UX
        b += [rect(px-13, Y0-52, 26, 52+UY*v, STONE, f'stroke="{INK}" stroke-width="2.4"')]
        b += [line(px-13, Y0+UY*k, px+1, Y0+UY*k, INK, 2) for k in range(-1, v)]
        b += [person(who, px, Y0-52, .82, -1 if x == 6 else 1, 0), rect(px-24, Y0-56, 48, 7, IRON, f'rx="3" stroke="{INK}" stroke-width="1.6"')]
        b += [poly([(px-50, 34), (px+50, 34), (px, 12)], '#7b6257', f'stroke="{INK}" stroke-width="2"'), line(px-40, 34, px-28, Y0-52, INK, 2.4), line(px+40, 34, px+28, Y0-52, INK, 2.4)]
        b += [dot(px+(44 if x < 6 else -44), Y0-86, 18, PAPER, f'stroke="{INK}" stroke-width="2"'), text(px+(44 if x < 6 else -44), Y0-78, str(v), 24, INK, 'middle', 'font-weight="700"')]
    b += [rect(12, Y0-24, 124, 68, WATER, f'stroke="{INK}" stroke-width="3"'), rect(9, Y0-30, 130, 30, DARK), line(12, Y0, 136, Y0, BLUE, 2.4)]
    b += [rect(22, 74, 104, 146, '#7b6257', f'rx="6" stroke="{INK}" stroke-width="3"'), rect(32, Y0-12, 8, 54, IRON), rect(108, Y0-12, 8, 54, IRON)]+gauge(74, 128, 40, 18, INK, 0, 24, 21)
    b += [cat(166, Y0-20, .72)]
    b += [arrow(X0+4, 440, X0+6*UX-4, 440, PAPER, 2.4, 9), arrow(X0+6*UX-4, 440, X0+4, 440, PAPER, 2.4, 9), text(X0+3*UX, 432, '6', 24, PAPER, 'middle', 'font-weight="700"')]
    save('1-channel.svg', W, H, b, 'A slice of the channel, six paces wide. Three stone posts stand in the water, and on them sit Alice, Oliver and Gerdisk. The depths at the posts are 1, 4 and 1. On the left stands a meter as large as a wardrobe with its hand on 18, and the cat sits beside it')

    # ---- 2: the box of the mean, and the two boards
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for x0, k in ((40, 0), (420, 1)):
        ux, uy, y0 = 50, 46, 60
        b += channel((1, 4, 1), x0, y0, ux, uy, 276, 2.6)
        pts = ((x0, y0), (x0, y0+2*uy), (x0+6*ux, y0+2*uy), (x0+6*ux, y0)) if k == 0 else ((x0, y0), (x0, y0+uy), (x0+3*ux, y0+4*uy), (x0+6*ux, y0+uy), (x0+6*ux, y0))
        b += [poly(pts, (RED, BLUE)[k], f'fill-opacity=".28" stroke="{(RED, BLUE)[k]}" stroke-width="4" stroke-linejoin="round"')]
        for x, v in ((0, 1), (3, 4), (6, 1)):
            b += [dot(x0+x*ux, y0+v*uy, 7, INK, f'stroke="{PAPER}" stroke-width="2"'), text(x0+x*ux, 44, str(v), 23, INK, 'middle', 'font-weight="700"')]
        if k == 0:
            b += [text(x0+3*ux, y0+62, '6 · 2 = 12', 26, INK, 'middle', 'font-weight="700"')]
        else:
            b += [text(x0+(1.75+2.5*i)*ux, y0+56, '7½', 24, INK, 'middle', 'font-weight="700"') for i in (0, 1)]+[line(x0+3*ux, y0, x0+3*ux, y0+4*uy, BLUE, 2.4)]
        b += [text(x0+3*ux, 314, ('12', '15')[k], 28, (RED, BLUE)[k], 'middle', 'font-weight="700"')]
    save('2-boards.svg', W, H, b, 'The same slice of the channel twice, with the depths 1, 4, 1. On the left a flat box six paces wide and two marks deep lies on it, with 12 squares, and the box sticks into the rock at both walls. On the right two straight boards run from post to post, with 7½ and 7½ squares above them, and there is still water below the boards')

    # ---- 3: three channels, each one seen by one lookout
    W, H = 760, 450
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for k, (d, a) in enumerate((((1, 0, 0), 1), ((0, 1, 0), 4), ((0, 0, 1), 1))):
        x0, y0, ux, uy = 40, 66+k*140, 84, 62
        b += channel(d, x0, y0, ux, uy, y0+74, 2.6)
        for i, x in enumerate((0, 3, 6)):
            on = d[i]; px = x0+x*ux
            b += [line(px, y0-26, px, y0+uy*on, STONE, 9), dot(px, y0+uy*on, 6, RED if on else INK, f'stroke="{PAPER}" stroke-width="2"'), dot(px, y0-34, 16, GOLD if on else PAPER, f'stroke="{INK}" stroke-width="2.4"'), text(px, y0-27, str(on), 20, INK, 'middle', 'font-weight="700"')]
        b += [rect(616, y0-22, 106, 84, TIN, f'rx="5" stroke="{INK}" stroke-width="2"'), rect(630, y0-10, 78, 60, PAPER, f'stroke="{INK}" stroke-width="1.6"'), text(669, y0+35, str(a), 42, RED, 'middle', 'font-weight="700"')]
    save('3-lookouts.svg', W, H, b, 'Three channels, one below the other. The first one is one mark deep at the near post and nought at the two others, the second one at the middle post only, the third one at the far post only. In the first and the third one a low sandbank rises above the water. On a strip of tin beside them stand 1, 4 and 1')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, '#f6f1e3')]+channel((1, 4, 1), 50, 74, 60, 34, 238, 2.6)
    for x, v in ((0, 1), (3, 4), (6, 1)):
        px = 50+x*60
        b += [rect(px-6, 44, 12, 30+34*v, STONE, f'stroke="{INK}" stroke-width="1.6"'), dot(px, 74+34*v, 6, RED, f'stroke="{PAPER}" stroke-width="1.6"'), rect(px-19, 8, 38, 34, PAPER, f'rx="5" stroke="{INK}" stroke-width="2.4"'), text(px, 32, str(v), 20, INK, 'middle', 'font-weight="700"')]
        b += [text(px+(0 if x == 3 else 34 if x == 0 else -34), 66 if x != 3 else 232, '· ?', 20, BLUE if x != 3 else PAPER, 'middle', 'font-weight="700"')]
    save('play-still.svg', W, H, b, 'A slice of the channel with three posts. The depths are 1, 4 and 1, and beside each one stands a question mark')
