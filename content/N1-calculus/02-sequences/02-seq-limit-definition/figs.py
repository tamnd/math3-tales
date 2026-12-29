"""The pictures of N1 2.2: the shelf with nine things, and two bets on the same lamps."""
from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, cat, line, person, save, text

LAMP, WALL = '#f2b632', '#f3e6cf'


def river(n):
    return 20 - 20/n*(-1)**n


def landlady(x, y, s=1.0, look=1, arm=None):
    """The landlady of the inn: a red dress, a white apron, grey hair in a knot."""
    return (f'<circle cx="{x-13*look*s:.1f}" cy="{y-124*s:.1f}" r="{7*s:.1f}" fill="#8d8780" stroke="{INK}"/>'+person(('clara', dict(coat='#a2473b', hair='#8d8780')), x, y, s, look, arm)
            + f'<path d="M{x-9*s:.1f} {y-78*s:.1f} L{x+9*s:.1f} {y-78*s:.1f} L{x+17*s:.1f} {y-22*s:.1f} L{x-17*s:.1f} {y-22*s:.1f} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')


# 1: the shelf; two millimetres are one pixel, so each thing is half of the one before
W, H = 620, 330
body = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="{H-22}" width="{W}" height="22" fill="#c9a877"/>']
for k, y in enumerate((26, 38)):   # the bet on the wall: only pencil, no words
    body.append(f'<path d="M{150+20*k} {y} q6 -7 12 0 t12 0 t12 0 M{196+20*k} {y} q5 -6 10 0 t10 0 t10 0 t10 0 M{244+20*k} {y} q6 -7 12 0 t12 0 t12 0 t12 0 t12 0" fill="none" stroke="{INK}" stroke-width="1.4"/>')
y = 140
body += [f'<rect x="36" y="{y}" width="552" height="10" fill="{WOOD}"/>'] + [f'<path d="M{x} {y+10} v18 l14 -18 Z" fill="{WOOD}"/>' for x in (60, 546)]
x, at = 52, []
for k in range(9):
    w = 128/2**k
    c = x+w/2
    at.append(c)
    if k == 0:
        body.append(f'<path d="M{x} {y} V{y-30} C{x-4} {y-62} {x+w+4} {y-62} {x+w} {y-30} V{y} Z" fill="#c88b4a" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<path d="M{x+28+i*30} {y-46} l-8 16" stroke="#8a5a2b" stroke-width="3" stroke-linecap="round"/>' for i in range(3)))
    elif k == 1:
        body.append(f'<ellipse cx="{c}" cy="{y-16}" rx="{w/2}" ry="16" fill="#d9a05e" stroke="{INK}" stroke-width="1.5"/><path d="M{c-16} {y-20} q16 -8 32 0" fill="none" stroke="#8a5a2b" stroke-width="2"/>')
    elif k == 2:
        body.append(f'<ellipse cx="{c}" cy="{y-12}" rx="{w/2}" ry="12" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    else:
        fill = {3: '#a9784a', 4: '#8a5a2b', 5: '#7ea65a', 6: '#a06a3a', 7: '#d8b13a', 8: INK}[k]
        lift = 5 if k == 8 else 0
        body.append(f'<circle cx="{c:.1f}" cy="{y-w/2-lift:.1f}" r="{max(w/2, .8):.1f}" fill="{fill}"'+(f' stroke="{INK}"/>' if k < 5 else '/>'))
    x += w+(26 if k < 3 else 33)
c = at[-1]
body.append(f'<path d="M{c-20} {y-7} C{c-14} {y} {c+14} {y} {c+20} {y-7} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/><circle cx="{c}" cy="{y-9}" r="1.2" fill="{INK}"/>')
body += [f'<circle cx="{c}" cy="{y-52}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', f'<circle cx="{c}" cy="{y-52}" r="7" fill="{INK}"/>', line(c-3, y-27, c-1, y-14, INK, 1.2, 'stroke-dasharray="3 3"')]
body += [f'<path d="M{c-11:.1f} {y+24} q3.5 -5 7 0 t7 0 t7 0" fill="none" stroke="{INK}" stroke-width="1.3"/>' for c in at if c < 500 or c > 540]
body += [person('oliver', 110, H-10, 1.02, 1, 40), person('alice', 205, H-10, 1.02, 1, 62), cat(275, H-10, .75, INK, 1), person('abel', 420, H-10, 1.02, -1), landlady(520, H-10, 1.02, -1, 55)]
save('1-shelf.svg', W, H, body, 'Nine things on a shelf, from a loaf to a poppy seed, each half as long as the one before')


def band(x0, place, near, lo, hi, n0, n1, dx, k, top):
    """A strip round the place, and the lamps of the ropes n0 to n1; the green ones are inside."""
    def yy(m):
        return top+(hi-m)*k
    b = [f'<rect x="{x0}" y="{yy(place+near):.1f}" width="{dx*(n1-n0+1.4):.1f}" height="{2*near*k:.1f}" fill="{GREEN}" opacity=".2"/>', line(x0, yy(place), x0+dx*(n1-n0+1.4), yy(place), GREEN, 2, 'stroke-dasharray="7 5"')]
    for m in range(lo, hi+1):
        b += [line(x0-5, yy(m), x0, yy(m), INK, 1.3), text(x0-9, yy(m)+5, str(m), 14, INK, 'end')]
    b.append(line(x0, yy(hi)-8, x0, yy(lo)+8, INK, 1.3))
    for n in range(n0, n1+1):
        x, a = x0+dx*(n-n0+.7), river(n)
        inside = abs(a-place) < near
        b += [line(x, yy(hi)-6, x, yy(lo)+6, WOOD, 1, 'opacity=".45"'), f'<circle cx="{x:.1f}" cy="{yy(a):.1f}" r="5" fill="{LAMP if inside else PAPER}" stroke="{INK if inside else RED}" stroke-width="{1.2 if inside else 2}"/>']
        if n % 4 == 1:
            b.append(text(x, yy(lo)+24, str(n), 13))
    x = x0+dx*(41-n0+.2)
    return b+[line(x, yy(hi)-10, x, yy(lo)+8, BLUE, 2.4)]


# 2: half a metre round twenty, and half a metre round nineteen
W, H = 620, 270
body = band(44, 20, .5, 18, 21, 33, 53, 12, 66, 26)+band(354, 19, .5, 18, 21, 33, 53, 12, 66, 26)
save('2-bets.svg', W, H, body, 'The lamps from rope 41 on lie inside the strip round twenty and outside the strip round nineteen')

# 3: each nearness has its rope
W, H = 620, 250
body = []
for i, (near, n) in enumerate(((1, 21), (.5, 41), (.1, 201))):
    x0, mid = 30+200*i, 112
    body += [f'<rect x="{x0}" y="{mid-34}" width="160" height="68" fill="{GREEN}" opacity=".2"/>', line(x0, mid, x0+160, mid, GREEN, 2, 'stroke-dasharray="7 5"')]
    for j in range(-6, 14):
        a = river(n+j*max(1, n//20 | 1))-20
        yy = mid-a/near*34
        good = abs(a) < near
        x = x0+8*(j+6)+4
        body.append(f'<circle cx="{x}" cy="{yy:.1f}" r="4.4" fill="{LAMP if good else PAPER}" stroke="{INK if good else RED}" stroke-width="1.3"/>')
    x = x0+8*6
    body += [line(x, 40, x, 176, BLUE, 2.4), text(x, 198, str(n), 17, BLUE)]
    body += [f'<path d="M{x0+170} {mid-33} v66 M{x0+166} {mid-28} l4 -6 l4 6 M{x0+166} {mid+28} l4 6 l4 -6" fill="none" stroke="{INK}" stroke-width="1.4"/>', text(x0+118, 30, '±'+{1: '1', .5: '1/2', .1: '1/10'}[near]+' m', 16, GREEN)]
save('3-ropes.svg', W, H-34, body, 'Three strips of different width, each with its own first rope: 21, 41 and 201')

# the play on paper
W, H = 620, 220
body = [f'<rect x="150" y="70" width="320" height="70" fill="{GREEN}" opacity=".2"/>', line(150, 105, 470, 105, GREEN, 2, 'stroke-dasharray="7 5"')]
for i in range(1, 16):
    a = (1 if i % 2 else -1)*230/(i+2)
    x, y = 150+20.5*i, 105-a
    good = abs(a) < 35
    body += [line(x, 20, x, 190, WOOD, 1, 'opacity=".45"'), f'<circle cx="{x}" cy="{y:.1f}" r="5.5" fill="{LAMP if good else PAPER}" stroke="{INK if good else RED}" stroke-width="1.4"/>']
body += [line(150+20.5*4.5, 14, 150+20.5*4.5, 196, BLUE, 2.6), text(154, 99, '20', 15, GREEN, 'start')]
body += [person('oliver', 84, 205, 1.2, 1, 30), person('alice', 548, 205, 1.2, -1, 30), text(84, 40, 'ε ?', 24, RED), text(548, 40, 'N !', 24, BLUE)]
save('play-still.svg', W, H, body, 'Oliver asks how near, and Alice answers with the number of a rope')
