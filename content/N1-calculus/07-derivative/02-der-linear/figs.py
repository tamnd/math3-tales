"""The pictures of N1 7.2: the lath on the door, the nail under three glasses, and the paddle in the water."""
from math import cos, radians, sin

from kit import BLUE, INK, RED, SOFT, WOOD, line, person, save, text

WATER, WALL, BRASS = '#8fb3cf', '#efe6d3', '#c79a2b'
MILLER, WRIGHT = ('clara', dict(coat='#efe9dc', hair='#8a7f74')), ('bernard', dict(coat='#7a6a52', hair='#e8e4da'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def glass(x, y, r, a=60):
    ux, uy = cos(radians(a)), sin(radians(a))
    return [line(x+r*ux, y+r*uy, x+2.1*r*ux, y+2.1*r*uy, WOOD, r*.24), f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".55" stroke="{BRASS}" stroke-width="{r*.16:.1f}"/>']


if __name__ == '__main__':
    # 1: the door, 22 pixels for a hand
    W, H = 640, 400
    ox, oy, u = 44, 372, 23
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect x="22" y="10" width="330" height="378" fill="#cfae83" stroke="{INK}" stroke-width="2"/>']+[line(22+55*k, 10, 22+55*k, 388, '#a98759', 1.4) for k in range(1, 6)]
    P = lambda t, y: (ox+u*t, oy-u*y)          # noqa: E731
    b += [curve([P(t/10, t*t/1000) for t in range(121)], '#fff', 9), curve([P(t/10, t*t/1000) for t in range(121)], BLUE, 5)]
    b += [curve([P(6.6, 10-2*3.4), P(12.3, 10+2*2.3)], INK, 3.4), curve([P(6.6, 10-1.8*3.4), P(12.3, 10+1.8*2.3)], RED, 3.4, 'stroke-dasharray="11 6"')]
    b += [f'<circle cx="{P(t, 0)[0]:.1f}" cy="{P(0, t*t/10)[1]:.1f}" r="{6 if t == 10 else 3.4}" fill="{INK}" stroke="#fff" stroke-width="1.2"/>' for t in range(13)]
    b += [text(P(10, 0)[0]-14, P(0, 10)[1]-12, '10', 22, INK, 'end')]
    b += [person('alice', 420, 380, 1.45, -1, 62), person('oliver', 498, 380, 1.5, -1, 40), person(WRIGHT, 592, 380, 1.65, -1, -45)]
    save('1-door.svg', W, H, b, 'A lath bends round nails on a door. Two straight sticks go through the nail at ten, one drawn solid and one dashed. Alice, Oliver and the wheelwright look at it')

    # 2: from the nail to the right edge of the sheet
    W, H = 640, 330
    b = []
    for k, (n, h) in enumerate((('1 s', 1), ('0.1 s', .1), ('0.01 s', .01))):
        x, y, w, t = 22+206*k, 296, 176, 100
        b += [f'<rect x="{x}" y="46" width="{w}" height="{y-46}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', line(x, y, x+w, y-1.8*t, RED, 4, 'stroke-dasharray="11 6"')]
        b += [line(x, y, x+w, y-2*t, INK, 3.2), curve([(x+w*q/40, y-t*(2*q/40+h*(q/40)**2/10)) for q in range(41)], BLUE, 5+k, 'opacity=".75"' if k else '')]
        b += [f'<circle cx="{x}" cy="{y}" r="6.5" fill="{INK}"/>', text(x+w, 322, n, 20, INK, 'end')]
        b += glass(x+22, 74, 9+4*k)
    save('2-glasses.svg', W, H, b, 'Three sheets with the same nail in the lower left corner. The blue water line bends less and less and covers the solid stick, and the dashed stick stays below it')

    # 3: rim and water
    W, H = 640, 330
    b, x, q = [], 30, 2.6
    for y, s, m in ((36, 1/3, 2), (136, 1/3, 1.8), (236, 1, 2)):
        water, rim = 200*s+10*s*s, 100*m*s
        b += [f'<rect x="{x}" y="{y}" width="{q*water:.1f}" height="28" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="{x}" y="{y+32}" width="{q*rim:.1f}" height="20" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
        b += [f'<rect x="{x+q*rim:.1f}" y="{y+32}" width="{q*(water-rim):.1f}" height="20" fill="{RED}" opacity=".75"/>', line(x+q*water, y-6, x+q*water, y+60, RED, 1.8)]
        b += [text(x+q*water+14, y+34, f'{water-rim:.1f} cm', 22, RED, 'start') if s < 1 else text(x+q*water-16, y+78, '10 cm', 22, RED), text(x+14, y+21, '1/3 s' if s < 1 else '1 s', 18, INK, 'start'), text(x+14, y+48, str(m), 17, '#fff', 'start')]
    save('3-paddle.svg', W, H, b, 'Three pairs of bars. After a third of a second the rim for 2 is 1.1 centimetres behind the water and the rim for 1.8 is 7.8 behind. After a whole second the rim for 2 is ten centimetres behind')

    # the play on paper: a curve, a stick and a glass
    W, H = 620, 220
    b = [f'<rect x="130" y="12" width="360" height="184" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', curve([(146+k*4.1, 184-160*(k/80)**2) for k in range(81)], BLUE, 5)]
    px, py = 146+50*4.1, 184-160*(50/80)**2
    b += [line(px-72, py+60, px+120, py-100, RED, 3.6, 'stroke-dasharray="11 6"')]+glass(px, py, 34, 40)+[line(px-23, py+21, px+23, py-21, BLUE, 6), line(px-24, py+17, px+24, py-17, RED, 3.4, 'stroke-dasharray="7 5"'), f'<circle cx="{px}" cy="{py:.1f}" r="5" fill="{INK}"/>']
    b += [person('oliver', 66, 206, 1.05, 1, 34), person(MILLER, 556, 206, 1.12, -1, 20), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A drawn curve with a dashed stick through one point, and a magnifying glass over the point')
