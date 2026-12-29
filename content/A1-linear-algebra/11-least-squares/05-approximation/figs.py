"""The pictures of A1 11.5: the wheel with its six numbers, the waves in them, the two discs."""
import runpy
from pathlib import Path

from kit import *

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
ERRORS = S['ERRORS']
PI = 3.141592653589793


def dot(x, y, c, r=6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'


def sign(v):
    return f'{v:g}'.replace('-', '−')


# ---- 1. the wheel from above, the telescope across it, the numbers outside
CX, CY, R = 380, 214, 140
b = [f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="16"/>', f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#7d8790" stroke-width="10"/>']
for k, e in enumerate(ERRORS):
    a = PI/2-k*PI/3
    c, s = cos(a), sin(a)
    b += [line(CX, CY, CX+(R-8)*c, CY-(R-8)*s, '#7d8790', 9)]
    b += [f'<circle cx="{CX+(R-30)*c:.1f}" cy="{CY-(R-30)*s:.1f}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', text(CX+(R-30)*c, CY-(R-30)*s+5, k+1, 15)]
    r = R+36+(10 if k in (1, 2, 4, 5) else 0)
    b += [text(CX+r*c, CY-r*s+11, sign(e), 32, RED if e > 0 else BLUE)]
b += [f'<g transform="translate({CX} {CY}) rotate(-58)"><rect x="-70" y="-17" width="126" height="34" rx="5" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="56" y="-22" width="20" height="44" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="-88" y="-9" width="18" height="18" fill="{INK}"/></g>']
b += [f'<path d="M{CX-7} {CY-R-9} h14 l-7 17 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>']                 # the brass nail
b += [line(24, 424, 736, 424, SOFT, 2), person(('abel', dict(coat='#dfe6e4', hair='#4a3a2c', h=158)), 90, 422, 1.15, 1, 24), f'<path d="M70 246 L73 214 L107 214 L110 246 Z" fill="{INK}"/>', line(58, 247, 124, 247, INK, 5), person('oliver', 664, 422, 1.15, -1, 10)]
b += [line(588, 312, 634, 338, WOOD, 6), f'<rect x="572" y="296" width="26" height="24" rx="3" transform="rotate(30 585 308)" fill="#7d8790" stroke="{INK}" stroke-width="1.5"/>', cat(182, 422, .8, look=1)]
save('1-wheel.svg', 760, 440, b, 'A wheel with six spokes seen from above, a telescope across it. Beside the spokes stand 7, 2, −2, −1, −2 and 2. Oliver holds a hammer')

# ---- 2. the waves
X = lambda t: 70+104*t
Y = lambda v: 212-22*v
curve = lambda f, c, w, extra='': '<path d="M' + ' L'.join(f'{X(t/20):.1f} {Y(f(t/20*PI/3)):.1f}' for t in range(0, 121)) + f'" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'
b = [f'<rect x="24" y="18" width="712" height="334" rx="10" fill="#fff" stroke="{SOFT}"/>', *[line(X(k), 34, X(k), 336, '#ece5d4', 1.5) for k in range(7)], line(56, Y(0), 712, Y(0), INK, 1.5)]
b += [curve(lambda t: 1, GOLD, 4), curve(lambda t: 4*cos(t), BLUE, 4), curve(lambda t: 2*cos(2*t), GREEN, 4), curve(lambda t: 1+4*cos(t)+2*cos(2*t), INK, 2.5, 'stroke-dasharray="3 6" stroke-linecap="round"')]
b += [dot(X(k), Y(ERRORS[k % 6]), RED, 9) for k in range(7)]
b += [text(X(k)+(-19 if k in (2, 5, 6) else 18), Y(ERRORS[k % 6])+((-10) if ERRORS[k % 6] > 0 else 26), sign(ERRORS[k % 6]), 21, RED) for k in range(7)]
b += [text(X(k), 372, k % 6+1, 17) for k in range(7)]
b += [text(44, Y(1)+6, 1, 18, '#a87a16'), text(44, Y(4)+6, 4, 18, BLUE), text(44, Y(2)+6, 2, 18, GREEN)]
save('2-waves.svg', 760, 386, b, 'Six red dots at 7, 2, −2, −1, −2, 2. A wave of height 4 goes once round, a wave of height 2 goes twice round, and a level line stands at 1. Together they run through all the dots')

# ---- 3. two discs that turn beside their middle, each with a flat rod on top
b = []
for cx, r, off, c, turns in ((210, 84, 30, BLUE, 1), (548, 60, 15, GREEN, 2)):
    cy = 226
    b += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>', *[f'<circle cx="{cx}" cy="{cy}" r="{r-q}" fill="none" stroke="#9a7848" stroke-width="1.5"/>' for q in (16, 32, 46) if r > q]]
    b += [dot(cx, cy, '#fff', 4), f'<circle cx="{cx}" cy="{cy+off}" r="9" fill="{INK}"/>', line(cx, cy, cx, cy+off, RED, 4)]
    b += [text(cx+16, cy+off/2+8, 4 if turns == 1 else 2, 24, '#fff', 'start')]
    b += [f'<rect x="{cx-58}" y="{cy-r-13}" width="116" height="12" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', line(cx, cy-r-13, cx, 60, INK, 7), arrow(cx+26, 104 if turns == 1 else 116, cx+26, 62, c, 4, 11), arrow(cx+26, 78, cx+26, 108 if turns == 1 else 122, c, 4, 11)]
    for q in range(turns):
        rr = r+18+15*q
        b += [f'<path d="M{cx+rr*cos(.5):.1f} {cy-rr*sin(.5):.1f} A{rr} {rr} 0 0 1 {cx+rr*cos(-1.1):.1f} {cy-rr*sin(-1.1):.1f}" fill="none" stroke="{c}" stroke-width="4"/>', f'<g transform="translate({cx+rr*cos(-1.1):.1f} {cy-rr*sin(-1.1):.1f}) rotate({90+63})"><path d="M10 0 L-6 -8 L-6 8 Z" fill="{c}"/></g>']
    b += ['<path d="M' + ' L'.join(f'{cx-100+200*t/80:.1f} {372+(24 if turns == 1 else 12)*cos(turns*2*PI*t/80):.1f}' for t in range(81)) + f'" fill="none" stroke="{c}" stroke-width="4"/>', line(cx-106, 372, cx+106, 372, SOFT, 1.5)]
b += [person(('bernard', dict(coat='#5f7480', hair='#8d8a86')), 380, 400, 1.3, -1, 30)]
save('3-discs.svg', 760, 412, b, 'Two wooden discs, each with a rod on top. The hole of the first is 4 off the middle and it turns once. The hole of the second is 2 off the middle and it turns twice. Below them are the two waves that the rods make. Frederick stands between them')

# ---- the still picture of the play: six bars
b = [line(40, 220, 600, 220, INK, 2)]
for k, e in enumerate(ERRORS):
    x = 85+94*k
    b += [f'<rect x="{x-26}" y="{220-24*max(e, 0)}" width="52" height="{24*abs(e)}" fill="{RED if e > 0 else BLUE}"/>', text(x, 220-24*e-10 if e > 0 else 220-24*e+28, sign(e), 24), text(x, 318, k+1, 18, '#8d8a86')]
b += [text(560, 66, '66', 40)]
save('play-still.svg', 640, 330, b, 'Six bars for the six spokes: 7, 2, −2, −1, −2 and 2. The sum of the squares is 66')
