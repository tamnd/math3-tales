"""The pictures of N1 9.1: the attic with the wet chart, the cube and its four copies, and three copies of the way."""
from math import sin

from kit import BLUE, GREEN, INK, RED, SOFT, WOOD, cat, line, person, save, text

WALL, SNOW, GOLDEN = '#efe6d3', '#f6f8fa', '#8a6510'
QUILSEV = ('clara', dict(coat='#4b6b58', hair='#a9a29a'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def baker(x, y, s=1.0, look=1, arm=None):      # a big man with white eyebrows and a white cap
    b = person(('magnus', dict(coat='#dfe5e8', hair='#ffffff', legs='#6b6a63')), x, y, s, look, arm)
    return b+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -156 C-30 -176 -14 -186 -4 -180 C4 -190 22 -184 18 -172 C22 -164 16 -158 15 -154 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M0 -151 l7 -2 M9 -153 l7 2" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></g>'


def drop(x, y, s=1.0):
    return f'<path d="M{x} {y-9*s} C{x+7*s} {y+1*s} {x+5*s} {y+7*s} {x} {y+7*s} C{x-5*s} {y+7*s} {x-7*s} {y+1*s} {x} {y-9*s} Z" fill="#7fa9c9" stroke="{INK}" stroke-width="1"/>'


def bucket(x, y, s=1.0):
    return f'<path d="M{x-20*s} {y-32*s} H{x+20*s} L{x+15*s} {y} H{x-15*s} Z" fill="#b9b6ad" stroke="{INK}" stroke-width="2"/><path d="M{x-20*s} {y-32*s} Q{x} {y-62*s} {x+20*s} {y-32*s}" fill="none" stroke="{INK}" stroke-width="2"/>'


def cut(f, a, b, n, X, Y, lo, hi):              # the points of a curve inside the frame
    return [(X(x), Y(f(x))) for x in (a+(b-a)*k/n for k in range(n+1)) if lo <= f(x) <= hi]


if __name__ == '__main__':
    # 1: the attic
    W, H = 640, 380
    b = [f'<rect width="{W}" height="{H}" fill="#cfdbe4"/>', f'<path d="M20 {H} V190 L320 44 L620 190 V{H} Z" fill="{WALL}"/>']
    b += [f'<path d="M0 196 L320 34 L640 196" fill="none" stroke="{WOOD}" stroke-width="16"/>', f'<path d="M0 182 L320 20 L640 182 V120 Q560 96 500 70 Q410 6 320 -6 Q230 6 140 70 Q80 96 0 120 Z" fill="{SNOW}" stroke="#b9c9d6" stroke-width="2"/>']
    b += [f'<rect x="96" y="146" width="448" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    for k, (x, y, f) in enumerate(((58, 224, lambda t: -26*sin(3.2*t)), (520, 214, lambda t: 24*t*t-16), (520, 286, lambda t: 40*(t-.5)**3*4))):
        b += [f'<rect x="{x}" y="{y}" width="76" height="58" fill="#fffdf6" stroke="{INK}" stroke-width="1.4"/>', curve([(x+8+6*j, y+30+f(j/10)*.8) for j in range(11)], (BLUE, RED, GREEN)[k], 2.6)]
    # the chart falls to pieces
    b += [line(180, 176, 470, 176, SOFT, 1.6)]
    b += [f'<path d="M206 177 H268 L262 196 L270 214 L250 224 L242 262 L226 246 L214 256 L206 226 Z" fill="#e7dfcc" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M292 190 L332 182 L346 206 L330 236 L306 226 Z" fill="#ded5bf" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M180 356 q14 -18 34 -9 q20 -13 38 2 q22 -8 34 9 Z" fill="#ded5bf" stroke="{INK}" stroke-width="1.6"/>', curve([(214, 192), (228, 204), (236, 222)], '#9db7cc', 2.4), curve([(302, 206), (316, 200), (330, 206)], '#9db7cc', 2.4)]
    b += [drop(x, y) for x, y in ((232, 280), (258, 252), (318, 262), (300, 306), (224, 322))]
    # the copyist on the chair with the dry corner
    b += [f'<rect x="366" y="308" width="58" height="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>']+[line(x, 316, x, 362, INK, 4) for x in (371, 419)]+[line(421, 308, 425, 252, INK, 4)]
    b += [person(QUILSEV, 394, 310, 1.0, -1, 46), f'<path d="M334 222 L372 210 L364 246 Z" fill="#fffdf6" stroke="{INK}" stroke-width="1.8"/>', line(343, 224, 351, 232, RED, 2), line(351, 224, 343, 232, RED, 2), text(359, 229, '0', 10, INK), text(359, 239, '1', 10, INK)]
    b += [person('oliver', 118, 364, .95, 1, 30), person('alice', 54, 364, .95, 1, 10), baker(468, 364, .8, -1, 34), cat(590, 364, .72, INK, -1)]
    b += [bucket(312, 364, .9), drop(312, 318), line(10, 365, 630, 365, INK, 2)]
    save('1-attic.svg', W, H, b, 'An attic below a roof with deep snow. A wet chart hangs in pieces from a line and drips. A woman with sleeve protectors stands on a chair and holds one dry corner with a red cross. Oliver, Alice, the baker and the cat look on')

    # 2: the cube and its four copies at the place 1
    W, H = 640, 214
    b = []
    names = ('1', '1 + 3u', '1 + 3u + 3u²', '1 + 3u + 3u² + u³')
    for k in range(4):
        x0 = 8+158*k
        X, Y = (lambda x, x0=x0: x0+30+44*x), (lambda y: 150-15.5*y)
        b += [f'<rect x="{x0}" y="10" width="150" height="164" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', line(X(-.6), Y(0), X(2.6), Y(0), SOFT, 1.5)]
        c = [1, 3, 3, 1][:k+1]
        b += [curve(cut(lambda x: x**3, -.6, 2.6, 200, X, Y, -1.4, 8.9), BLUE, 7 if k == 3 else 4.6), curve(cut(lambda x, c=c: sum(a*(x-1)**j for j, a in enumerate(c)), -.6, 2.6, 200, X, Y, -1.4, 8.9), RED, 2.6)]
        b += [f'<circle cx="{X(1)}" cy="{Y(1)}" r="5" fill="{INK}"/>', text(X(1), 168, '1', 15, INK), text(x0+75, 200, names[k], 18, RED)]
    save('2-grow.svg', W, H, b, 'Four pictures of the same blue curve, each with a red copy through the point at 1. The first copy is level, the second is tilted, the third is bent and leaves the curve later, and the fourth lies on the blue curve')

    # 3: three copies of the way
    W, H = 640, 330
    X, Y = (lambda m: 60+3.2*m), (lambda h: 172-34*h)
    T = {1: lambda x: x, 3: lambda x: x-x**3/6, 5: lambda x: x-x**3/6+x**5/120}
    b = [f'<rect x="{X(0)}" y="18" width="{3.2*40}" height="270" fill="#e9e6de"/>', line(X(0), Y(0), X(170), Y(0), SOFT, 1.8)]
    for n, c in ((1, GOLDEN), (3, GREEN), (5, RED)):
        b.append(curve(cut(lambda m, n=n: T[n](m/40), 0, 164, 500, X, Y, -3.4, 4.4), c, 4))
    b += [text(X(118), 48, '1', 24, GOLDEN), text(X(118)+16, 268, '2', 24, GREEN), text(X(164)+16, Y(T[5](4.1))+4, '3', 24, RED)]
    b += [line(X(m), Y(0)-5, X(m), Y(0)+5, SOFT, 1.8) for m in (40, 80, 120, 160)]+[text(X(m), 312, f'{m} m', 18, INK) for m in (0, 40, 80, 120, 160)]
    b += [f'<circle cx="{X(0)}" cy="{Y(0)}" r="6" fill="{INK}"/>', f'<path d="M{X(0)-34} {Y(0)} V{Y(0)-52} Q{X(0)-20} {Y(0)-72} {X(0)-6} {Y(0)-52} V{Y(0)}" fill="#b9b6ad" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M{X(0)-27} {Y(0)} V{Y(0)-38} Q{X(0)-20} {Y(0)-50} {X(0)-13} {Y(0)-38} V{Y(0)}" fill="{INK}"/>']
    b += [line(X(63.7), Y(1)+8, X(63.7), Y(0), RED, 1.8, 'stroke-dasharray="4 5"')]
    save('3-copies.svg', W, H, b, 'Three curves leave the gate as one line. The first goes straight up. The second turns after fifty-odd metres and falls. The third makes a hill at sixty-three metres, goes down and then rises again')

    # the play on paper
    W, H = 620, 220
    b = [f'<rect x="196" y="22" width="236" height="150" fill="#fffdf6" stroke="{INK}" stroke-width="1.8" transform="rotate(-1.5 314 97)"/>']
    X, Y = (lambda x: 236+48*x), (lambda y: 128-34*y)
    b += [line(X(-.5), Y(0), X(3.8), Y(0), SOFT, 1.5), curve([(X(x/20), Y(1.9*sin(x/20))) for x in range(0, 71)], BLUE, 5), curve([(X(x/20), Y(1.9*(x/20-(x/20)**3/6))) for x in range(0, 50)], RED, 2.8), f'<circle cx="{X(0)}" cy="{Y(0)}" r="5" fill="{INK}"/>']
    b += [f'<rect x="172" y="172" width="284" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']+[line(x, 182, x, 206, INK, 5) for x in (190, 438)]
    b += [person('oliver', 120, 206, 1.1, 1, 24), person('alice', 508, 206, 1.1, -1, 30), cat(574, 206, .8, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'Oliver and Alice look at a sheet with a blue curve. A red copy starts on the same point, goes along with it for a while and then falls away')
