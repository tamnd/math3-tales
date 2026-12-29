"""The pictures of N1 9.6: the poles that climb, thirteen pieces of wood, and the new band round the pond."""
from math import exp, sin

from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, SKY, GROUND, BAND, PALE, GOLDEN = '#f6f8fa', '#dbe6ee', '#b7a78c', '#f3dcae', '#fbf4df', '#8a6510'
QUILSEV = ('clara', dict(coat='#4b6b58', hair='#a9a29a'))


def flat(x):
    return exp(-1/x**2) if x else 0.0


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def digger(x, y, wide, high, look, coat):       # a person who is stretched or pressed
    who = person(('magnus', dict(coat=coat, hair='#5b4632', legs='#4b4a45')), 0, 0, 1, look, None)
    return f'<g transform="translate({x} {y}) scale({wide} {high})">{who}</g>'


if __name__ == '__main__':
    # 1: the way cut open, poles 44 to 60
    W, H = 640, 372
    X, Y = (lambda k: 34+36*(k-44)), (lambda h: 252-76*h)
    ground = (lambda k: sin(k/10) if k <= 47 else flat((k-47)/10)-1)
    ks = [43+j/6 for j in range(109)]
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><rect y="{Y(1.5):.1f}" width="{W}" height="{H-Y(1.5):.1f}" fill="{SNOW}"/>', line(0, Y(1.5), W, Y(1.5), '#b9c9d6', 2)]
    b += [f'<path d="M{" L".join(f"{X(k):.1f} {Y(ground(k)):.1f}" for k in ks)} V{H} H0 Z" fill="{GROUND}"/>', curve([(X(k), Y(ground(k))) for k in ks], BLUE, 4)]
    b += [line(X(47), Y(-1), W, Y(-1), INK, 2.4, 'stroke-dasharray="8 6"')]
    b += [digger(196, 142, .5, .64, 1, '#6d7f8c'), digger(250, 142, .58, .4, 1, '#a0673f')]
    b += [line(X(k), Y(ground(k)), X(k), Y(2 if k <= 47 else ground(k)+3), '#c9a26b' if k <= 47 else WOOD, 7) for k in range(44, 61)]
    b += [curve([(0, Y(2))]+[(X(k), Y(2 if k <= 47 else ground(k)+3)) for k in range(44, 61)], RED, 3)]
    b += [text(X(k), H-12, str(k), 19, '#fff') for k in (47, 60)]
    save('1-climb.svg', W, H, b, 'A cut through deep snow with a level top. Seventeen poles stand on the ground below it. A red rope lies on their tops. On the left it is level, and on the right it climbs, because the ground under the snow rises there. A broken level line runs through that ground. Two people stand on the snow and look at it')

    # 2: the pieces on the bread table
    W, H = 640, 410
    top, S = 330, 460
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d3"/>', '<rect y="372" width="640" height="38" fill="#c9b48e"/>']
    b += [person(QUILSEV, 50, 396, 1.12, 1, 40), person('alice', 602, 396, 1.1, -1, 30)]
    b += [f'<rect x="96" y="{top}" width="460" height="15" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(118, top+16, 118, 396, WOOD, 11), line(534, top+16, 534, 396, WOOD, 11)]
    P = (lambda k: 117+34*(k-1))
    for k in range(4, 14):
        h = S*flat(k/10)
        b += [f'<rect x="{P(k)-12}" y="{top-1-h:.1f}" width="24" height="{h:.1f}" fill="#d9b27a" stroke="{INK}" stroke-width="1.6"/>']
        if h > 40:
            b += [f'<path d="M{P(k)-3} {top-8} V{top-h+10:.1f} M{P(k)+5} {top-14} V{top-h+18:.1f}" stroke="#b98f55" stroke-width="1.6"/>', f'<ellipse cx="{P(k)}" cy="{top-1-h:.1f}" rx="12" ry="4.5" fill="#f0d9ad" stroke="{INK}" stroke-width="1.6"/>']
    b += [cat(150, top+1, .74, INK, 1)]
    b += [text(P(k), top+38, str(k), 19) for k in (4, 7, 10)]
    save('2-pieces.svg', W, H, b, 'A long bread table. On it stand sawn pieces of wood in a row, first a shaving, then a thin slice, then higher and higher pieces. Their tops make a curve that begins flat and rises to the right. A black cat sits on the empty places at the left. The copyist stands on the left and Alice on the right')

    # 3: the old signature and the new one
    W, H = 640, 400
    X, Y = (lambda x: 66+410*x), (lambda y: 346-240*y)
    xs = [j/100 for j in range(131)]
    b = [f'<path d="M{X(0)} {Y(0)} L{X(1.3):.1f} {Y(1.3):.1f} V{Y(0)} Z" fill="{PALE}"/>', line(X(0), Y(0), X(1.3), Y(1.3), GOLDEN, 3.4)]
    up, lo = [(X(x), Y(flat(x)+.06)) for x in xs], [(X(x), Y(flat(x)-.06)) for x in xs]
    b += [f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in up+lo[::-1])} Z" fill="{BAND}" stroke="{RED}" stroke-width="1.6"/>']
    b += [line(X(0), Y(0), X(1.3)+14, Y(0), INK, 2.6), line(X(0), Y(0), X(0), Y(1.3), INK, 2), curve([(X(x), Y(flat(x))) for x in xs], BLUE, 4)]
    b += [f'<circle cx="{X(k/10):.1f}" cy="{Y(flat(k/10)):.1f}" r="5" fill="{BLUE}" stroke="#fff" stroke-width="1.4"/>' for k in range(14)]
    b += [line(X(0)-7, Y(1), X(0), Y(1), INK, 2), line(X(1), Y(0), X(1), Y(0)+7, INK, 2), text(X(0)-14, Y(1)+7, '1', 21, INK, 'end'), text(X(0)-14, Y(0)+7, '0', 21, INK, 'end'), text(X(1), Y(0)+34, '1', 21), text(X(0), Y(0)+38, '0', 21)]
    save('3-band.svg', W, H, b, 'A blue curve with fourteen dots starts flat at 0 and rises slowly to more than a half. A narrow band goes round it. High above it a straight golden line rises from 0 to 1.3, and at the bottom there is the level line')

    # the play on paper
    W, H = 620, 220
    X, Y = (lambda x: 196+176*x), (lambda y: 182-240*y)
    b = [f'<rect x="184" y="24" width="252" height="170" fill="#fffdf6" stroke="{INK}" stroke-width="1.8"/>', line(196, 182, 424, 182, INK, 2.2)]
    b += [curve([(X(j/50), Y(.55*(j/50)**4)) for j in range(52)], BLUE, 3.6), curve([(X(j/50), Y(flat(j/50))) for j in range(61)], RED, 4), text(214, 160, '?', 26, RED)]
    b += [person('oliver', 96, 206, 1.1, 1, 60), person('alice', 530, 206, 1.1, -1, 60), cat(154, 206, .5, INK, 1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A sheet with a level line and two curves that leave it at the same place, a blue one and a red one. Beside the flat start stands a question mark. Oliver is on the left with the cat and Alice on the right')
