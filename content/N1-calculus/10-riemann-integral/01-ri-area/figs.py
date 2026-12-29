"""The pictures of N1 10.1: the meadow with boards and cloths, and the same meadow with four and with ten strips."""
from itertools import pairwise

from kit import BLUE, GREEN, INK, PAPER, WOOD, cat, line, person, save, text
from sums import posts, river

GRASS, WATER, CLOTH, STRAW = '#cfdcae', '#a9cfdd', '#f4f1ea', '#cdb084'
LEAF = '#8fb57f'
CLERK, ULSEMM = ('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), ('clara', dict(coat='#5f7a52', hair='#e9e6de', h=112))


def bank(X, Y, a=0, b=100, f=river):
    return ' L'.join(f'{X(a+(b-a)*i/60):.1f} {Y(f(a+(b-a)*i/60)):.1f}' for i in range(61))


def meadow(X, Y, top):
    """Grass between the road and the river, and the river behind it."""
    return [f'<path d="M{bank(X, Y)} L{X(100):.1f} {top} L{X(0):.1f} {top} Z" fill="{WATER}"/>', f'<path d="M{bank(X, Y)} L{X(100):.1f} {Y(0):.1f} L{X(0):.1f} {Y(0):.1f} Z" fill="{GRASS}"/>']


def box(X, Y, a, b, h, fill, edge, extra=''):
    return f'<rect x="{X(a):.1f}" y="{Y(h):.1f}" width="{X(b)-X(a):.1f}" height="{Y(0)-Y(h):.1f}" fill="{fill}" stroke="{edge}" stroke-width="1.8" {extra}/>'


def goat(x, y, s=1.0, look=1):
    """The goat of Ulsemm, standing and eating; (x, y) is on the ground between its feet."""
    b = f'<g transform="translate({x} {y}) scale({s*look} {s})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
    b += ''.join(f'<path d="M{u} -24 V0" stroke-width="5"/>' for u in (-20, -12, 12, 19))+'<path d="M-28 -44 C-30 -56 20 -54 26 -48 C30 -40 26 -22 18 -21 L-20 -21 C-28 -22 -29 -36 -28 -44 Z" fill="#f7f4ec"/><path d="M-28 -46 l-7 -8" stroke-width="4"/>'
    b += '<path d="M20 -48 L38 -66 C48 -68 56 -58 58 -48 C54 -44 48 -46 42 -48 L26 -30 Z" fill="#f7f4ec"/><path d="M42 -66 C36 -80 30 -80 24 -78 M46 -66 C44 -80 38 -84 32 -86" fill="none" stroke-width="3.4"/><path d="M36 -62 l-11 2 l9 5 Z" fill="#e3dccb"/><path d="M50 -45 l1 11 l5 -10" fill="#f7f4ec"/>'
    return b+f'<circle cx="47" cy="-59" r="2.2" fill="{INK}" stroke="none"/></g>'


if __name__ == '__main__':
    # 1: Monday morning
    W, H = 640, 430
    X, Y = lambda x: 70+x*5, lambda y: 318-y*2.3                                    # noqa: E731
    body = [f'<rect width="{W}" height="{H}" fill="#dfe8d2"/>', f'<rect y="318" width="{W}" height="40" fill="#d9cbb0"/>']+meadow(X, Y, 0)
    body += [f'<path d="M0 0 H70 V{Y(20):.1f} H0 Z" fill="{WATER}"/><path d="M570 0 H640 V{Y(120)+6:.1f} L570 {Y(120):.1f} Z" fill="{WATER}"/>']
    p = posts(4)
    for a, b in pairwise(p):
        body += [box(X, Y, a+.8, b-.8, river(b)+1.5, CLOTH, '#b8b0a0', 'fill-opacity=".72"'), box(X, Y, a+.8, b-.8, river(a)-.6, STRAW, WOOD)]
        body += [line(X(a+.8+k), Y(1), X(a+.8+k), Y(river(a)-1.6), WOOD, 1) for k in (6, 12, 18)]
    body += [f'<path d="M{bank(X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4"/>', line(X(0), Y(0), X(0), Y(20), INK, 5), line(X(100), Y(0), X(100), Y(120), INK, 5), line(X(0), Y(0), X(100), Y(0), INK, 3)]
    body += [text(X(0)-10, Y(10)+7, '20 m', 20, INK, 'end'), text(X(100)+34, Y(62), '120', 20), text(X(100)+34, Y(62)+22, 'm', 20), text(330, 346, '100 m', 20)]
    body += [person(CLERK, 128, 418, .92, 1, 40), person('oliver', 236, 420, .92, 1), person('alice', 384, 420, .92, 1, 62), person('abel', 446, 420, .88, -1), person(ULSEMM, 582, 420, .96, -1, 40), cat(316, 414, .7), goat(494, 306, .8, 1)]
    save('1-meadow.svg', W, H, body, 'A meadow seen from above between a road and a river that swings away. Four wide boards lie in it and stop before the water, and four pale cloths go on into the river. The clerk, Oliver, Alice, the professor and an old woman stand on the road, and a goat stands in the meadow')

    # 2: four strips and ten strips
    W, H = 640, 330
    body = []
    for n, x0 in ((4, 34), (10, 344)):
        X, Y = lambda x, x0=x0: x0+x*2.62, lambda y: 268-y*1.95                     # noqa: E731
        p = posts(n)
        body += [box(X, Y, a, b, river(b), '#bfd0f4', BLUE) for a, b in pairwise(p)]+[box(X, Y, a, b, river(a), LEAF, GREEN) for a, b in pairwise(p)]
        body += [f'<path d="M{bank(X, Y)}" fill="none" stroke="{INK}" stroke-width="4"/>', line(X(0), Y(0), X(100), Y(0), INK, 3)]
        body += [text(X(50), 294, {4: '4,187.5 to 6,687.5', 10: '4,850 to 5,850'}[n].replace(',', '\u2009'), 21), text(X(0)+4, 40, f'{n}', 30, INK, 'start')]
    save('2-strips.svg', W, H, body, 'The meadow twice, on the left with four strips and on the right with ten. Green boxes lie under the curve and blue boxes reach above it. With ten strips the blue rest is much smaller')

    # the play without a program
    W, H = 420, 240
    X, Y = lambda x: 40+x*3.4, lambda y: 214-y*1.6                                  # noqa: E731
    p = posts(5)
    body = meadow(X, Y, 8)+[box(X, Y, a, b, river(b), CLOTH, BLUE, 'fill-opacity=".6"') for a, b in list(pairwise(p))[:3]]+[box(X, Y, a, b, river(a), STRAW, WOOD) for a, b in pairwise(p)]
    body += [f'<path d="M{bank(X, Y)}" fill="none" stroke="{INK}" stroke-width="3.6"/>', line(X(0), Y(0), X(100), Y(0), INK, 3)]+[f'<circle cx="{X((a+b)/2):.1f}" cy="{Y(river(a)):.1f}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for a, b in pairwise(p)]
    save('play-still.svg', W, H, body, 'The meadow with five strips. A board lies in each, and three of them already have a cloth')
