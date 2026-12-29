"""The pictures of A1 8.6: the wind table under the roof, one tick and two ticks, three fates of a gust, the still of the play."""
from math import cos, hypot, pi, sin

from kit import *


def vane(x, y, s, look, c=INK):
    """The arrow on the roof; look is 1 for east and -1 for west."""
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})">' + line(-40, 0, 30, 0, c, 5)
            + f'<path d="M26 -10 L48 0 L26 10 Z" fill="{c}"/><path d="M-30 0 L-46 -13 L-60 -13 L-46 0 L-60 13 L-46 13 Z" fill="{c}"/></g>')


def spiral(x, y, r, a, b, n, c, dot=5, limit=9.0):
    """n ticks of the gust that starts in the east; (x, y) is the middle and r is one step."""
    u, v, g, pts = 1.0, 0.0, '', []
    for _ in range(n+1):
        if hypot(u, v) > limit: break
        pts.append((x+r*u, y-r*v))
        u, v = a*u-b*v, b*u+a*v
    for i in range(len(pts)-1):
        g += arrow(*pts[i], *pts[i+1], c, 2, 8)
    return g + ''.join(f'<circle cx="{p:.1f}" cy="{q:.1f}" r="{dot}" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>' for p, q in pts)

# ---- 1. the professor's house, cut open
b = ['<rect width="760" height="450" fill="#f7dcc0"/>', '<circle cx="86" cy="196" r="26" fill="#f0a35a"/>', '<rect y="206" width="760" height="70" fill="#8fbccb"/>', '<path d="M0 276 C180 250 420 262 760 246 L760 450 L0 450 Z" fill="#a9bf8d"/>']
for x, y, c in ((34, 214, 0), (66, 218, 2), (100, 213, 3), (134, 220, 1), (168, 214, 5), (200, 219, 4)): b.append(boat(x, y, HULL[c], .34))
b += ['<path d="M212 186 L470 66 L728 186 Z" fill="#c2583a"/>', f'<rect x="240" y="186" width="460" height="234" fill="#fff4de" stroke="{INK}" stroke-width="2"/>', f'<path d="M262 184 L470 88 L678 184 Z" fill="#fff4de" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="590" y="74" width="34" height="68" fill="#b5533a" stroke="{INK}" stroke-width="2"/>']
b += [line(262, 184, 678, 184, WOOD, 5)]
b += [line(462, 330, 462, 40, '#6f93ff', 4), line(478, 330, 478, 40, '#ef7a4d', 4), vane(470, 38, .95, -1)]
b += [f'<ellipse cx="470" cy="40" rx="86" ry="17" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 6"/>', arrow(420, 54, 434, 56, INK, 1.6, 10)]
b += [f'<ellipse cx="470" cy="336" rx="96" ry="24" fill="#cfe3ea" stroke="{WOOD}" stroke-width="7"/>', f'<ellipse cx="470" cy="336" rx="60" ry="14" fill="none" stroke="{INK}" stroke-dasharray="4 4"/>', '<path d="M392 330 C410 318 420 336 440 326 C430 344 410 346 392 330 Z" fill="#bcd0a4"/>', line(410, 356, 398, 418, WOOD, 8), line(530, 356, 542, 418, WOOD, 8), line(470, 362, 470, 418, WOOD, 8)]
b += [line(462, 326, 412, 336, '#6f93ff', 3), line(478, 326, 412, 336, '#ef7a4d', 3), f'<circle cx="410" cy="336" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>']
for x in (560, 612): b.append(line(x, 250, x+46, 250, WOOD, 5)); b += [f'<circle cx="{x+8+15*i}" cy="241" r="6.5" fill="{(RED, GREEN, GOLD)[i]}"/>' for i in range(3)]
b += [f'<rect x="286" y="222" width="58" height="50" fill="#f7dcc0" stroke="{INK}" stroke-width="3"/>', '<rect x="288" y="252" width="54" height="18" fill="#8fbccb"/>', boat(306, 252, HULL[0], .24), boat(326, 254, HULL[1], .24), line(315, 222, 315, 272, INK, 2)]
b += [person('sorrel', 278, 420, .98, 1, 48), person('oliver', 334, 420, .98, 1, 8), person('alice', 596, 420, .98, -1, 14), person('abel', 652, 420, .98, -1, -30)]
b += [cat(520, 320, .62, look=-1)]
save('1-house.svg', 760, 450, b, "The professor's house cut open: a round wind table with a brass button, two rods from the button up to an arrow on the roof, the children, Sorrel, the professor and the cat; small sails wait at sea")

# ---- 2. one tick and two ticks
b = []
for x, n in ((190, 1), (570, 2)):
    b += [f'<circle cx="{x}" cy="180" r="140" fill="#e6f1f5" stroke="{WOOD}" stroke-width="6"/>', line(x-128, 180, x+128, 180, SOFT, 1.5), line(x, 52, x, 308, SOFT, 1.5)]
    for deg, c in ((0, BLUE), (55, RED)):
        t = radians(deg); u = radians(deg+90*n); R = 100
        b.append(arrow(x, 180, x+R*cos(t), 180-R*sin(t), c, 4, 14))
        b.append(f'<g opacity=".55">{arrow(x, 180, x+R*cos(u), 180-R*sin(u), c, 4, 14)}</g>')
        q = 34 if deg == 0 else 48; pts = [(x+q*cos(t+(u-t)*i/24), 180-q*sin(t+(u-t)*i/24)) for i in range(25)]
        b.append(f'<path d="M{" L".join(f"{p:.1f} {v:.1f}" for p, v in pts)}" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="4 4"/>' + arrow(*pts[-2], *pts[-1], c, 1.6, 9))
    for s, dx, dy in (('1', 120, 0), ('−1', -120, 0), ('i', 0, -120), ('−i', 0, 120)):
        b.append(text(x+dx, 180+dy+(-8 if dx else 5), s, 19, INK, 'middle', 'font-style="italic"' if 'i' in s else ''))
b += [f'<circle cx="{x+d}" cy="346" r="6" fill="{GOLD}" stroke="{INK}"/>' for x, ds in ((190, (0,)), (570, (-10, 10))) for d in ds]
save('2-twice.svg', 760, 366, b, 'Two round tables. On the left, one tick turns a blue and a red arrow by a quarter circle. On the right, two ticks turn both arrows straight round')

# ---- 3. three fates
b = []
for x, a, c, col, lab, n in ((130, 0, .6, GREEN, '0.6', 5), (380, .8, .6, BLUE, '1', 10), (630, .9, .6, RED, '1.08', 7)):
    b += [f'<circle cx="{x}" cy="142" r="122" fill="#e6f1f5" stroke="{WOOD}" stroke-width="5"/>', f'<circle cx="{x}" cy="142" r="70" fill="none" stroke="{INK}" stroke-dasharray="4 5"/>', f'<circle cx="{x}" cy="142" r="7" fill="none" stroke="{GREEN}" stroke-width="1.6"/>', spiral(x, 142, 70, a, c, n, col, 4.4, 1.7), text(x, 292, lab, 21, col)]
save('3-three-fates.svg', 760, 306, b, 'Three round tables. With the size 0.6 the button comes home on a square spiral, with the size 1 it stays on the circle, with the size 1.08 it goes out')

# ---- the still of the play: straight 0.8, across 0.6, three ticks
b = [f'<circle cx="320" cy="180" r="166" fill="#e6f1f5" stroke="{WOOD}" stroke-width="7"/>', f'<circle cx="320" cy="180" r="100" fill="none" stroke="{INK}" stroke-dasharray="5 6"/>', f'<circle cx="320" cy="180" r="10" fill="none" stroke="{GREEN}" stroke-width="2.4"/>', spiral(320, 180, 100, .5, .7, 4, BLUE, 6)]
b += [text(x, y, s, 19) for x, y, s in ((468, 186, 'E'), (172, 186, 'W'), (320, 40, 'N'), (320, 334, 'S'))]
for x, v, s in ((70, .5, 'a'), (570, .7, 'b')):
    t = pi*(1-v); b += [f'<circle cx="{x}" cy="180" r="36" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', line(x-24*cos(t), 180+24*sin(t), x+24*cos(t), 180-24*sin(t), INK, 6), text(x, 244, f'{v}', 19), text(x, 132, s, 19, INK, 'middle', 'font-style="italic"')]
save('play-still.svg', 640, 360, b, 'The wind table from above with a button that comes nearer to the middle at each tick, and two screws at 0.5 and 0.7')
