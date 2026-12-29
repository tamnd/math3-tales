"""The pictures of N1 5.5: the drawer with three broken sheets, the rain barrel, Wednesday's shift and the drum on its spring."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WATER, WALL = '#8fb3cf', '#efe6d3'
KEEPER = ('bernard', dict(coat='#4b6472', hair='#cfc8b8', h=138))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def dot(x, y, full=True, r=5.5, c=BLUE):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c if full else PAPER}" stroke="{c}" stroke-width="2.4"/>'


def sheet(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'


def drum(x, y, r, h, line_at, c=BLUE):
    """An upright drum; (x, y) is the middle of its foot, and the line stands line_at above the foot."""
    e = r*.22
    g = [f'<path d="M{x-r} {y-h} V{y} A{r} {e:.1f} 0 0 0 {x+r} {y} V{y-h} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', curve([(x-r+2*r*i/40, y-line_at+e*(1-((i-20)/20)**2)**.5) for i in range(41)], c, 2.6)]
    return g+[f'<ellipse cx="{x}" cy="{y-h}" rx="{r}" ry="{e:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']


# 1: the director behind his table, and three sheets from the drawer
W, H = 640, 330
b = [f'<rect x="0" y="282" width="{W}" height="48" fill="{WALL}"/>', line(0, 282, W, 282, INK, 1.6)]
for k, x in enumerate((24, 230, 436)):
    b += [sheet(x, 20, 180, 128), line(x+90, 20, x+90, 148, SOFT, 1.6)]
    m = x+90
    if k == 0: b += [curve([(x+6, 96), (m-7, 96)], BLUE, 3.4), curve([(m+7, 96), (x+174, 96)], BLUE, 3.4), dot(m, 96, False), dot(m, 46)]
    if k == 1: b += [curve([(x+6, 112), (m, 112)], BLUE, 3.4), curve([(m+7, 60), (x+174, 60)], BLUE, 3.4), dot(m, 112), dot(m, 60, False)]
    if k == 2: b += [curve([(m+s*t, 136-460/t) for t in [84*.97**i for i in range(200)] if t > 3.95], BLUE, 3.4) for s in (-1, 1)]
b += [person('oliver', 320, 282, 1.02, 1, 34)]
b += [f'<rect x="188" y="222" width="264" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>', line(206, 235, 206, 300, INK, 5), line(434, 235, 434, 300, INK, 5)]
b += [f'<rect x="386" y="200" width="24" height="22" rx="3" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/><rect x="392" y="191" width="12" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>', f'<rect x="214" y="215" width="78" height="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>']
b += [person(KEEPER, 96, 300, 1, 1, 14), person('alice', 530, 300, 1, -1, 30), f'<path d="M490 236 h-22 v26 h22 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', curve([(469, 254), (478, 254)], BLUE, 2), curve([(479, 243), (489, 243)], BLUE, 2)]
save('1-drawer.svg', W, H, b, 'Three broken sheets hang on the wall behind Oliver at his table. One has a dot at the wrong height, one a step, and on one the line leaves the paper at the top')

# 2: the rain barrel and its line
W, H = 640, 320
b = [f'<path d="M40 96 Q24 190 44 280 H176 Q196 190 180 96 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M33 148 H187 M33 226 H187" stroke="{INK}" stroke-width="6"/>', f'<ellipse cx="110" cy="96" rx="70" ry="15" fill="{WATER}" stroke="{INK}" stroke-width="1.8"/>']
b += [f'<path d="M20 20 H186 L200 34 H20 Z" fill="#8a5a4a" stroke="{INK}" stroke-width="1.5"/>', f'<path d="M96 48 l14 -7 l13 8 l-3 15 l-17 3 Z" fill="#e4eef4" stroke="{INK}" stroke-width="1.5"/>', line(100, 38, 100, 35, INK, 1.4), line(110, 36, 110, 34, INK, 1.4), line(120, 40, 120, 35, INK, 1.4), line(10, 280, 210, 280, INK, 1.8)]
L, R, T, B = 268, 578, 26, 280
b += [sheet(L, T, R-L, B-T), text(L-9, T+8, '100', 17, INK, 'end'), text(L-9, B+3, '0', 17, INK, 'end')]


def Y(h): return B-(B-T)*h/100


h, x = 21, L+4
for w, slope, jump in ((78, 3, 12), (66, 4, 5), (88, 2, 19), (70, 6, 0)):
    b += [curve([(x+w*i/20, Y(h+slope*i/20)) for i in range(21)], BLUE, 3.4)]
    x += w; h += slope
    if jump:
        b += [line(x, Y(h)-6, x, Y(h+jump)+6, RED, 1.8, 'stroke-dasharray="3 5"'), dot(x, Y(h), True, 4.6), dot(x, Y(h+jump), False, 4.6)]
        b += [line(x, Y(h), R+22, Y(h), SOFT, 1.2), line(x, Y(h+jump), R+22, Y(h+jump), SOFT, 1.2), f'<rect x="{R+12}" y="{Y(h+jump):.1f}" width="14" height="{Y(h)-Y(h+jump):.1f}" fill="{RED}" stroke="{INK}" stroke-width="1"/>', text(R+45, (Y(h)+Y(h+jump))/2+6, str(jump), 18, RED)]
        h += jump
b += [text(L+(R-L)*(k+.5)/7, 302, str(k+1), 16) for k in range(7)]
save('2-barrel.svg', W, H, b, 'A barrel under a roof from which ice falls. Beside it a line that only rises, with three steps of twelve, five and nineteen. The steps are marked on the edge of the sheet, one above the other')

# 3: Wednesday, cut and pushed down by eight
W, H = 640, 330
b = []


def X(m): return 320+(m-20)*3.7


for k, y0 in enumerate((24, 180)):
    def Y(h): return y0+112-(h-234)*7.6
    b += [sheet(62, y0, 516, 124)]
    if k == 0:
        b += [f'<rect x="{X(0):.1f}" y="{y0}" width="{X(40)-X(0):.1f}" height="124" fill="{GOLD}" opacity=".3"/>']
        b += [curve([(X(0), Y(244)), (X(40), Y(246))], RED, 3.6), text(54, Y(244)+6, '244', 17, INK, 'end'), text(54, Y(236)+6, '236', 17, INK, 'end')]
        b += [arrow(X(m), Y(243), X(m), Y(238.2), INK, 2.6, 10) for m in (10, 30)]+[text(X(20), Y(240.4)+6, '8', 24)]
        b += [curve([(X(p), Y(236+p/20)), (X(q), Y(236+q/20))], BLUE, 3.6) for p, q in ((-48, 0), (40, 88))]
    else:
        b += [f'<rect x="{X(0):.1f}" y="{y0+9}" width="{X(40)-X(0):.1f}" height="124" fill="{GOLD}" opacity=".3"/>', f'<rect x="{X(0):.1f}" y="{y0+9}" width="{X(40)-X(0):.1f}" height="124" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="5 4"/>']
        b += [curve([(X(-48), Y(233.6)), (X(88), Y(240.4))], BLUE, 3.6), text(54, Y(236)+6, '236', 17, INK, 'end')]
    b += [line(X(m), y0-8, X(m), y0+(124 if k == 0 else 133), INK, 1.4, 'stroke-dasharray="5 4"') for m in (0, 40)]
b += [text(X(0), 170, '12', 18), text(X(40), 170, '12:40', 18)]
save('3-shift.svg', W, H, b, 'Above, the piece between noon and twenty to one stands eight too high. Below, the piece has been pushed down, and the line runs through it without an edge')

# 4: the drum on the spring
W, H = 640, 300
b = [line(20, 270, 620, 270, INK, 1.8)]
for k, x in enumerate((110, 320, 530)):
    sink = (0, 7, 28)[k]
    foot = 218+sink
    turns = 6
    b += [curve([(x+(-1 if i % 2 else 1)*15, 270-(270-foot-10)*i/turns) for i in range(turns+1)], INK, 2.4)]
    b += [f'<rect x="{x-40}" y="{foot+4}" width="80" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>']+drum(x, foot, 48, 120, foot-158)
    b += [f'<rect x="{x-96}" y="152" width="14" height="11" fill="{INK}"/><path d="M{x-82} 154 L{x-48} 158 L{x-82} 162 Z" fill="{INK}"/>']
    top = foot-120
    if k: b += [curve([(x-48+96*i/40, foot-60+48*.22*(1-((i-20)/20)**2)**.5) for i in range(41)], BLUE, 1.5, 'stroke-dasharray="2 5"')]
    if k == 1: b += [f'<path d="M{x-15} {top+3} V{top-31} L{x-11} {top-38} H{x+11} L{x+15} {top-31} V{top+3} Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(x, top-11, '1 kg', 15)]
    if k == 2: b += [f'<path d="M{x-29} {top+4} C{x-34} {top-46} {x+34} {top-46} {x+29} {top+4} Z" fill="{SOFT}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>', text(x, top-7, '?', 30)]
    b += [text(x+72, 163, ('0', '+2', '+8')[k], 21, RED)]
save('4-spring.svg', W, H, b, 'Three drums on springs. The pen stands still at the same height. With a bag of one kilogram the drum sinks a little and the line stands higher on the paper, and with an unknown thing it sinks four times as far')

# the play on paper: a sheet, a drop, scissors
W, H = 620, 210
b = [line(14, 199, 606, 199, SOFT, 2)]
b += [sheet(118, 24, 176, 130), curve([(124, 104), (200, 98)], BLUE, 3.4), curve([(212, 97), (288, 91)], BLUE, 3.4), dot(206, 97.5, False), f'<path d="M206 40 C200 52 197 56 197 61 A9 9 0 0 0 215 61 C215 56 212 52 206 40 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/>', arrow(206, 74, 206, 89, INK, 1.8, 6)]
b += [sheet(326, 24, 88, 130), curve([(332, 112), (412, 108)], BLUE, 3.4), f'<rect x="422" y="8" width="88" height="130" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', curve([(424, 60), (504, 56)], BLUE, 3.4), arrow(466, 72, 466, 104, RED, 2.8, 10)]
b += [person('oliver', 60, 198, 1, 1, 30), person('alice', 566, 198, 1, -1, 30), cat(300, 199, .5, INK, 1)]
save('play-still.svg', W, H, b, 'On the left a drop of ink falls into the gap of a line. On the right a sheet has been cut, and one half is pushed down until the line fits')
