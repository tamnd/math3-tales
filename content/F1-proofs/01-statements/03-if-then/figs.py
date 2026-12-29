"""The pictures of F1 1.3: water in the sun, the four sorts of days, the hunt in the rain and the fallen sign."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text

OAK, BRASS, INKY = '#6b4a32', '#c9a13b', '#6a3f9c'
VERNAXA = ('officer', dict(h=112, coat='#3c7048', hair='#9a5a2e'))


def dovenn(x, y, s=1.0, look=1, arm=-62):
    """The toll keeper: tall and thin, a long grey coat, ink on the cuffs."""
    a = arm*pi/180; ax, ay = 6+44*cos(a), -114-44*sin(a); cx, cy = 6+34*cos(a), -114-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{d} -22 V-3 H{d+11}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 5))
    g += '<path d="M-8 -118 L8 -118 L12 -20 L-13 -20 Z" fill="#85868d" stroke="#85868d" stroke-width="6" stroke-linejoin="round"/><path d="M3 -118 L4 -20" stroke="#5f6068" stroke-width="1.5"/>'
    g += ''.join(f'<circle cx="8" cy="{y0}" r="1.8" fill="{INK}"/>' for y0 in (-100, -84, -68))
    g += f'<path d="M6 -114 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -114 L{cx:.1f} {cy:.1f}" stroke="#74757d" stroke-width="8" stroke-linecap="round"/><path d="M{cx:.1f} {cy:.1f} L{ax:.1f} {ay:.1f}" stroke="#2b3a67" stroke-width="8"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-139" rx="13" ry="17" fill="{SKIN}"/><path d="M12 -141 L20 -134 L12 -132 Z" fill="{SKIN}"/><path d="M-13 -136 C-18 -156 0 -162 13 -152 C4 -152 -6 -150 -8 -138 Z" fill="#4d4540"/>'
    return g+f'<circle cx="5" cy="-142" r="1.7" fill="{INK}"/><circle cx="11" cy="-142" r="1.7" fill="{INK}"/><path d="M5 -128 h8" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def scribble(x, y, w, c=INK, k=1.6):
    """A line of writing that cannot be read."""
    n = max(2, int(w/7)); return f'<path d="M{x:.1f} {y:.1f} '+' '.join(f'q{w/n/2:.1f} {-5 if i % 3 else -8} {w/n:.1f} 0' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>'


def duck(x, y, s=1.0, asleep=False):
    """A duck on the water. When it sleeps, the head lies on the back."""
    g = f'<g transform="translate({x} {y}) scale({s} {abs(s)})"><path d="M-24 -4 C-30 -16 -22 -14 -16 -12 C-6 -18 12 -16 18 -6 C16 6 -16 8 -24 -4 Z" fill="#a98b67" stroke="{INK}" stroke-width="1.4"/><path d="M-14 -8 q12 -5 22 3 q-12 7 -22 -3" fill="#8b6f4e"/>'
    if asleep: return g+f'<circle cx="4" cy="-15" r="8" fill="#3f7a57" stroke="{INK}" stroke-width="1.3"/><path d="M-3 -14 l-8 3 l9 2 Z" fill="{GOLD}"/><path d="M2 -16 q3 3 6 0" fill="none" stroke="#fff" stroke-width="1.4"/></g>'
    return g+f'<path d="M12 -8 L13 -24 H22 L20 -6 Z" fill="#3f7a57"/><circle cx="19" cy="-27" r="8.5" fill="#3f7a57" stroke="{INK}" stroke-width="1.3"/><path d="M26 -28 l11 3 l-11 3 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="21" cy="-29" r="1.8" fill="#fff"/></g>'


def leaf(x, y, wet, s=1.0):
    """A dry leaf, or a wet one with drops under it."""
    c = '#5d8f56' if wet else '#c08a45'
    g = f'<g transform="translate({x} {y}) scale({s}) rotate(-24)"><path d="M-22 0 Q0 -20 22 0 Q0 20 -22 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M-30 0 H16 M-6 0 l7 -7 M-6 0 l7 7 M5 0 l6 -5 M5 0 l6 5" fill="none" stroke="{INK}" stroke-width="1.2"/></g>'
    return g+(''.join(drop(x+d*s, y+24*s, .8*s) for d in (-14, 2, 16)) if wet else '')


def drop(x, y, s=1.0): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -8 C6 0 5 6 0 6 C-5 6 -6 0 0 -8 Z" fill="{BLUE}"/>'


def sun(x, y, r):
    return ''.join(line(x+cos(k*pi/6)*r*1.35, y+sin(k*pi/6)*r*1.35, x+cos(k*pi/6)*r*1.75, y+sin(k*pi/6)*r*1.75, '#f0b429', r/7) for k in range(12))+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd34d" stroke="#e0a21c" stroke-width="1.5"/>'


def cloud(x, y, s=1.0):
    g = ''.join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{r*s}" fill="#8b95a3"/>' for a, b, r in ((-20, 2, 13), (0, -6, 18), (20, 1, 14)))+f'<rect x="{x-26*s}" y="{y}" width="{54*s}" height="{15*s}" rx="{7*s}" fill="#8b95a3"/>'
    return g+''.join(line(x+d*s, y+21*s, x+(d-5)*s, y+35*s, BLUE, 2.6*s) for d in (-16, 0, 16))


def lantern(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-9 0 C-9 -18 9 -18 9 0" fill="none" stroke="{BRASS}" stroke-width="2.4"/><rect x="-11" y="0" width="22" height="28" rx="3" fill="#ffe08a" stroke="{BRASS}" stroke-width="3"/><path d="M0 22 q-5 -7 0 -15 q5 8 0 15" fill="#e58a2b"/></g>'


def rain(w, h, n, tilt=10, o=.5):
    """Straight rain, always the same."""
    return f'<path d="{"".join(f"M{(i*137) % w} {(i*89) % h} l{-tilt} 24 " for i in range(n))}" stroke="#cfd9ea" stroke-width="1.7" stroke-linecap="round" opacity="{o}"/>'


WATER, DEEP = '#8fb4bf', '#6f98a6'
# ---- 1: the left road in the sun
b = ['<rect width="760" height="400" fill="#cfe6f3"/>', sun(92, 74, 32), '<path d="M0 206 C120 160 250 190 380 170 C520 146 640 184 760 160 V400 H0 Z" fill="#b5cf9f"/>']
b += ['<path d="M640 212 C600 226 520 230 470 250 L560 262 C610 240 650 228 668 214 Z" fill="#d9c9a0"/>', f'<rect x="642" y="196" width="26" height="12" fill="#d8d2c2" stroke="{INK}" stroke-width="1"/>', '<path d="M0 330 C100 318 180 316 240 330 L300 400 H0 Z" fill="#dccda6"/><path d="M0 330 C100 318 180 316 240 330" fill="none" stroke="#b9a87e" stroke-width="2"/>']
b += [f'<path d="M206 322 C300 268 420 252 560 252 C660 254 720 268 760 282 V400 H270 C250 372 226 344 206 322 Z" fill="{WATER}"/>', *(f'<path d="M{x} {y} q14 -6 28 0 t28 0" fill="none" stroke="#c9dfe4" stroke-width="2.4" stroke-linecap="round"/>' for x, y in ((330, 296), (470, 276), (640, 296), (560, 372), (660, 350), (330, 380)))]
b += [person('oliver', 424, 376, 1.5, 1, 56)]
b += [f'<path d="M376 340 C400 332 450 332 474 340 V400 H376 Z" fill="{WATER}"/><ellipse cx="425" cy="341" rx="44" ry="7" fill="none" stroke="#e4f0f2" stroke-width="2.4"/><ellipse cx="425" cy="342" rx="66" ry="12" fill="none" stroke="#c9dfe4" stroke-width="2"/>']
b += [duck(566, 312, -1.25), duck(640, 330, -1.1), duck(700, 308, -.95)]
b += [person('alice', 214, 366, 1.3, 1, -16), person('abel', 136, 370, 1.24, 1, -30), person(VERNAXA, 56, 378, 1.4, 1, -50), cat(264, 356, .8)]
save('1-ducks.svg', 760, 400, b, 'A sunny day. The road goes down into brown water, and Oliver stands in it up to his knees. Three ducks swim towards him and look at him. Alice, the professor, the guard and the cat stand at the edge on dry ground')

# ---- 2: four sorts of days, drawn in the dust
b = ['<rect width="760" height="470" fill="#dccda6"/>', *(f'<circle cx="{(i*97) % 760}" cy="{(i*61) % 470}" r="{1+i % 3}" fill="#c6b48a"/>' for i in range(60))]
DUST = '#8a7650'
b += [f'<path d="M206 92 L586 86 L592 442 L202 446 Z M396 88 L398 444 M204 268 L589 264" fill="none" stroke="{DUST}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']
b += [cloud(300, 40, 1.0), sun(492, 44, 19), leaf(140, 172, True, 1.15), leaf(140, 354, False, 1.15)]
road = f'<path d="M-62 40 C-30 10 -10 6 -8 -34 H12 C16 4 40 12 66 40 Z" fill="#c9b78c" stroke="{DUST}" stroke-width="1.6"/>'
flood = f'<path d="M-66 18 C-40 8 -20 14 0 10 C24 6 44 14 68 16 V44 H-66 Z" fill="{WATER}" stroke="{DEEP}" stroke-width="1.6"/><path d="M-46 28 q9 -5 18 0 t18 0 M14 32 q9 -5 18 0 t18 0" fill="none" stroke="#dcebee" stroke-width="2.2"/>'
for x, y, wet in ((300, 194, 1), (494, 192, 1), (300, 372, 0), (494, 370, 0)): b += [f'<g transform="translate({x} {y})">{road}{flood if wet else ""}</g>']
b += [duck(520, 208, -.8), duck(474, 214, .7), *(f'<g transform="translate({x} {y})"><circle r="15" fill="none" stroke="{GREEN}" stroke-width="3"/><path d="M-6 0 l5 6 l9 -12" fill="none" stroke="{GREEN}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></g>' for x, y in ((370, 116), (562, 114), (562, 292)))]
b += [f'<path d="M322 312 q4 -18 24 -16 q24 0 24 16 q0 16 -26 15 q-24 0 -22 -15 Z" fill="#8f9399" stroke="{INK}" stroke-width="2"/><path d="M332 306 q8 -7 18 -5" fill="none" stroke="#c9ccd0" stroke-width="3" stroke-linecap="round"/>']
b += [person('alice', 62, 440, 1.3, 1, 14), person('oliver', 664, 440, 1.35, -1, -10), dovenn(724, 446, 1.18, -1, -58), cat(664, 462, .8)]
save('2-days.svg', 760, 470, b, 'A large square in the dust with four fields. Over the columns stand a rain cloud and a sun, beside the rows lie a wet leaf and a dry leaf. In three fields there is a green tick. In the field with rain and a dry road one stone is left. Alice stands on the left, Oliver and the toll keeper on the right')

# ---- 3: the hunt in the rain
GLOW = '<defs><radialGradient id="l"><stop offset="0" stop-color="#ffd97a" stop-opacity=".7"/><stop offset="1" stop-color="#ffd97a" stop-opacity="0"/></radialGradient></defs>'
b = [GLOW, '<rect width="760" height="400" fill="#26304a"/><path d="M0 200 C140 150 260 186 390 160 C530 136 640 176 760 150 V400 H0 Z" fill="#35425a"/>', '<path d="M0 300 C160 262 420 250 760 262 V400 H0 Z" fill="#4a6470"/>']
b += [*(f'<path d="M{x} {y} q14 -6 28 0 t28 0" fill="none" stroke="#7f9ba6" stroke-width="2.2" stroke-linecap="round"/>' for x, y in ((60, 330), (250, 360), (420, 300), (600, 380), (690, 330), (430, 384))), '<circle cx="332" cy="318" r="180" fill="url(#l)"/>']
b += [f'<path d="M126 372 V300 Q126 276 148 276 Q170 276 170 300 V372 Z" fill="#9a9d98" stroke="{INK}" stroke-width="2"/>', text(148, 326, '1', 26, INK)]
b += [f'<g transform="rotate(16 268 380)">{person("oliver", 268, 380, 1.4, 1, -34)}</g>', lantern(346, 318), person('alice', 446, 384, 1.35, -1, -36), person('abel', 536, 386, 1.2, -1, -20), person(VERNAXA, 48, 392, 1.4, 1, -40), dovenn(716, 392, 1.25, -1, -62)]
b += ['<ellipse cx="268" cy="380" rx="34" ry="6" fill="#6d8791"/><ellipse cx="446" cy="384" rx="30" ry="6" fill="#6d8791"/><ellipse cx="536" cy="386" rx="32" ry="6" fill="#566f7a"/>']
b += [duck(590, 306, -1, True), duck(644, 290, .9, True), duck(634, 330, -.85, True), rain(760, 400, 120)]
save('3-rain.svg', 760, 400, b, 'Rain at night on the flooded road. Oliver bends forward and holds the lantern close to the water. Alice, the professor, the guard and the toll keeper stand around him in the wet. Behind them three ducks are asleep on the water')

# ---- 4: the fallen sign
b = [GLOW, '<rect width="760" height="430" fill="#1f2840"/><path d="M0 240 C160 200 300 226 420 206 C560 186 660 214 760 200 V430 H0 Z" fill="#2f3b52"/>']
b += ['<path d="M0 322 C200 300 500 298 760 312 V430 H0 Z" fill="#57493c"/>', '<path d="M430 430 L560 306 M480 430 L584 306 M560 430 L596 306" stroke="#8b929a" stroke-width="4"/>', *(line(446+i*20, 412-i*19, 572+i*6, 414-i*19, '#3d3128', 5) for i in range(6))]
b += ['<circle cx="272" cy="236" r="190" fill="url(#l)"/>']
b += [f'<rect x="160" y="150" width="14" height="222" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/><rect x="74" y="112" width="186" height="82" rx="4" fill="#e8dcc0" stroke="{INK}" stroke-width="2.4"/>', scribble(90, 144, 60, '#5a4632', 2.8), scribble(162, 144, 82, '#5a4632', 2.8), scribble(90, 174, 96, '#5a4632', 2.8), f'<circle cx="222" cy="170" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<path d="M414 384 l-3 -28 l6 9 l4 -14 l6 12 l4 -7 l-2 28 Z" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/>', '<ellipse cx="560" cy="398" rx="150" ry="17" fill="#453a30"/>']
b += [f'<g transform="translate(446 372) rotate(4)"><rect x="0" y="0" width="150" height="13" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/><path d="M116 -20 L236 -8 L228 28 L104 18 Z" fill="#cdbf9f" stroke="{INK}" stroke-width="2.2"/><path d="M122 -8 q5 -4 10 0 M146 -6 q4 -4 8 0" fill="none" stroke="#8d8068" stroke-width="2"/><path d="M106 18 q10 14 20 5 q8 12 22 4 q14 12 28 2 q12 10 26 1 q12 8 26 -2 l2 -12 L108 8 Z" fill="#6a5846"/></g>']
b += [person('oliver', 312, 390, 1.4, -1, 38), person('alice', 372, 396, 1.3, 1, -30), dovenn(700, 404, 1.28, -1, -76), lantern(262, 258), person('abel', 52, 398, 1.2, 1, 14)]
b += [rain(760, 430, 130, 20)]
save('4-fallen.svg', 760, 430, b, 'A stormy night beside the rails. Oliver holds the lantern up to a sign on which one sees writing and a red dot. Beside it only the stump of a second post is left. Its board lies in the mud, and the paint is gone. Alice looks at it, and the toll keeper stands bent over it with hanging arms')

# ---- the still of the play
b = [f'<rect width="620" height="330" fill="{SOFT}"/>', f'<rect x="300" y="26" width="14" height="150" fill="#8a6242" stroke="{INK}" stroke-width="1.5"/><path d="M150 36 H452 L482 66 L452 96 H150 Z" fill="#e8dcc0" stroke="{INK}" stroke-width="2.4"/>', cloud(214, 58, .8), arrow(262, 66, 330, 66, INK, 4, 16), leaf(396, 58, True, 1.05)]
for i, (r, w) in enumerate(((1, 1), (0, 0), (0, 1), (1, 0), (0, 0), (1, 1), (0, 1))):
    x = 18+i*84
    b += [f'<rect x="{x}" y="176" width="78" height="134" rx="6" fill="{PAPER}" stroke="{RED if i == 3 else INK}" stroke-width="{4 if i == 3 else 1.5}"/>', text(x+14, 196, i+1, 14), cloud(x+42, 212, .6) if r else sun(x+42, 216, 11), f'<g transform="translate({x+39} 274) scale(.5)">{road}{flood if w else ""}</g>']
save('play-still.svg', 620, 330, b, 'A signpost with a rain cloud, an arrow and a wet leaf. Under it seven days with their weather and their road. The fourth day has rain and a dry road, and it has a red frame')
