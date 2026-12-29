"""The pictures of N1 5.6: the two sheets of the exact pen, the noon of Saturday, and the parcel in the snow."""
from math import cos, gcd, pi, sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

SNOW, STONE, WALL, BRASS, NIGHT = '#f6f8fa', '#b9b6ad', '#efe6d3', '#c79a2b', '#34435e'
KEEPER = ('bernard', dict(coat='#4b6472', hair='#cfc8b8', h=138))
INSPECTOR = ('clara', dict(coat='#3a3f4f', hair='#6d5a4a', h=114))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def dot(x, y, r, c=BLUE, edge='none'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="1.6"/>'


def sheet(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'


def stove(x, y):
    """The iron stove with fire; (x, y) is the middle of its foot."""
    return [f'<rect x="{x-33}" y="{y-100}" width="66" height="100" rx="5" fill="#55585c" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{x-21}" y="{y-66}" width="42" height="28" fill="#e8a03a" stroke="{INK}"/>', f'<path d="M{x-14} {y-38} q4 -16 9 -8 q5 -14 9 -2 q6 -8 9 10 Z" fill="{RED}"/>']


FR = [(p, q) for q in range(1, 41) for p in range(q+1) if gcd(p, q) == 1]

# 1: setting one, two lines at once, and a short piece under the glass
W, H = 640, 270
L, R, T, B = 60, 410, 30, 222
b = [sheet(L-16, T-14, R-L+32, B-T+28)]
b += [dot(L+(R-L)*p/q, T+10, 1.7) for p, q in FR]
b += [dot(L+(R-L)*(k+.5+.2*sin(9*k))/110, B-10, 1.7) for k in range(110)]
b += [text(L-24, T+16, '1', 18, INK, 'end'), text(L-24, B-4, '0', 18, INK, 'end'), text(L, 260, '11', 17), text(R, 260, '12', 17)]
gx, gy, gr, sx = 536, 126, 88, 262
b += [f'<rect x="{sx-7}" y="{T-4}" width="14" height="{B-T+8}" fill="{GOLD}" opacity=".35" stroke="{INK}" stroke-width="1"/>', line(sx+7, T-4, gx-gr*.6, gy-gr*.8, INK, 1.2, 'stroke-dasharray="4 4"'), line(sx+7, B+4, gx-gr*.6, gy+gr*.8, INK, 1.2, 'stroke-dasharray="4 4"')]
b += [line(gx+56, gy+66, gx+84, gy+100, WOOD, 11), f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="#fffaf0" stroke="{INK}" stroke-width="4"/>']
b += [dot(gx+x, gy-46, 3) for x in (-66, -52, -44, -31, -17, -8, 3, 19, 28, 41, 55, 67)]+[dot(gx+x, gy+46, 3) for x in (-59, -48, -37, -24, -12, -3, 11, 23, 35, 48, 61)]
save('1-one.svg', W, H, b, 'A sheet from eleven to twelve with a dotted line at the height one and a dotted line at the height nought. A glass over a short piece shows that both lines are in it')

# 2: setting two, with the ruler at a fifth and the cross at the root of a half
W, H = 640, 380
L, R, T, B = 66, 606, 26, 336


def X(t): return L+(R-L)*t


def Y(v): return B-(B-T-14)*v


r = X(sqrt(.5)); two = (R-L)*2/60
b = [sheet(L-14, T-12, R-L+28, B-T+18), f'<rect x="{r-two:.1f}" y="{T-12}" width="{2*two:.1f}" height="{B-T+18}" fill="{GOLD}" opacity=".32"/>']
b += [f'<rect x="{L-24}" y="{Y(.2)-5:.1f}" width="{R-L+48}" height="14" fill="{WOOD}" opacity=".75" stroke="{INK}" stroke-width="1.2"/>']
b += [dot(X(p/q), Y(1/q), 2.6 if q < 12 else 1.8) for p, q in FR if q > 4]
b += [line(X(0), B, X(1), B, BLUE, 1.6, 'stroke-dasharray="1.500 3"')]
b += [dot(X(p/q), Y(1/q), 5.2, GREEN, INK) for p, q in FR if q < 5]
b += [line(r-7, B-7, r+7, B+7, RED, 3.4), line(r-7, B+7, r+7, B-7, RED, 3.4)]
b += [text(L-30, Y(v)+6, s, 17, INK, 'end') for v, s in ((1, '1'), (.5, '½'), (0, '0'))]+[text(L-30, Y(.2)+12, '⅕', 19, INK, 'end')]
b += [text(X(t), 366, s, 17) for t, s in ((0, '11'), (.5, '11:30'), (1, '12'))]+[text(r, 366, '√½', 18, RED)]
save('2-two.svg', W, H, b, 'Dots over the fractions of an hour, high over the half and lower and lower over the others. A ruler lies at one fifth and seven dots stand above it. In a narrow strip around a red cross no dot reaches the ruler')

# 3: Saturday, noon
W, H = 640, 340
F = 300
b = [f'<rect width="{W}" height="{F}" fill="{WALL}"/>', f'<rect y="{F}" width="{W}" height="{H-F}" fill="{STONE}"/>', line(0, F, W, F, INK, 1.8)]
b += [f'<rect x="34" y="46" width="70" height="84" fill="#dce6ee" stroke="{INK}" stroke-width="2"/>', line(69, 46, 69, 130, INK, 1.6), line(34, 88, 104, 88, INK, 1.6)]
b += [f'<circle cx="286" cy="78" r="32" fill="#fff" stroke="{INK}" stroke-width="2.4"/>', line(286, 78, 286, 55, INK, 3.2), line(286, 78, 286, 50, INK, 1.6)]+[line(286+27*sin(k*pi/6), 78-27*cos(k*pi/6), 286+30*sin(k*pi/6), 78-30*cos(k*pi/6), INK, 1.6) for k in range(12)]
b += [person(KEEPER, 50, F, 1, 1), person('alice', 104, F, 1, 1), person('oliver', 154, F, 1, 1), person('abel', 210, F, 1, 1)]
b += [person(INSPECTOR, 316, F, 1, 1, 18), f'<circle cx="368" cy="209" r="8.500" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', line(368, 209, 368, 203, INK, 1.4)]
x, y, rr, h = 462, 276, 56, 138
e = rr*.22


def on(t, v): return x+rr*t, y-v+e*(1-t*t)**.5


b += [f'<rect x="{x-48}" y="{y+6}" width="96" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', f'<path d="M{x-rr} {y-h} V{y} A{rr} {e:.1f} 0 0 0 {x+rr} {y} V{y-h} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
b += [curve([on(-1+k*.8/20, 44+3*sin(k/4)) for k in range(21)], BLUE, 3), curve([on(.2+k*.8/20, 78+3*sin(k/5)) for k in range(21)], BLUE, 3)]
b += [line(on(0, h)[0], on(0, h)[1], x, on(0, 0)[1], BRASS, 3)]
b += [f'<ellipse cx="{x}" cy="{y-h}" rx="{rr}" ry="{e:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', cat(x+2, y-h+3, 1.02, INK, -1)]
b += [arrow(on(.42, 48)[0], on(.42, 48)[1], on(.42, 73)[0], on(.42, 73)[1], RED, 2.4, 8), text(on(.68, 54)[0], on(.68, 54)[1]+2, '8', 20, RED)]
px, py = x+rr, on(1, 78+3*sin(4))[1]
b += [f'<path d="M{px} {py:.1f} l16 -5 v10 Z" fill="{INK}"/><rect x="{px+16}" y="{py-6:.1f}" width="14" height="12" fill="{INK}"/>']
b += [f'<rect x="578" y="0" width="16" height="{F-100}" fill="#55585c"/>']+stove(586, F)
save('3-noon.svg', W, H, b, 'Four people stand along the wall and a small woman looks at her watch. A black cat sits on the lid of the drum beside the stove, and the line on the drum has gone up by a step')

# 4: Saturday evening
W, H = 640, 340
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>']+[dot(x, y, 1.5, '#fff') for x, y in ((40, 40), (96, 84), (150, 30), (214, 66), (262, 24), (330, 48), (600, 30), (26, 120))]
b += [f'<path d="M150 292 L330 150 L420 96 L500 40 L560 66 L640 24 V340 H150 Z" fill="#8a97ad" stroke="{INK}" stroke-width="1.6"/>', curve([(300, 262), (352, 236), (330, 212), (392, 188), (372, 164), (430, 142), (424, 122), (462, 108), (470, 88), (500, 76)], '#dfe5ee', 3, 'stroke-dasharray="7 6"')]
b += [f'<path d="M440 132 v-16 l12 -11 l12 11 v16 Z" fill="{INK}"/>', f'<rect x="448" y="118" width="8" height="8" fill="{NIGHT}" stroke="#8a97ad" stroke-width="1"/>']
b += [f'<path d="M0 262 Q160 246 320 266 T640 258 V340 H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<rect x="0" y="92" width="96" height="190" fill="#b99b78" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 60 L116 92 V104 H0 Z" fill="#8a5a4a" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="22" y="142" width="46" height="50" fill="#f2c65a" stroke="{INK}" stroke-width="2"/>', line(45, 142, 45, 192, INK, 1.6), line(22, 167, 68, 167, INK, 1.6)]
b += [f'<circle cx="299" cy="206" r="58" fill="{GOLD}" opacity=".28"/>']
b += [f'<path d="M168 306 V222 L212 218 V306 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M128 314 Q156 292 190 302 Q226 290 252 314 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="150" y="232" width="80" height="34" rx="2" fill="#e9d6b0" stroke="{INK}" stroke-width="1.6" transform="rotate(-3 190 249)"/>', text(190, 257, '4096', 25, INK, 'middle', 'transform="rotate(-3 190 249)"')]
b += [person('alice', 344, 318, 1.05, -1, 20), line(303, 233, 303, 210, INK, 2), f'<rect x="293" y="208" width="20" height="27" rx="3" fill="#ffe08a" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M291 208 L303 197 L315 208 Z" fill="{INK}"/>']
b += [person('oliver', 420, 318, 1.05, 1, -8), f'<rect x="440" y="238" width="62" height="42" fill="#b88a58" stroke="{INK}" stroke-width="1.8"/>', line(471, 238, 471, 280, PAPER, 2.4), line(440, 259, 502, 259, PAPER, 2.4), f'<path d="M471 238 q-14 -14 -16 -3 q2 6 16 3 q14 -14 16 -3 q-2 6 -16 3" fill="none" stroke="{PAPER}" stroke-width="2.4"/>']
b += [cat(556, 318, .8, INK, -1)]
save('4-stake.svg', W, H, b, 'Night and snow in front of the house. Alice holds a lantern beside a wooden stake with the number 4096, and Oliver carries a parcel with a cord. High up on the slope stands a dark hut')

# the play on paper: a line of twelve centimetres, a ruler and a finger
W, H = 620, 240
L, R, B = 40, 460, 196


def Y(v): return B-300*v


b = [sheet(18, 14, 464, 204), line(L, B, R, B, INK, 2)]+[line(L+(R-L)*k/12, B, L+(R-L)*k/12, B+7, INK, 1.4) for k in range(13)]
b += [f'<rect x="8" y="{Y(.2)-7:.1f}" width="484" height="17" fill="{WOOD}" opacity=".8" stroke="{INK}" stroke-width="1.3"/>']
b += [dot(L+(R-L)*p/q, Y(1/q), 5.5 if q < 5 else 4, GREEN if q < 5 else BLUE, INK) for p, q in FR if 1 < q < 13]
fx = L+(R-L)*.585
b += [f'<path d="M{fx-9} 238 V{B+13} Q{fx-9} {B+3} {fx} {B+3} Q{fx+9} {B+3} {fx+9} {B+13} V238 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.6"/>', arrow(fx, 100, L+(R-L)/2+9, 100, RED, 2.4, 8), line(fx, 92, fx, B-2, RED, 1.6, 'stroke-dasharray="4 4"')]
b += [person('oliver', 536, 226, 1, -1, 12), person('alice', 586, 226, 1, -1, 34)]
save('play-still.svg', W, H, b, 'A line of twelve centimetres with dots over the halves, thirds and so on. A ruler lies across it, and a finger stands on the line. An arrow goes from the finger to the nearest dot above the ruler')
