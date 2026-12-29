"""The pictures of P1 1.8: the round corridor, two families, the pushed strip, the print of Monday, and the still picture."""
import math
from fractions import Fraction as F

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, cat, line, paw, person, save, text
from sums import NAILS, PUSHES

VIOLET, LIGHT, GREY, LAMP, FOG = '#7c3aed', '#c9b7ee', '#8b8f98', '#f5cf5b', '#d9dbe0'
COLOURS = [RED, VIOLET, '#2f7d5b', '#d08a1d', '#2f6fb0', '#8a5a3c', '#c2478f', '#56616e']


def bodmur(x, y, s=1.0, look=1, arm=-60):
    """The keeper of the hotel: tall, thin and sad, in a dark green tail coat, with his hair combed flat."""
    a = math.radians(arm); ax, ay, k = 5 + 46 * math.cos(a), -128 - 46 * math.sin(a), '#24483c'
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -52 V-3 H2 M5 -52 V-3 H12" fill="none" stroke="#26262b" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 -134 H7 L9 -62 H2 L-6 -34 L-15 -36 L-11 -70 Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/><path d="M4 -136 H9 L7 -108 Z" fill="#fff"/><path d="M4 -133 l7 5 v-6 l-7 4 Z" fill="{RED}"/>'
            f'<line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="7.4" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
            f'<ellipse cy="-156" rx="12.5" ry="18" fill="{SKIN}"/><path d="M-13 -150 C-16 -180 10 -182 12 -164 C4 -168 -4 -168 -8 -162 C-9 -156 -10 -152 -13 -150 Z" fill="#26211f"/>'
            f'<circle cx="3" cy="-156" r="1.6" fill="{INK}"/><circle cx="9" cy="-156" r="1.6" fill="{INK}"/><path d="M0 -161 l5 -2 M8 -163 l4 2 M3 -145 q4 -4 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def gentleman(x, y, s=1.0, look=1):
    """The gentleman of the third bench, with his hat."""
    return person(('edmund', dict(coat='#39424e', hair='#b9b5ab', legs='#39424e', h=142)), x, y, s, look, 20)


def murloda(x, y, s=1.0, look=1):
    """The keeper of the gong: broad and slow, in a violet coat with large pockets, with a lantern."""
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -20 V-3 H-4 M13 -20 V-3 H22" fill="none" stroke="#2b2b30" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-24 -116 C-38 -90 -42 -50 -42 -16 H42 C42 -50 38 -90 24 -116 Z" fill="#5b3a8c" stroke="{INK}" stroke-width="2"/><path d="M2 -114 V-18" stroke="{INK}" stroke-width="1.4"/><path d="M-32 -56 h26 v24 h-26 Z M10 -56 h24 v24 h-24 Z" fill="#6f4ba5" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M-20 -52 v-14 h16 v14" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/><path d="M20 -106 L52 -78" stroke="#5b3a8c" stroke-width="13" stroke-linecap="round"/><circle cx="55" cy="-75" r="6" fill="{SKIN}"/>'
            f'<ellipse cx="2" cy="-134" rx="18" ry="19" fill="{SKIN}"/><path d="M-17 -130 C-22 -162 24 -164 21 -138 C10 -148 -4 -148 -17 -130 Z" fill="#8d8a86"/><circle cx="-13" cy="-150" r="9" fill="#8d8a86"/>'
            f'<circle cx="8" cy="-134" r="1.8" fill="{INK}"/><circle cx="16" cy="-134" r="1.8" fill="{INK}"/><path d="M6 -123 q6 4 11 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/></g>')


def lantern(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cy="20" r="62" fill="{LAMP}" opacity=".2"/><circle cy="20" r="36" fill="{LAMP}" opacity=".35"/><path d="M-8 8 C-8 -4 8 -4 8 8" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M-9 8 H9 L12 34 H-12 Z" fill="{LAMP}" stroke="{INK}" stroke-width="2"/></g>')


def fog(x, y, w, h, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{FOG}" opacity="{o}"/>'
                   for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


# ---- 1: the corridor
b = ['<rect width="720" height="380" fill="#8c7560"/>', '<path d="M0 306 Q360 262 720 306 V380 H0 Z" fill="#b99f7c"/>', '<path d="M0 306 Q360 262 720 306" fill="none" stroke="#4f3b2b" stroke-width="6"/>', '<path d="M0 34 Q360 82 720 34 V0 H0 Z" fill="#6d5846"/>', '<path d="M0 34 Q360 82 720 34" fill="none" stroke="#4f3b2b" stroke-width="5"/>']
b += [f'<path d="M{x*2-360+(0 if x < 360 else 0)} 380 L{x} {306-44*(1-((x-360)/360)**2)*.5:.0f}" stroke="#a0865f" stroke-width="1.6"/>' for x in range(40, 700, 40)]
for x, w, n in ((64, 72, 11), (222, 58, 12), (440, 58, 13), (584, 72, 14)):
    top, bot = 116 - w * .1, 303 - 44 * (1 - ((x + w / 2 - 360) / 360)**2) * .5
    b += [f'<rect x="{x}" y="{top:.0f}" width="{w}" height="{bot-top:.0f}" rx="4" fill="#5f4030" stroke="{INK}" stroke-width="2"/><circle cx="{x+w-10}" cy="{(top+bot)/2+12:.0f}" r="4" fill="{GOLD}"/>', text(x + w / 2, top + 28, n, 18, GOLD)]
b += [f'<rect x="318" y="128" width="84" height="50" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'] + [line(328, y, 392 - (y % 4) * 9, y, '#7a5a1c', 2) for y in (140, 149, 158, 167)]
b += [bodmur(150, 350, 1.16, 1, 4), lantern(209, 206, 1.0), f'<g transform="rotate(24 330 350)">{person("oliver", 330, 350, 1.2, 1, 40)}</g>', person('alice', 486, 350, 1.2, -1, 24), gentleman(574, 352, 1.12, -1), cat(664, 350, .9, look=1)]
b += [fog(-60, 318, 420, 80, .62), fog(300, 322, 480, 78, .62)]
save('8-corridor.svg', 720, 380, b, 'A corridor that bends away on both sides, with doors, a brass plate and fog on the floor; a boy stumbles, and there is nothing to see')

# ---- 2: two families
CX, CY, R = 360, 186, 140


def at(p, r=R):
    a = 2 * math.pi * p - math.pi / 2
    return CX + r * math.cos(a), CY + r * math.sin(a)


b = ['<rect width="720" height="372" fill="#faf8f3"/>', f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#d9c7a6" stroke-width="34"/>'] + [f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>' for r in (R - 17, R + 17)]
spots = sorted({F(a, q) for q in range(1, 9) for a in range(q)})
shift = math.sqrt(2) - 1
for p, c in [(float(s), VIOLET) for s in spots] + [((float(s) + shift) % 1, '#2f7d5b') for s in spots]:
    x, y = at(p, R + (7 if c == VIOLET else -7))
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{c}"/>']
for p, r in ((3 / 8, 7), ((1 / 5 + shift) % 1, -7)):
    x, y = at(p, R + r)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.5" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK}"/>']
b += [cat(CX, CY - R - 14, .5)] + [text(*(round(v, 1) for v in at(k / 4, R + (42 if k == 2 else 38))), s, 20, VIOLET) for k, s in ((1, '1/4'), (2, '1/2'), (3, '3/4'))]
x0, y0 = at(0, R - 32); x1, y1 = at(shift, R - 32)
b += [f'<path d="M{x0:.1f} {y0:.1f} A{R-32} {R-32} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="#2f7d5b" stroke-width="2.6" stroke-dasharray="6 5"/>', text(CX + 52, CY + 8, '√2 − 1', 20, '#2f7d5b')]
b += [person('alice', 104, 346, 1.25, 1, 22), person('oliver', 622, 346, 1.25, -1, 30)]
save('8-families.svg', 720, 372, b, 'A round corridor from above; violet spots lie at the fractions of the round, green spots are the same family moved by the root of two minus one, and each family has one brass nail')

# ---- 3: the pushes
X, W, H, Y = 104, 580, 22, 34
b = ['<rect width="720" height="374" fill="#faf8f3"/>']
for k, r in enumerate(PUSHES):
    y = Y + k * 33
    b += [f'<rect x="{X}" y="{y}" width="{W}" height="{H}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', text(X - 16, y + 17, r, 18, COLOURS[k], 'end')]
    b += [f'<circle cx="{X+W*((v+float(r))%1):.1f}" cy="{y+H/2}" r="5" fill="{COLOURS[k]}"/>' for v in NAILS]
y = Y + 8 * 33 + 14
b += [f'<rect x="{X}" y="{y}" width="{W}" height="38" fill="#e6d8bd" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<path d="M{X+W*((v+float(r))%1):.1f} {y+2} v34" stroke="{COLOURS[k]}" stroke-width="2.2"/>' for k, r in enumerate(PUSHES) for v in NAILS] + [text(X - 16, y + 28, '1', 24, INK, 'end')]
save('8-pushes.svg', 720, 374, b, 'Eight strips with five dots each, pushed by nought, a half, a third and so on; at the bottom all dots together, and no two lie on the same spot')

# ---- 4: the print
b = ['<rect width="720" height="372" fill="#c3c8c6"/>', '<path d="M0 236 Q360 214 720 236 V372 H0 Z" fill="#7b6a55"/>']
b += [f'<path d="M{x} {236-(x%5)} q-6 -26 -14 -34 M{x} {236-(x%5)} q2 -30 8 -42 M{x} {236-(x%5)} q10 -16 20 -20" fill="none" stroke="{GREEN}" stroke-width="3" opacity=".55"/>' for x in (20, 74, 128, 470, 530, 598, 668)]
b += [fog(-40, 130, 380, 130, .75), fog(360, 120, 420, 130, .75), murloda(586, 306, 1.28, -1), lantern(514, 206, 1.1), person('alice', 98, 312, 1.2, 1), person('oliver', 176, 316, 1.2, 1)]
b += [f'<path d="M258 262 h54 l6 52 h-66 Z" fill="#7f9aa8" stroke="{INK}" stroke-width="2"/><path d="M252 282 L226 256 l-7 6 M262 262 C268 236 304 236 310 262" fill="none" stroke="{INK}" stroke-width="4"/>']
b += ['<ellipse cx="392" cy="318" rx="66" ry="40" fill="#5f503f"/>', f'<g opacity=".95">{paw(392, 326, 3.3, "#2f261d")}</g>', paw(462, 334, .8, '#2f261d'), cat(476, 312, .72, look=-1)]
save('8-print.svg', 720, 372, b, 'A garden in the fog; a broad woman in a violet coat holds a lantern over one large paw print in the wet earth, and a cat sits beside it with a small print of its own')

# ---- the still picture of the play
b = ['<rect width="640" height="236" fill="#faf8f3"/>']
nails = (0, 4, 11)
b += [f'<rect x="{38+47*k}" y="150" width="47" height="44" fill="{COLOURS[(next(j for j in range(4) if (k-3*j)%12 in nails))]}" stroke="{INK}" stroke-width="1.6"/>' for k in range(12)]
b += [f'<rect x="{38+47*k}" y="54" width="47" height="34" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>' for k in range(12)]
b += [f'<circle cx="{38+47*k+23.5}" cy="71" r="9" fill="{RED}"/>' for k in nails] + [f'<path d="M320 100 V136 m-9 -11 l9 11 l9 -11" fill="none" stroke="{INK}" stroke-width="3"/>', text(350, 126, '4 × 3 = 12', 20, INK, 'start')]
save('play-still.svg', 640, 236, b, 'A strip with twelve spots and three red nails, and below it the floor in four colours, one for each push')
