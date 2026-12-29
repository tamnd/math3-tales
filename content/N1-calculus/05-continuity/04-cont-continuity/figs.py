"""The pictures of N1 5.4: the wheel and the window, the finger at two places, and the way back through the house."""
from math import cos, radians, sin, sqrt

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, WATER, WALL, BRASS, GLOW = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#efe6d3', '#c79a2b', '#f3d98b'


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def wheel(x, y, r):
    b = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="{r*.18:.1f}"/>', f'<circle cx="{x}" cy="{y}" r="{r*.18:.1f}" fill="{INK}"/>']
    return b+[line(x, y, x+r*cos(radians(a)), y+r*sin(radians(a)), INK, r*.1) for a in range(20, 380, 60)]


def drum(x, y, r, h, c=BLUE, dy=.5):
    e = r*.22
    b = [f'<path d="M{x-r} {y-h} V{y} A{r} {e:.1f} 0 0 0 {x+r} {y} V{y-h} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
    b += [curve([(x-r+2*r*i/40, y-h*dy+e*(1-((i-20)/20)**2)**.5) for i in range(41)], c, 2.4)]
    return b+[f'<ellipse cx="{x}" cy="{y-h}" rx="{r}" ry="{e:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']


# 1: Oliver above, Alice at the open window below
W, H = 640, 350
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 150 H250 C330 150 350 300 430 304 H640 V350 H0 Z" fill="{SNOW}"/>', f'<path d="M250 150 C330 150 350 300 430 304 H640" fill="none" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M0 172 H96 V350 H0 Z" fill="{WATER}"/>', line(0, 172, 96, 172, INK, 1.6), f'<rect x="96" y="150" width="50" height="200" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="108" y="112" width="26" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
b += wheel(121, 96, 36)+[line(146, 150, 250, 150, INK, 1.6), person('oliver', 184, 143, .92, -1, 26)]
b += [f'<path d="M{x} 118 h15 v22 h{d*13} q{d*4} 10 0 11 h{-d*13-15 if d > 0 else 13} Z" fill="#6d4a33" stroke="{INK}" stroke-width="1.4"/>' if d > 0 else f'<path d="M{x} 118 h15 v33 h-28 q-4 -10 0 -11 h13 Z" fill="#6d4a33" stroke="{INK}" stroke-width="1.4"/>' for x, d in ((168, -1), (187, -1))]
b += [f'<rect x="222" y="96" width="5" height="54" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>', f'<rect x="206" y="72" width="38" height="32" fill="#fff" stroke="{INK}" stroke-width="1.4"/>']+[line(211, yy, 239, yy, INK, 1.3) for yy in (80, 88, 96)]
b += [f'<path d="M424 176 L532 112 L640 176 Z" fill="#8a5a4a" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="438" y="176" width="190" height="128" fill="{WALL}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<rect x="452" y="192" width="162" height="98" fill="{GLOW}" stroke="{INK}" stroke-width="1.6"/>', '<clipPath id="win"><rect x="453" y="193" width="160" height="96"/></clipPath><g clip-path="url(#win)">', person('alice', 496, 316, .92, 1, 40)]+drum(576, 286, 27, 70)+['</g>', line(452, 290, 614, 290, INK, 4)]
b += [f'<path d="M262 98 Q340 74 420 128" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="2 7" stroke-linecap="round"/>', arrow(414, 123, 426, 133, RED, 2.6, 11), text(346, 78, '3', 24, RED), f'<path d="M424 206 Q370 200 322 150" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-dasharray="2 7" stroke-linecap="round"/>', arrow(326, 155, 316, 143, BLUE, 2.6, 11), text(398, 176, '1.5', 22, BLUE)]
save('1-pond.svg', W, H, b, 'Oliver in large boots turns the wheel of a pond on a hill. Below him Alice sits at a window beside the drum with the pen')

# 2: the finger at two places
W, H = 640, 330
b = []
for x0, a, lo, hi, d, marks in ((54, 100, 90, 110, 3, (97, 100, 103)), (376, 0, 0, 1.2, .04, (0, 1))):
    w, top, bot = 244, 30, 270
    base = 10*sqrt(a)
    span = (-6, 6) if a else (-.8, 12)

    def X(x): return x0+w*(x-lo)/(hi-lo)
    def Y(v): return bot-(bot-top)*(v-span[0])/(span[1]-span[0])
    b += [f'<rect x="{x0}" y="{top}" width="{w}" height="{bot-top}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    y1, y2 = Y(2), min(bot, Y(-2) if a else Y(0))
    b += [f'<rect x="{x0}" y="{y1:.1f}" width="{w}" height="{y2-y1:.1f}" fill="{BLUE}" opacity=".18"/>', f'<rect x="{X(max(0, a-d)):.1f}" y="{top}" width="{X(a+d)-X(max(0, a-d)):.1f}" height="{bot-top}" fill="{BRASS}" opacity=".4"/>']
    b += [curve([(X(x), Y(10*sqrt(x)-base)) for x in [lo+(hi-lo)*(k/300)**2 for k in range(301)]], BLUE, 3.4), f'<circle cx="{X(a):.1f}" cy="{Y(0):.1f}" r="5.5" fill="{INK}"/>']
    b += [text(X(m), bot+24, str(m), 18) for m in marks]
    b += [arrow(x0+w+12, (y1+y2)/2, x0+w+12, y1, BLUE, 2.2, 8), arrow(x0+w+12, (y1+y2)/2, x0+w+12, y2, BLUE, 2.2, 8)] if a else [line(x0+w+7, y1, x0+w+17, y1, BLUE, 2.2), line(x0+w+7, y2, x0+w+17, y2, BLUE, 2.2), line(x0+w+12, y1, x0+w+12, y2, BLUE, 2.2)]
    b += [text(x0-8, Y(0)+6, '240' if a else '140', 16, INK, 'end')]
b += [line(376+244/1.2, 270, 376+244/1.2, 270-240*10.8/12.8, RED, 1.8, 'stroke-dasharray="4 5"'), f'<circle cx="{376+244/1.2:.1f}" cy="{270-240*10.8/12.8:.1f}" r="6" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(376+244/1.2-16, 270-240*10.8/12.8-10, '150', 18, RED, 'end'), text(396, 318, '0.04', 17), arrow(388, 303, 379, 286, INK, 1.6, 7)]
save('2-places.svg', W, H, b, 'Two windows on the same line. On the left it is flat, and a strip of three notches fits. On the right it rises steeply from nought, and only a very thin strip fits')

# 3: backwards through the house
W, H = 640, 270
b = []
for k, (x, c, s) in enumerate(((84, INK, '45 s'), (242, BRASS, '3'), (400, BLUE, '2 cm'), (558, RED, '4 mm'))):
    b += [f'<rect x="{x-62}" y="46" width="124" height="130" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', line(x-46, 214, x+46, 214, SOFT, 3), line(x-30, 214, x+30, 214, c, 8), f'<circle cx="{x}" cy="214" r="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(x, 250, s, 21)]
    if k: b += [arrow(x-66, 24, x-154, 24, GREEN, 3.4, 12)]
b += [f'<path d="M48 150 V116 Q48 106 56 106 V76 Q61 68 67 76 V100 V66 Q73 58 79 66 V100 V64 Q85 56 91 64 V102 V74 Q97 66 102 74 V118 L112 104 Q121 98 124 106 L108 142 Q104 158 92 162 H64 Q50 160 48 150 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>']
b += wheel(242, 111, 42)
b += [f'<path d="M346 122 q13 -12 27 0 t27 0 t27 0 t27 0 V168 H346 Z" fill="{WATER}" stroke="{INK}" stroke-width="1.6"/>', f'<ellipse cx="400" cy="118" rx="20" ry="8" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>', line(400, 110, 400, 54, INK, 1.6)]
b += drum(574, 160, 32, 88, RED)+[f'<rect x="504" y="110" width="13" height="10" fill="{INK}"/><path d="M517 112 L541 116 L517 120 Z" fill="{INK}"/>']
save('3-chain.svg', W, H, b, 'A hand, a wheel, the water and the pen. Arrows run from the pen back to the hand, and under each picture stands how near it has to stay')

# the play on paper: a drawn line and four strips
W, H = 620, 220
b = [f'<rect x="120" y="14" width="380" height="176" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', curve([(132+x*3.56, 178-15*sqrt(x)) for x in [100*(k/80)**2 for k in range(81)]], BLUE, 3.4)]
b += [f'<rect x="108" y="{y}" width="404" height="14" fill="#cfe0f3" stroke="{INK}" stroke-width="1.2"/>' for y in (54, 118)]+[f'<rect x="{x}" y="6" width="14" height="194" fill="{BRASS}" opacity=".85" stroke="{INK}" stroke-width="1.2"/>' for x in (206, 318)]
b += [f'<circle cx="{132+36*3.56:.1f}" cy="88" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', person('alice', 60, 206, .98, 1, 30), person('oliver', 560, 206, 1, -1, 24), cat(526, 212, .5, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
save('play-still.svg', W, H, b, 'A drawn line on a sheet with two strips of paper across it and two upright ones. In the window between them the line touches only the upright ones')
