"""The pictures of N1 9.2: where the curve climbs with seven, and the band around the copy with two lines."""
from math import sin

from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

QUILSEV = ('clara', dict(coat='#4b6b58', hair='#a9a29a'))
BAND = '#f3dcae'


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def area(pts, c):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)} Z" fill="{c}"/>'


def dot(x, y, r=6, c=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'


if __name__ == '__main__':
    # 1: the level copy of the cube, seven wrong, and the point where the slope is seven
    W, H = 640, 330
    X, Y = (lambda x: -170+290*x), (lambda y: 292-31*y)
    b = [line(X(.75), Y(0), X(2.35), Y(0), SOFT, 1.8), line(X(.75), Y(1), X(2.12), Y(1), RED, 4), line(X(1), Y(1), X(2), Y(8), SOFT, 2.4, 'stroke-dasharray="7 7"')]
    b += [curve([(X(x/100), Y((x/100)**3)) for x in range(75, 205)], BLUE, 5)]
    p = (7/3)**.5
    b += [line(X(p-.24), Y(p**3-7*.24), X(p+.24), Y(p**3+7*.24), RED, 3.4), dot(X(p), Y(p**3), 8, RED), dot(X(1), Y(1)), dot(X(2), Y(8)), dot(X(2), Y(1))]
    b += [line(X(2)+26, Y(1), X(2)+26, Y(8), INK, 2), line(X(2)+19, Y(1), X(2)+33, Y(1), INK, 2), line(X(2)+19, Y(8), X(2)+33, Y(8), INK, 2), text(X(2)+44, Y(4.5)+9, '7', 28, INK, 'start')]
    b += [text(X(p)+14, Y(p**3)+26, '7', 24, RED, 'start'), text(X(1), Y(0)+28, '1', 22), text(X(2), Y(0)+28, '2', 22)]
    b += [text(X(1)-14, Y(1)-12, '3', 22, BLUE, 'end'), text(X(2)-14, Y(8)-4, '12', 22, BLUE, 'end')]
    save('1-between.svg', W, H, b, 'A blue curve rises from 1 at the place 1 to 8 at the place 2. A level red line through its first point is seven below it at 2. Between them a short red ruler lies along the curve where the slope is 7. At the beginning the slope is 3 and at the end it is 12')

    # 2: the band around the copy with two lines
    W, H = 640, 330
    X, Y = (lambda m: 66+4.05*m), (lambda h: 226-128*h)
    T, B = (lambda x: x-x**3/6), (lambda x: x**5/120)
    ms = [m/2 for m in range(0, 264)]
    up = [(X(m), Y(T(m/40)+B(m/40))) for m in ms if -.72 < T(m/40)+B(m/40) < 1.6]
    dn = [(X(m), Y(T(m/40)-B(m/40))) for m in ms if -.72 < T(m/40)-B(m/40)]
    end = [(X(ms[len(up)-1]), Y(-.72))]
    b = [area(up+end+dn[::-1], BAND), line(X(0), Y(0), X(136), Y(0), SOFT, 1.8)]
    b += [curve(up, '#8a6510', 1.8), curve(dn, '#8a6510', 1.8), curve([(X(m), Y(T(m/40))) for m in ms if T(m/40) > -.72], RED, 3.6)]
    b += [curve([(X(m), Y(sin(m/40))) for m in range(0, 132, 2)], BLUE, 3.4, 'stroke-dasharray="1 9"')]
    b += [line(X(57), Y(0), X(57), 40, INK, 1.8, 'stroke-dasharray="5 6"'), text(X(57), 30, '57 m', 20)]
    b += [line(X(m), Y(0)-5, X(m), Y(0)+5, SOFT, 1.8) for m in (20, 40, 60, 80, 100, 120)]+[text(X(m), Y(0)+26, str(m), 18) for m in (20, 40, 60, 80)]
    b += [dot(X(0), Y(0)), f'<path d="M{X(0)-44} {Y(0)} V{Y(0)-52} Q{X(0)-28} {Y(0)-74} {X(0)-12} {Y(0)-52} V{Y(0)}" fill="#b9b6ad" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M{X(0)-36} {Y(0)} V{Y(0)-38} Q{X(0)-28} {Y(0)-50} {X(0)-20} {Y(0)-38} V{Y(0)}" fill="{INK}"/>']
    save('2-band.svg', W, H, b, 'From the gate runs a red copy with a yellow band around it. At first the band is as thin as the line, and after 57 metres it opens like a mouth. A dotted blue way runs inside the band all the time')

    # the play on paper
    W, H = 620, 220
    b = [f'<rect x="196" y="20" width="228" height="152" fill="#fffdf6" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="178" y="172" width="272" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']+[line(x, 182, x, 206, INK, 5) for x in (196, 432)]
    b += [area([(214, 96), (396, 40), (396, 152)], BAND), line(214, 96, 396, 96, RED, 3.4), curve([(214+182*k/20, 96-44*(k/20)*(k/20)*(1.6-.6*k/20)) for k in range(21)], BLUE, 3, 'stroke-dasharray="1 8"'), dot(214, 96)]
    b += [f'<circle cx="238" cy="146" r="15" fill="none" stroke="{RED}" stroke-width="3" transform="rotate(-12 238 146)"/>', text(238, 153, '1', 20, RED)]
    b += [person('oliver', 118, 206, 1.1, 1, 24), person(QUILSEV, 502, 206, 1.08, -1, 24), line(438, 104, 456, 82, INK, 3), cat(572, 206, .8, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'Oliver and the copyist at a sheet with a level red copy. A yellow band opens around it, and a dotted curve runs inside the band. In the corner is a red stamp with a 1')
