"""The pictures of A2 2.6: the giant from the side, the row of halls, two starts that end as one, and the row of Number Eight."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, line, person, save, text

DARK, FLOOR, STEAM, SHADE = '#3f454d', '#2f343b', '#eef2f3', '#7b828a'
GESSOLK = ('clara', dict(h=112, coat='#6b4a5a', hair='#d9d4c7'))
AIR = '#e6ebed'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def halls(x0, y0, w, h, row, go, gap=22, shown=None, still=False):
    """Halls in a row. Squares have come in from the left, circles go on through the next door. On the still of the play nothing is known yet."""
    b, come = [], 0
    for i, n in enumerate(row):
        x = x0+i*(w+gap)
        b += [rect(x, y0, w, h, AIR, f'stroke="{INK}" stroke-width="3"'), text(x+w/2, y0-14, str(n) if shown is None else shown[i], 30, GOLD, 'middle', 'font-weight="700"')]
        step = min(28, (h-24)/max(n, 1))
        for k in range(n):
            if still:
                if shown[i] != '?':
                    b.append(dot(x+w*.5, y0+h-20-step*k, 9.5, 'none', f'stroke="{INK}" stroke-width="2" stroke-dasharray="3 3"'))
                continue
            y = y0+h-20-step*k
            b.append(rect(x+w*.25-9, y-9, 18, 18, BLUE) if k < come else dot(x+w*.72, y+step*come, 9.5, '#dfb95a', f'stroke="{INK}" stroke-width="2"'))
        if i < len(row)-1:
            b += [rect(x+w-4, y0+h*.32, gap+8, h*.3, WOOD, f'stroke="{INK}" stroke-width="1.6"'), text(x+w+gap/2, y0+h*.32+h*.15+7, '?' if still else str(go[i]), 20, PAPER, 'middle', 'font-weight="700"')]
            b += [arrow(x+w-14, y0+h+24, x+w+gap+16, y0+h+24, PAPER, 3, 10)]
        come = go[i] if i < len(go) else 0
    return b


def dials(x0, y, r, turns, c):
    b = []
    for i, a in enumerate(turns):
        x = x0+i*(2*r+14)
        b += [dot(x, y, r, '#fffdf7', f'stroke="{c}" stroke-width="3"')]+[line(x+(r-5)*sin(radians(36*k)), y-(r-5)*cos(radians(36*k)), x+(r-1)*sin(radians(36*k)), y-(r-1)*cos(radians(36*k)), INK, 1.2) for k in range(10)]
        b += [line(x, y, x+(r-8)*sin(radians(a)), y-(r-8)*cos(radians(a)), INK, 3), dot(x, y, 3, INK)]
    return b


if __name__ == '__main__':
    # ---- 1: the giant from the side. The lamp is the centre, and the shadow is seven times as large
    W, H, FL = 760, 420, 372
    lamp, foot, hat, near, far = (676, 340), 372, 318, 600, 144
    s = (lamp[0]-far)/(lamp[0]-near)
    top = lamp[1]-(lamp[1]-hat)*s
    b = [rect(0, 0, W, H, DARK), rect(0, FL, W, H-FL, FLOOR), rect(0, 30, far, FL-30, STEAM)]
    b += [f'<path d="M0 {y} C40 {y-12} 100 {y+12} {far} {y}" fill="none" stroke="#dde4e6" stroke-width="5"/>' for y in (76, 124, 300, 344)]
    b += [poly([lamp, (far, top), (far, FL)], '#ffe9a8', 'opacity=".28"')]
    mid = far/2
    b += [rect(mid-24, top, 48, 34, SHADE), rect(mid-38, top+30, 76, 7, SHADE), dot(mid, top+54, 25, SHADE)]
    b += [f'<path d="M{mid-18} {top+72:.1f} L{mid+18} {top+72:.1f} L{mid+40} {FL} L{mid-40} {FL} Z" fill="{SHADE}"/>', line(mid+12, top+92, mid+54, top+44, SHADE, 13)]
    b += [line(lamp[0], lamp[1], far, top, '#e8c45a', 2, 'stroke-dasharray="8 6"')]
    b += [rect(520, 60, 10, FL-60, '#a9c3cc', f'stroke="{INK}" stroke-width="1.6"'), rect(512, 30, 26, 32, '#5b463e')]
    b += [person(GESSOLK, near, FL+4, .42, -1, 60), rect(near-9, hat, 18, 15, INK), rect(near-14, hat+13, 28, 4, INK)]
    b += [line(lamp[0], 300, lamp[0], 332, INK, 3), line(lamp[0], 300, 720, 300, INK, 3), rect(720, 30, 40, FL-30, '#5b463e'), dot(*lamp, 9, '#ffd95e', f'stroke="{INK}" stroke-width="2"')]
    b += [arrow(lamp[0], 398, near, 398, PAPER, 2.6, 9), text((lamp[0]+near)/2, 416, '1', 17, PAPER), arrow(lamp[0], 388, far, 388, PAPER, 2.6, 9), text(330, 410, '7', 19, PAPER)]
    save('1-giant.svg', W, H, b, 'A small person with a tall hat stands between a lamp and a window. The lamp is one step behind the person. The rays go through the window to a bank of steam, seven steps from the lamp, and there stands a large shadow with the same hat')

    # ---- 2: the four halls
    W, H = 760, 330
    b = [rect(0, 0, W, H, FLOOR), rect(30, 62, 12, 184, '#8c4a3f'), rect(718, 62, 12, 184, '#8c4a3f')]
    b += halls(48, 62, 148, 184, (2, 5, 4, 1), (2, 3, 1), 24, ('2', '5', '4', '?'))
    b += [rect(690, 134, 26, 34, '#dfb95a', f'rx="4" stroke="{INK}" stroke-width="2"')]
    save('2-halls.svg', W, H, b, 'Four halls in a row with the numbers 2, 5, 4 and a question mark. Two draughts go through the first door, three through the second and one through the third. In each hall the squares have come in from the left, and the circles go on to the right')

    # ---- 3: two starts, one end
    W, H = 760, 380
    r, x0 = 30, 122
    one, two = (40, 200, 310, 75, 150, 260, 20, 340), (112, 164, 238, 183, 150, 332, 92, 268)
    end = (225, 60, 130, 290, 15, 170, 100, 205)
    b = [rect(0, 0, W, H, DARK)]
    b += [text(52, 67, '1', 26, PAPER, 'middle', 'font-weight="700"'), text(52, 157, '2', 26, PAPER, 'middle', 'font-weight="700"')]
    b += dials(x0, 58, r, one, BLUE)+dials(x0, 148, r, two, RED)
    b += [arrow(x0+3.5*(2*r+14), 192, x0+3.5*(2*r+14), 260, GOLD, 7, 20)]
    b += dials(x0, 312, r, end, GOLD)+[text(52, 321, '1 = 2', 22, PAPER, 'middle', 'font-weight="700"')]
    save('3-two-starts.svg', W, H, b, 'Two rows of eight dials. The hands in the first row and in the second row stand differently. An arrow goes down to one single row of eight dials, which belongs to both')

    # ---- 4: Number Eight as three halls
    W, H = 760, 340
    b = [rect(0, 0, W, H, DARK), rect(126, 62, 12, 210, '#8c4a3f'), rect(622, 62, 12, 210, '#8c4a3f')]
    b += halls(144, 62, 140, 210, (2, 8, 6), (2, 6), 26)
    b += [person('oliver', 66, 330, 1.15, 1, 45), person('alice', 696, 330, 1.15, -1, 30)]
    save('4-eight.svg', W, H, b, 'Three halls in a row with the numbers 2, 8 and 6. Two go through the first door and six through the second one')

    # ---- the play
    W, H = 460, 230
    b = [rect(0, 0, W, H, FLOOR)]+halls(14, 50, 92, 140, (2, 5, 4, 1), (2, 3, 1), 21, ('2', '5', '4', '?'), True)
    save('play-still.svg', W, H, b, 'Four halls with the numbers 2, 5, 4 and a question mark. Each of the three doors between them has a question mark, too')
