"""The pictures of A1 9.6: the bridge in the wind, one minute three times, the way back, the green door, four portraits, the still of the play."""
from math import exp, log, pi

from kit import BLUE, GOLD, GREEN, INK, RED, SOFT, arrow, cat, cos, line, person, save, sin, text

ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
THOMAS = ('officer', dict(coat='#2f4f7f', hair='#a9764a'))
ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
ROWAN = ('oliver', dict(coat='#d08a2e', hair='#8c3f22', h=128))
SORREL = ('nell', dict(coat='#4d6a72', hair='#c9c2b2'))


def case(x, y, s=1.0):
    """The brown suitcase with brass corners, (x, y) at the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -38 C-10 -48 10 -48 10 -38" fill="none" stroke="#5e3920" stroke-width="4"/>'
    g += f'<rect x="-32" y="-38" width="64" height="38" rx="5" fill="#7a4a2b" stroke="{INK}" stroke-width="1.5"/>'
    g += ''.join(f'<path d="M{a} {b} h{c} l{-c} {d} Z" fill="#c79a2b"/>' for a, b, c, d in ((-31, -37, 9, 9), (31, -37, -9, 9), (-31, -1, 9, -9), (31, -1, -9, -9)))
    return g + '<rect x="-14" y="-26" width="28" height="13" fill="#fffdf7" stroke="#d8d2c2"/></g>'


def goat(x, y, s=1, c='#f3efe4', look=1):
    legs = ''.join(line(d, -16, d, 0, INK, 3.4) for d in (-13, -7, 8, 14))
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})">{legs}<rect x="-19" y="-32" width="38" height="19" rx="9" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M-19 -28 l-6 -7" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M14 -30 L22 -46 L36 -40 L34 -34 L24 -30 L20 -22 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M22 -46 q-3 -11 -10 -11 M26 -45 q0 -12 -6 -14" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M31 -34 l0 9" stroke="{INK}" stroke-width="2"/><circle cx="27" cy="-40" r="1.6" fill="{INK}"/></g>')


def curve(p, c, w, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def bucket(x, y, s=1.0):
    """A bucket, (x, y) at the top of its handle."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 14 Q0 -14 13 14" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-14 13 H14 L10 38 H-10 Z" fill="#a9743f" stroke="{INK}" stroke-width="2"/><path d="M-13 20 H13 M-11 32 H11" stroke="#5b6b73" stroke-width="3"/></g>'


def gust(x, y, n=60):
    """A stroke of wind with a curl at its end."""
    return f'<path d="M{x} {y} h{n} q16 0 14 -11 q-3 -10 -12 -5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/>'


def deck(s, op=1.0, x0=380, y0=356, y1=176, w0=74, w1=17):
    """The bridge as one sees it from its near end. s is how far the middle hangs to the side."""
    def at(t, side):
        u = 1.9*t/(1+.9*t)
        return x0+s*4*u*(1-u)*(1-.35*u)+side*(w0+(w1-w0)*u), y0+(y1-y0)*u+22*4*u*(1-u)
    g = ''
    for i in range(15):
        a, c = i/15, (i+.72)/15
        (p, q), (r, t), (m, n), (k, j) = at(a, -1), at(a, 1), at(c, 1), at(c, -1)
        g += f'<path d="M{p:.1f} {q:.1f} L{r:.1f} {t:.1f} L{m:.1f} {n:.1f} L{k:.1f} {j:.1f} Z" fill="#b98d5e" stroke="{INK}" stroke-width="1.3"/>'
    for side in (-1, 1):
        rail = [(x, y-(58-44*t)) for t in [i/30 for i in range(31)] for x, y in [at(t, side*1.04)]]
        g += curve(rail, '#6b5230', 5) + ''.join(line(*at(t, side*1.04), at(t, side*1.04)[0], at(t, side*1.04)[1]-(58-44*t), '#6b5230', 2) for t in (0, .1, .2, .32, .46, .62, .8, 1))
    return f'<g opacity="{op}">{g}</g>'


# ---- 1. the bridge in the wind
W, H = 760, 460
b = [f'<rect width="{W}" height="{H}" fill="#b9c9d2"/>', '<path d="M0 60 q60 -30 120 -4 q70 -30 130 6 q-30 22 -120 16 q-90 10 -130 -18 Z M480 40 q70 -26 130 0 q70 -20 150 10 v26 q-120 16 -190 2 q-70 0 -90 -38 Z" fill="#dfe7ea"/>']
b += [f'<rect y="170" width="{W}" height="290" fill="#6f98aa"/>', '<path d="M190 186 Q250 148 380 150 Q520 146 580 186 Q400 206 190 186 Z" fill="#8fae7d"/>', *(f'<path d="M{x} {y} q12 -9 24 0 q12 9 24 0" fill="none" stroke="#dbe8ec" stroke-width="2.6"/>' for x, y in ((60, 230), (150, 280), (210, 224), (560, 230), (650, 270), (600, 320), (90, 330), (690, 210)))]
b += [goat(300, 176, .62), goat(338, 170, .55, '#bfb6a4'), goat(470, 172, .6, '#f3efe4', -1)]
b += [f'<path d="M0 {H} V384 Q150 352 270 372 H490 Q620 352 {W} 384 V{H} Z" fill="#b9ae98"/>', *(line(x, 392+(x*7 % 23), x+40, 394+(x*7 % 23), '#a1967f', 2) for x in range(10, 750, 70))]
b += [deck(-150, .28), deck(-82, .38), deck(118, .5), deck(178)]
b += [line(302, 384, 302, 288, '#6f5a41', 10), line(458, 384, 458, 288, '#6f5a41', 10)]
b += [person(THOMAS, 246, 448, 1.4, 1), person('alice', 160, 446, 1.3, 1, 40), person(SORREL, 74, 448, 1.36, 1, 30), f'<path d="M97 288 L150 262 L155 273 L102 297 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
b += [person(ROWAN, 584, 448, 1.36, -1, 30), person('oliver', 676, 448, 1.3, -1, 60), '<circle cx="520" cy="402" r="24" fill="none" stroke="#4b5358" stroke-width="6"/>', line(520, 402, 542, 376, '#4b5358', 6), line(500, 440, 520, 402, '#6f5a41', 8), line(540, 440, 520, 402, '#6f5a41', 8)]
b += [gust(40, 110), gust(210, 126, 80), gust(520, 104, 90), gust(640, 150, 50), '<g transform="translate(610 210) rotate(-24)"><path d="M-22 4 q2 -20 22 -20 q20 0 22 20 Z" fill="#2f7a8c" stroke="#3b3a36" stroke-width="2"/><path d="M18 4 q18 0 22 7 h-26 Z" fill="#2f7a8c" stroke="#3b3a36" stroke-width="2"/></g>']
save('1-wind.svg', W, H, b, 'A narrow bridge of planks and ropes leads away over the channel to an island with goats. Its middle is flung to both sides, and pale copies show the earlier places. In front stand Sorrel with a telescope, Alice, Thomas, Rowan at a crank and Oliver, whose cap flies away over the water')

# ---- 2. one minute, three times
W, H, x0, px = 760, 520, 190, 8.6
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
for i, (T, f) in enumerate(((4, 1.1), (3, 1.1), (4, 1.1*.9**3))):
    y, a = 92+168*i, log(f)/4
    b += [line(x0, y, x0+60*px, y, '#cfc8b6', 2), *(line(x0+s*px, y-5, x0+s*px, y+5, '#b9b2a2', 2) for s in range(0, 61, 10))]
    sag = 20 if T == 4 else 0
    b += [line(28, y-26, 28, y+24, '#6f5a41', 7), line(148, y-26, 148, y+24, '#6f5a41', 7), f'<path d="M28 {y-14} Q88 {y-14+2*sag} 148 {y-14}" fill="none" stroke="#a9743f" stroke-width="7"/>']
    if i == 2: b += [line(88+d, y+4, 88+d, y+12, INK, 2) + bucket(88+d, y+12, .8) for d in (-30, 0, 30)]
    env = [(x0+s*px, 10*exp(a*s)*1.7) for s in range(61)]
    b += [curve([(x, y+k*e) for x, e in env], SOFT, 2, 'stroke-dasharray="5 6"') for k in (-1, 1)]
    b += [curve([(x0+s/20*px, y-1.7*10*exp(a*s/20)*cos(2*pi*s/20/T)) for s in range(1201)], (RED, RED, GREEN)[i], 3.4)]
    b += [text(x0+60*px+10, y+(8 if i == 2 else -60), ('42', '42', '0')[i], 27, (RED, RED, GREEN)[i], anchor='start')]
save('2-minute.svg', W, H, b, 'Three curves over sixty seconds. In the first two rows the waves grow from 10 to 42, and the waves of the second row stand closer together. In the third row, where three buckets hang under the bridge, the waves shrink to nothing')

# ---- 3. the way back
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="#b9c9d2"/>', '<path d="M60 206 V120 l24 -34 l24 34 V206 Z" fill="#7d8a93"/><circle cx="84" cy="134" r="12" fill="#f4f1e8" stroke="#5b6b73" stroke-width="2.4"/>', line(84, 134, 84, 126, INK, 2), line(84, 134, 90, 139, INK, 2), '<path d="M0 214 v-36 l26 -18 l26 18 v30 h66 v-26 l22 -18 l22 18 V214 Z" fill="#8b979e"/>']
b += [f'<rect y="282" width="{W}" height="148" fill="#6f98aa"/>', '<path d="M0 206 H150 Q184 214 190 250 L200 430 H0 Z" fill="#b9ae98" stroke="#8c8674" stroke-width="2"/>', '<path d="M760 200 H640 Q604 206 596 250 L584 430 H760 Z" fill="#8fae7d" stroke="#6d8a5e" stroke-width="2"/>']
def y3(x): return 214+34*(1-((x-388)/212)**2)


b += [line(178, 214, 178, 130, '#6f5a41', 9), line(606, 208, 606, 126, '#6f5a41', 9), curve([(x, y3(x)-52) for x in range(178, 607, 8)], '#6b5230', 5), *(line(x, y3(x)-52, x, y3(x), '#6b5230', 2) for x in range(200, 600, 26)), curve([(x, y3(x)+4) for x in range(178, 607, 8)], '#a9743f', 11)]
b += [line(x, y3(x)+8, x, 326+d, INK, 2.4)+bucket(x, 326+d, 1.15) for x, d in ((330, 0), (392, 16), (454, 0))]
b += [line(268, y3(268)-52, 268, y3(268)-14, INK, 1.8), f'<path d="M262 {y3(268)-16:.1f} h12 l-6 14 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>']
b += [person(THOMAS, 398, y3(398), 1.18, -1, 30), f'<rect x="352" y="{y3(398)-78:.1f}" width="24" height="46" rx="2" fill="#c89b62" stroke="{INK}" stroke-width="2"/>', line(364, y3(398)-78, 364, y3(398)-32, INK, 1.6), line(352, y3(398)-55, 376, y3(398)-55, INK, 1.6), goat(486, y3(486)-1, 1.25, '#f3efe4', -1), goat(652, 208, 1), goat(730, 212, .9, '#bfb6a4', -1)]
b += [person(ROWAN, 122, 318, 1.3, 1, 60), person('oliver', 62, 372, 1.26, 1, 40), person('alice', 134, 414, 1.3, 1, 40), cat(38, 414, 1.0, '#22211f', 1), gust(230, 70, 90), gust(420, 46, 70), gust(560, 88, 90), gust(214, 124, 60)]
save('3-crossing.svg', W, H, b, 'The rope bridge from the side, quite still, with three buckets deep in the water below it. Thomas comes back over it with a flat parcel, and a large goat follows him. The plumb line hangs straight down. Rowan, Oliver, Alice and the cat wait on the shore, and wind blows across the sky')

# ---- 4. the green door
W, H = 760, 450
b = [f'<rect width="{W}" height="{H}" fill="#c4d6dc"/>', '<path d="M60 330 V120 l40 -62 l40 62 V330 Z" fill="#8c8794" stroke="#5b5566" stroke-width="2.4"/><circle cx="100" cy="146" r="27" fill="#fff6d8" stroke="#3b3a36" stroke-width="3.4"/>', line(100, 146, 102, 125, INK, 3), line(100, 146, 101, 132, INK, 4.4)]
b += ['<path d="M0 330 V236 l30 -22 l30 22 V330 Z M140 330 V220 h70 V330 Z" fill="#a7a1a4"/>', '<path d="M430 390 V60 H760 V390 Z" fill="#d9b08c" stroke="#8d6a4c" stroke-width="3"/>', '<path d="M414 62 L446 24 H760 V62 Z" fill="#9b4a3a" stroke="#5e2c22" stroke-width="3"/>']
b += [*(f'<rect x="{x}" y="92" width="60" height="76" fill="#fff0c4" stroke="#6f5a41" stroke-width="5"/>' + line(x+30, 92, x+30, 168, '#6f5a41', 4) + line(x, 130, x+60, 130, '#6f5a41', 4) for x in (470, 584, 684)), '<rect x="560" y="196" width="104" height="186" fill="#3a332c" stroke="#6f5a41" stroke-width="6"/>', '<path d="M664 196 l46 16 v176 l-46 -6 Z" fill="#3f7d5a" stroke="#3b3a36" stroke-width="2.6"/><circle cx="700" cy="302" r="5" fill="#c79a2b"/>', '<path d="M536 382 H690 V396 H536 Z M518 396 H708 V412 H518 Z" fill="#b9ae98" stroke="#8c8674" stroke-width="2"/>']
b += [f'<rect y="390" width="{W}" height="60" fill="#b08f6e"/>', '<path d="M536 380 H690 V396 H536 Z M514 396 H712 V414 H514 Z" fill="#cbbfa6" stroke="#8c8674" stroke-width="2"/>']
b += [f'<g transform="translate(-4 -42) rotate(-8 548 296)"><rect x="524" y="272" width="42" height="54" fill="#fffdf0" stroke="{INK}" stroke-width="2"/>'+''.join(line(530, 282+9*i, 560, 282+9*i, '#8c8674', 1.6) for i in range(5))+'<circle cx="538" cy="289" r="3"/><circle cx="549" cy="298" r="3"/><circle cx="556" cy="285" r="3"/></g>', person(ELEANOR, 606, 382, 1.4, -1, 24), line(603, 202, 634, 216, RED, 5)]
b += [person(ARTHUR, 452, 432, 1.46, 1, 34), case(412, 434, 1.05)]
b += [person(THOMAS, 250, 424, 1.24, 1), person('alice', 180, 432, 1.2, 1), person('oliver', 118, 428, 1.2, 1, 40), goat(50, 436, 1.2), cat(312, 434, 1.0, '#22211f', 1)]
save('4-door.svg', W, H, b, 'A house with an open green door. Eleanor stands on the step with a red pencil behind her ear, and between her and Arthur is a sheet of music that both of them hold. The brown suitcase stands beside Arthur. Thomas, Alice, Oliver, a goat and the cat watch from a little way off, and the tower clock shows just after noon')

def tip(p, q, c):
    """An arrow head at q for a path that comes from p."""
    n = 30/max(((q[0]-p[0])**2+(q[1]-p[1])**2)**.5, .01)
    return arrow(q[0]-n*(q[0]-p[0]), q[1]-n*(q[1]-p[1]), *q, c, .1, 18)


# ---- 5. four portraits
W, H = 760, 760
G, B = log(1.1)/4, -log(.9)/4
om = 2*pi/4
def path(c, t1, y=1.0, u=0.0, r=130, n=40):
    """The place y and the speed u (in units in which a free swing is a circle) from the start (y, u)."""
    h, p = 1/n, []
    for _ in range(int(t1*n)+1):
        p.append((y*r, -u*r))
        k1 = om*u, -om*y-c*u
        k2 = om*(u+h/2*k1[1]), -om*(y+h/2*k1[0])-c*(u+h/2*k1[1])
        y, u = y+h*k2[0], u+h*k2[1]
    return p


b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
for i, (cx, cy) in enumerate(((195, 210), (565, 210), (195, 585), (565, 585))):
    b += [line(cx-160, cy, cx+160, cy, '#cfc8b6', 2), line(cx, cy+150, cx, cy-150, '#cfc8b6', 2)]
    put = [lambda p, cx=cx, cy=cy: [(cx+x, cy+y) for x, y in p]][0]
    if i == 0: q = put(path(-2*G, 32, .45)); b += [curve(q, RED, 3.6), tip(q[-6], q[-1], RED)]
    if i == 1: b += [curve(put(path(0, 4, z)), BLUE, 3.6) for z in (.35, .7, 1)] + [tip((cx+130*z*cos(.86), cy+130*z*sin(.86)), (cx+130*z*cos(.94), cy+130*z*sin(.94)), BLUE) for z in (.35, .7, 1)]
    if i == 2: q = put(path(6*B-2*G, 44, 1.1)); b += [curve(q, GREEN, 3.6), tip(q[60], q[66], GREEN)]
    if i == 3:
        for y, u in ((1.1, 0), (-1.1, 0), (.55, 1), (-.55, -1), (-.9, .8), (.9, -.8)):
            q = put(path(2*100*B-2*G, 14, y, u)); b += [curve(q, '#6b4c9a', 3.6), tip(q[6], q[8], '#6b4c9a')]
    b += [f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>']
    ix, iy = cx-150, cy-166
    b += [f'<g>{gust(ix, iy+4, 34)}</g>'.replace('#fff"', '#5b7f91"')]
    b += [bucket(ix+76+26*k, iy-16, .8) for k in range((0, 1, 3, 9)[i])]
save('5-portraits.svg', W, H, b, 'Four planes with a dot in the middle. With wind alone a red path winds outwards. With wind and one bucket blue circles go round for ever. With three buckets a green path winds inwards to the dot. With many buckets violet paths run into the dot without going round it')

# ---- the still of the play
W, H = 640, 420
b = [f'<rect width="{W}" height="{H}" fill="#b9c9d2"/>', '<rect y="96" width="400" height="324" fill="#6f98aa"/>', '<path d="M70 104 Q200 74 330 104 Q200 118 70 104 Z" fill="#8fae7d"/>']
b += [deck(60, 1, 200, 270, 100, 56, 13), '<path d="M0 420 V286 Q60 264 130 268 H270 Q340 264 400 286 V420 Z" fill="#b9ae98"/>']
b += [bucket(110+60*k, 330, 1.35) for k in range(3)] + [text(320, 372, '?', 52, RED)]
b += ['<rect x="400" width="240" height="420" fill="#fffdf7"/>', line(416, 206, 624, 206, '#cfc8b6', 2), line(520, 320, 520, 96, '#cfc8b6', 2)]
q = [(520+x, 206+y) for x, y in path(6*B-2*G, 40, .74)]
b += [curve(q, GREEN, 3.4), f'<circle cx="{q[90][0]:.1f}" cy="{q[90][1]:.1f}" r="8" fill="{RED}" stroke="{INK}" stroke-width="2"/>', gust(30, 40, 60).replace('#fff"', '#5b7f91"'), gust(180, 58, 90).replace('#fff"', '#5b7f91"')]
save('play-still.svg', W, H, b, 'The rope bridge seen from its near end, bent to one side. In front of it stand three buckets and a question mark. On the right a green path winds inwards to the middle, with a red dot on it')
