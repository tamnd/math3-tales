"""The pictures of A1 8.5: the crooked starting sail, the same number twice, two streets that become one."""
from math import cos, pi, sin

from kit import *


def sail(xl, yl, xr, yr, drop, n=9, o=18):
    """A striped sail that hangs from a bar between (xl, yl) and (xr, yr)."""
    g = ''
    for i in range(n):
        p, q = i/n, (i+1)/n
        x1, x2 = xl+(xr-xl)*p, xl+(xr-xl)*q
        y1, y2 = yl+(yr-yl)*p, yl+(yr-yl)*q
        g += f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} L{x2:.1f} {y2+drop:.1f} L{x1:.1f} {y1+drop:.1f} Z" fill="{RED if i % 2 else "#fffaf0"}"/>'
    g += f'<path d="M{xl:.1f} {yl:.1f} L{xr:.1f} {yr:.1f} L{xr:.1f} {yr+drop:.1f} L{xl:.1f} {yl+drop:.1f} Z" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return g + line(xl-o, yl-o*(yr-yl)/(xr-xl), xr+o, yr+o*(yr-yl)/(xr-xl), WOOD, 8)


def hook(x, y, d):
    return f'<path d="M{x} {y-10} L{x+d*16} {y-10} L{x+d*16} {y} a7 7 0 0 {1 if d > 0 else 0} {-d*13} 3" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'

# ---- 1. the second winch at night, after three turns: left 20 feet, right 8 feet
F = 11.2; G = 366
b = ['<rect width="760" height="430" fill="#2b3a55"/>'] + [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((50, 40), (140, 80), (330, 30), (450, 54), (560, 26), (710, 60), (690, 170), (60, 170), (400, 90))]
b += ['<rect y="318" width="760" height="112" fill="#1d5066"/>', '<circle cx="118" cy="330" r="84" fill="#ffe59a" opacity=".22"/><circle cx="697" cy="300" r="40" fill="#ffe59a" opacity=".16"/>', f'<rect y="{G}" width="760" height="18" fill="#8d6b43"/>'] + [f'<rect x="{x}" y="{G+18}" width="14" height="50" fill="#6d5233"/>' for x in (40, 200, 360, 520, 690)]
for x in (228, 612): b += [line(x, G, x, 60, '#a98457', 11), f'<circle cx="{x}" cy="58" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>']
top = G-24*F
b += [hook(234, top, 1), hook(606, top, -1)]
yl, yr = G-20*F, G-8*F
b += [sail(272, yl, 568, yr, 62)]
b += [f'<path d="M397 318 L240 318 L228 62 L272 {yl:.1f}" fill="none" stroke="#6f93ff" stroke-width="3" stroke-linejoin="round"/>', f'<path d="M443 318 L600 318 L612 62 L568 {yr:.1f}" fill="none" stroke="#ef7a4d" stroke-width="3" stroke-linejoin="round"/>']
b += [line(380, G, 388, 312, WOOD, 8), line(460, G, 452, 312, WOOD, 8), line(372, 330, 468, 330, '#8a8a90', 6)]
for x, c, n in ((394, '#6f93ff', 5), (426, '#ef7a4d', 2)):
    b += [f'<rect x="{x}" y="314" width="28" height="32" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'] + [line(x+4+5*i, 315, x+4+5*i, 345, c, 3.8) for i in range(n)]
b += [f'<circle cx="{x}" cy="309" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="309" r="2.5" fill="{INK}"/>' for x, r in ((400, 8), (416, 8), (441, 8))]
b += [person('oliver', 62, G, .82, 1, 62), person('alice', 112, G, .82, 1, 20), person('sorrel', 168, G, .84, 1, 38), f'<rect x="203" y="282" width="13" height="18" rx="3" fill="#ffe59a" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="676" y="326" width="42" height="40" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(676, 338, 718, 338, INK, 2), line(676, 354, 718, 354, INK, 2), cat(694, 327, .6, look=-1)]
save('1-sail.svg', 760, 430, b, 'A pier at night: a striped sail hangs from a bar between two masts, the left end far too high and the right end far too low; below it stands a small winch with two drums')

# ---- 2. the same number twice: the winch before and after the storm
b = []; R, u = 74, .30
for ox, m in ((170, 0), (500, 1)):
    oy = 158
    b += [f'<rect x="{ox-150}" y="14" width="300" height="288" rx="10" fill="#fff" stroke="{SOFT}"/>', line(ox-140, oy, ox+140, oy, '#ddd5c0', 1.5), line(ox, 24, ox, 292, '#ddd5c0', 1.5), f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="none" stroke="#cdbb95" stroke-width="1.5" stroke-dasharray="4 4"/>']
    for k in range(16):
        x, y = cos(k*pi/8), sin(k*pi/8)
        p, q = 2*x+m*y, 2*y
        keeps = abs(p*y-q*x) < 1e-9
        c = BLUE if keeps else '#a9a395'
        b += [line(ox, oy, ox+R*x, oy-R*y, '#cfdafc' if keeps else '#efeadd', 2), arrow(ox+R*x, oy-R*y, ox+R*(x+u*p), oy-R*(y+u*q), c, 3.4 if keeps else 2.4, 9)]
    for i, row in enumerate(((2, m), (0, 2))):
        b += [text(ox-26+52*j, 334+26*i, str(v), 21, RED if (i, j) == (0, 1) and m else INK) for j, v in enumerate(row)]
    b += [f'<path d="M{ox+s*42} 314 Q{ox+s*56} 341 {ox+s*42} 368" fill="none" stroke="{INK}" stroke-width="2"/>' for s in (-1, 1)]
b += [arrow(312, 341, 358, 341, SOFT, 4, 13)]
save('2-before-after.svg', 670, 380, b, 'Two circles with sixteen arrows. For the machine 2, 0, 0, 2 every arrow points straight out. For the machine 2, 1, 0, 2 only the two arrows on the level line do')

# ---- 3. two streets that become one, each row to its own true scale
b = []; x0, W = 60, 560
for k, y in ((10, 96), (100, 196)):
    s = W/k
    b += [line(x0-24, y, x0+W+40, y, '#aebfef', 7), line(x0-24, y+24*s/W, x0+W+40, y-s*(W+40)/W, '#e9b7a2', 7 if k == 10 else 3)]
    b += [arrow(x0, y, x0+W, y-s, RED, 3.4 if k == 10 else 2.4, 12 if k == 10 else 9)]
    yb = y-s-13 if k == 10 else y-20
    b += [arrow(x0+W, yb, x0+s, yb, BLUE, 3, 11), text(x0+W/2, yb-9, f'−{k-1}', 19, BLUE)]
    b += [f'<circle cx="{x0+s:.1f}" cy="{y-s:.1f}" r="5.5" fill="{GREEN}" stroke="#fff" stroke-width="1.5"/>', f'<circle cx="{x0}" cy="{y}" r="4.5" fill="{INK}"/>', text(x0+W+56, y-s-4 if k == 10 else y-8, '1', 19, RED)]
    b += [text(26, y+36, f'2 + 1/{k}', 15, RED, 'start')]
b += [line(x0-24, 288, x0+W+40, 288, '#aebfef', 7), f'<circle cx="{x0}" cy="288" r="4.5" fill="{INK}"/>', text(26, 324, '2', 15, INK, 'start')]
save('3-streets.svg', 700, 340, b, 'Three maps. With 2.1 the two streets make a narrow wedge, and one foot on each drum lives at 1 and minus 9. With 2.01 the wedge is as thin as a line, and the house number is minus 99. With 2 there is one street')

# ---- the still picture for the play: the load of one foot on each drum after three turns
def stage(l, r):
    f, g = 9.4, 290
    b = [f'<rect width="640" height="320" fill="#f6f1e4"/><rect y="{g}" width="640" height="14" fill="#8d6b43"/>']
    for x, d in ((150, 1), (490, -1)): b += [line(x, g, x, 30, '#a98457', 9), hook(x+4*d, g-24*f, d)]
    b += [line(168, g-24*f, 472, g-24*f, GREEN, 1.6, 'stroke-dasharray="6 6"'), text(106, g-24*f+6, '24', 17, GREEN)]
    b += [sail(190, g-l*f, 450, g-r*f, 44), line(190, g-l*f, 150, 30, BLUE, 2.5), line(450, g-r*f, 490, 30, RED, 2.5)]
    return b+[text(106, g-l*f+6, str(l), 19, BLUE), text(534, g-r*f+6, str(r), 19, RED)]


save('play-still.svg', 640, 320, stage(20, 8), 'The sail between two masts with the left end at 20 feet and the right end at 8 feet; both must stop at 24 feet')
