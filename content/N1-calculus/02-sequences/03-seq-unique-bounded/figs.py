"""The pictures of N1 2.3: a quay with two gangplanks, two strips that do not meet, and the straw for all bells."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, boat, cat, line, person, save, text

NIGHT, STONE, DEEP, STRAW, LAMP = '#34405c', '#b9b6ad', '#7fa9bb', '#e6c65a', '#f2b632'


def door(n):
    return 14 + 8*(-.5)**(n-1)


def sailor(name, x, y, s, look, arm):
    """One of the two sailors: a blue jersey and a cap; the long one is taller."""
    tall = 1.18 if name == 'long' else .9
    who = ('sorrel', dict(coat='#2f4a7a' if name == 'long' else '#5f7f3f', hair='#5a4632'))
    return person(who, x, y, s*tall, look, arm)


# 1: the quay in the night
W, H = 640, 360


def mark(m):
    return 40+(m-8)*37.5


body = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', f'<rect y="150" width="{W}" height="86" fill="{STONE}"/>', f'<rect y="236" width="{W}" height="124" fill="{DEEP}"/>']
for m in range(8, 24):
    body += [line(mark(m), 150, mark(m), 166 if m % 2 else 172, INK, 1.5)]+([text(mark(m), 190, str(m), 15)] if m % 2 == 0 or m == 15 else [])
body += [f'<rect x="{mark(m)-15}" y="138" width="30" height="13" fill="{WOOD}" stroke="{INK}"/>' for m in (12, 18)]
body += [f'<circle cx="{mark(15)}" cy="96" r="{r}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((62, .12), (40, .2))]
body += [sailor('long', mark(12)-34, 150, .9, 1, 30), person('oliver', mark(15), 150, .9, 1, 34), sailor('short', mark(18)+36, 150, .9, -1, 30), cat(mark(14)+6, 150, .55, INK, 1)]
body += [f'<rect x="{mark(15)+24}" y="82" width="9" height="13" fill="{LAMP}" stroke="{PAPER}"/>']
for n in range(1, 7):
    x = mark(door(n))
    body += [f'<circle cx="{x:.1f}" cy="{212}" r="11" fill="{PAPER}" stroke="{INK}"/>', text(x, 217, str(n), 14)]
body += [line(mark(16)+4, 352, mark(22), 292, PAPER, 2), line(mark(16)+4, 300, mark(16)+4, 360, WOOD, 11), boat(mark(22), 300, RED, 1.0)]
save('1-quay.svg', W, H, body, 'A quay with marks for each metre, two gangplanks at 12 and 18, and the boat at the end of her line')


def frame(x0, y0, dx, k, lo, hi, n, right):
    def yy(m):
        return y0-(m-lo)*k
    b = []
    for m in range(lo, hi+1, 2):
        b += [line(x0, yy(m), right, yy(m), SOFT, 1), text(x0-8, yy(m)+5, str(m), 13, INK, 'end')]
    return b+[text(x0+dx*i, y0+22, str(i), 13) for i in range(1, n+1)], yy


def dots(x0, dx, yy, n):
    pts = ' '.join(f'{x0+dx*i:.1f},{yy(door(i)):.1f}' for i in range(1, n+1))
    return [f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".45"/>']+[f'<circle cx="{x0+dx*i:.1f}" cy="{yy(door(i)):.1f}" r="6" fill="{LAMP}" stroke="{INK}" stroke-width="1.2"/>' for i in range(1, n+1)]


# 2: two strips that only touch
W, H = 620, 330
grid, yy = frame(50, 296, 50, 19, 8, 22, 10, 590)
body = [f'<rect x="50" y="{yy(p+3)}" width="540" height="{6*19}" fill="{c}" opacity=".17"/>' for p, c in ((12, BLUE), (18, RED))]+grid
body += [line(50, yy(15), 590, yy(15), INK, 2, 'stroke-dasharray="7 5"'), line(50, yy(12), 590, yy(12), BLUE, 2), line(50, yy(18), 590, yy(18), RED, 2), text(604, yy(15)+5, '15', 14)]
save('2-strips.svg', W, H, body+dots(50, 50, yy, 10), 'Ten bells and two strips round 12 and 18 that touch at 15')

# 3: the straw
body = [f'<rect x="50" y="{yy(16)}" width="540" height="{4*19}" fill="{GREEN}" opacity=".2"/>']+grid+[line(50, yy(14), 590, yy(14), GREEN, 2, 'stroke-dasharray="7 5"')]
body += [f'<rect x="596" y="{yy(22)}" width="14" height="{12*19}" fill="{STRAW}" stroke="{GOLD}"/>']+[line(596, y, 610, y+7, GOLD, 1.2) for y in range(int(yy(22))+4, int(yy(10))-6, 9)]
body += [line(225, yy(22)-8, 225, yy(8)+4, BLUE, 2.4)]
save('3-straw.svg', W, H, body+dots(50, 50, yy, 10), 'From the fourth bell on all marks lie between 12 and 16, and all marks lie between 10 and 22')

# the play on paper
W, H = 620, 210
body = [f'<rect x="{x}" y="92" width="150" height="26" fill="{c}" opacity=".25"/>' for x, c in ((160, BLUE), (310, RED))]
body += [line(60, 118, 560, 118, INK, 2)]+[line(60+25*i, 118, 60+25*i, 127 if i % 2 else 132, INK, 1.2) for i in range(21)]
body += [f'<rect x="{x-12}" y="118" width="24" height="60" fill="{WOOD}" stroke="{INK}"/>' for x in (235, 385)]+[line(310, 60, 310, 136, INK, 2, 'stroke-dasharray="6 5"')]
body += [f'<circle cx="{60+25*(door(n)-5)*1.0:.1f}" cy="{84 if n < 5 else 58}" r="10" fill="{LAMP}" stroke="{INK}"/>'+text(60+25*(door(n)-5), (84 if n < 5 else 58)+5, str(n), 13) for n in range(1, 6)]
save('play-still.svg', W, H, body, 'A ruler with two planks, the middle between them, and a coin for the boat at five bells')
