"""The pictures of tale 3.6: a child on each side of Number Eight, the small machine, and the wall that calls the eighth gauge."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, cat, line, person, save, text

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


def field(x, y, r, n, rim=INK, w=2):
    """A small gauge without a number. n is between -10 and 10, nought is at the top."""
    a = radians(130*n/10)
    return [dot(x, y, r, PAPER, f'stroke="{rim}" stroke-width="{w}"'), line(x, y-r*.92, x, y-r*.68, INK, 1.4), line(x, y, x+r*.74*sin(a), y-r*.74*cos(a), INK, 2), dot(x, y, 2.2, INK)]


def pot(x, y, n, s=1.0, c='#3a2f24', full=8):
    """A pot of glass with a scale, filled up to n. (x, y) is the middle."""
    w, h = 46*s, 58*s; f = max(0, min(h-4, (h-6)*n/full)) if n is not None else 0
    return [rect(x-w/2, y-h/2, w, h, PAPER, f'rx="5" opacity=".9" stroke="{INK}" stroke-width="2.4"'), rect(x-w/2+2, y+h/2-2-f, w-4, f, c, 'rx="3"')]+[line(x-w/2+2, y+h/2-2-(h-6)*k/4, x-w/2+9, y+h/2-2-(h-6)*k/4, IRON, 1.2) for k in range(1, 4)]


if __name__ == '__main__':
    # ---- 1: in front of Number Eight, and behind it
    W, H = 760, 500
    b = [rect(0, 0, W, 232, DARK), rect(0, 206, W, 26, FLOOR), rect(20, 18, W-40, 96, IRON, f'stroke="{INK}" stroke-width="3"')]
    b += [f'<circle cx="150" cy="130" r="120" fill="{GOLD}" opacity=".14"/>']
    for k in range(8):
        b += [dot(75+k*87, 66, 34, PAPER, f'stroke="{INK}" stroke-width="3.5"'), dot(75+k*87, 66, 4, INK)]+[line(75+k*87+29*sin(radians(-130+26*i)), 66-29*cos(radians(-130+26*i)), 75+k*87+24*sin(radians(-130+26*i)), 66-24*cos(radians(-130+26*i)), INK, 1.4) for i in range(11)]
    b += [person('alice', 236, 222, .92, 1, 0), rect(262, 212, 34, 16, PAPER, f'stroke="{INK}" stroke-width="1.4"'), cat(82, 220, .8)]
    b += [rect(0, 232, W, 14, '#7b6257', f'stroke="{INK}" stroke-width="2"'), rect(0, 246, W, 254, BRICK), rect(0, 468, W, 32, '#4a4f57'), f'<circle cx="396" cy="372" r="130" fill="{GOLD}" opacity=".15"/>']
    for k in range(8):
        x = 75+k*87
        b += [line(x+d, 246, x+d*.5, 292, '#a98a68', 2) for d in range(-28, 29, 8)]+field(x, 306, 17, 0, IRON, 3)
    b += [person(('officer', dict(h=146, coat='#3d4f6b', hair='#77736c')), 330, 488, 1.0, 1, 40), dot(384, 372, 9, GOLD, f'stroke="{INK}" stroke-width="2"')]
    b += [person('oliver', 480, 488, 1.0, 1, 0)]
    for x0, n in ((570, 2), (686, 6)):
        for k in range(n):
            b += [f'<g transform="translate({x0} {482-k*12}) rotate({(-3, 2, -1, 3, -2, 1)[k]}) scale(.8)">'+''.join(tin(0, 0, ('',)*8, 13, 9, 8))+'</g>']
    save('1-sides.svg', W, H, b, 'Number Eight twice. Above it is seen from the front: eight large dials without hands, and before them Alice with one slip of paper and the cat. Below it is seen from behind: belts lead to eight small gauges, and Oliver stands before a heap of two strips of tin and a heap of six, while Gerdisk holds the lamp')

    # ---- 2: the small machine from both sides
    W, H = 760, 380
    b = [rect(300, 40, 160, 214, '#8b8f86', f'rx="12" stroke="{INK}" stroke-width="3"')]
    for cx, cy, r in ((352, 104, 32), (406, 160, 26), (352, 206, 20)):
        b += [dot(cx, cy, r, TIN, f'stroke="{INK}" stroke-width="2.6"'), dot(cx, cy, 6, INK)]
    for k, n in enumerate((1, -1, 1)):
        y = 74+k*72
        b += gauge(214, y, 29, n, INK, -4, 4, 18)+[line(244, y, 300, y, INK, 2.6), line(460, y, 494, y, INK, 2.6)]
        b += pot(520, y, 0, .86)+[text(520, y+8, '0', 21, INK, 'middle', 'font-weight="700"')]
    for k, row in enumerate(((1, 2, 1), (2, 4, 2), (1, 1, 0))):
        y = 74+k*72; b += tin(640, y, row, 38, 32, 21, IRON if k == 1 else INK)
    b += [line(576, 146, 706, 146, RED, 4)]
    b += [line(20, 282, W-20, 282, '#c9c2b0', 2)]
    for x0, back in ((214, 0), (600, 1)):
        for k in range(3):
            x = x0-62+k*62; off = k == (2, 1)[back]
            b += [dot(x, 316, 15, PAPER if off else (RED if back else BLUE), f'stroke="{IRON if off else INK}" stroke-width="2.6"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if off else ""}')]
        b += [text(x0, 366, '3 − 1 = 2', 24, RED if back else BLUE, 'middle', 'font-weight="700"')]
    b += [text(407, 326, '=', 34, INK, 'middle', 'font-weight="700"')]
    save('2-small.svg', W, H, b, 'A small machine. On the left its three dials stand on 1, −1, 1 and all three pots are empty. On the right are the strips 1, 2, 1 and 2, 4, 2 and 1, 1, 0, and the one in the middle is struck out. Below stands on both sides 3 − 1 = 2')

    # ---- 3: the wall calls
    W, H, FL = 760, 420, 366
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, '#4a4f57')]
    own = {(0, 3), (1, 7), (2, 1), (2, 10), (3, 5), (4, 8), (4, 2)}
    hands = [3, -7, 0, 5, -2, 9, 1, -10, 6, -4, 0, 8, -1, 4, -9, 2, 7, -5, 10, -3]
    seen = 0
    for r in range(6):
        for k in range(13):
            x, y = 36+k*57, 36+r*56
            if (r, k) in own:
                b += field(x, y, 21, 0, GOLD, 6); seen += 1
            else:
                b += field(x, y, 21, hands[(7*r+3*k) % 20], IRON, 3)
    assert seen == 7
    x, y = 36+11*57, 36
    b += [f'<circle cx="{x}" cy="{y}" r="44" fill="{GOLD}" opacity=".28"/>']+field(x, y, 21, 3, INK, 4)+[line(x-13, y-9, x-3, y+1, IRON, 1.6), line(x-3, y+1, x-9, y+11, IRON, 1.6)]
    b += [line(560, 392, 606, 108, WOOD, 7), line(612, 392, 646, 108, WOOD, 7)]+[line(566+k*7.4, 356-k*46, 618+k*5.5, 356-k*46, WOOD, 5) for k in range(6)]+[dot(560, 398, 8, INK), dot(612, 398, 8, INK)]
    b += [person(ISOLKA, 612, 212, 1.08, 1, 62)]
    b += [person('alice', 330, 404, 1.02, 1, 30), person('oliver', 254, 404, 1.04, 1, 45), person(IRMIRK, 130, 404, 1.02, 1, 10), cat(420, 400, .75)]
    save('3-wall.svg', W, H, b, 'A piece of the wall with many small gauges. Seven of them have a gold rim and their hands all stand on nought. Most other hands point elsewhere. Isolka stands on her ladder and reaches for one with a crack in the glass. Alice, Oliver, Irmirk and the cat look up')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for k, (n, row) in enumerate(zip((1, 0, 0), ((1, 2, 1), (2, 4, 2), (1, 1, 0)), strict=True)):
        y = 48+k*66
        b += gauge(60, y, 26, n, INK, -5, 5, 16)+[line(88, y, 170, 114, '#b7a48c', 2.4), line(286, y, 326, y, IRON, 2.4)]+tin(228, y, row, 34, 28, 18)
        b += pot(352, y, (1, 2, 1)[k], .9, '#a9772e', 7)+[text(352, y+7, str((1, 2, 1)[k]), 19, INK, 'middle', 'font-weight="700"')]
    b += [text(420, 122, '?', 34, RED, 'middle', 'font-weight="700"'), text(228, 240, '3 − ? = ?', 22, IRON, 'middle', 'font-weight="700"')]
    save('play-still.svg', W, H, b, 'The small machine: three dials on 1, 0, 0, the strips 1, 2, 1 and 2, 4, 2 and 1, 1, 0, and three pots with 1, 2 and 1')
