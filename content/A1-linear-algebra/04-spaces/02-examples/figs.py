"""The pictures of A1 4.2. Each curve is computed from the numbers of the tale."""
from math import pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

MAYOR = ('dealer', dict(coat='#2b2b33', hair='#26211f'))
ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def curve(f, x0, x1, y, h, t1, c, w=3, extra=''):
    """The graph of f from 0 to t1, drawn between x0 and x1 around the line y."""
    p = ' '.join(f'{x0+(x1-x0)*i/120:.1f},{y-h*f(t1*i/120):.1f}' for i in range(121))
    return f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def horn(x, y, s=1.0):
    """A horn with its mouth to the left; (x, y) is its narrow end."""
    return (f'<path d="M{x} {y-7*s:.1f} C{x-30*s:.1f} {y-9*s:.1f} {x-44*s:.1f} {y-16*s:.1f} {x-56*s:.1f} {y-30*s:.1f} L{x-56*s:.1f} {y+30*s:.1f} '
            f'C{x-44*s:.1f} {y+16*s:.1f} {x-30*s:.1f} {y+9*s:.1f} {x} {y+7*s:.1f} Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'
            f'<ellipse cx="{x-56*s:.1f}" cy="{y}" rx="{9*s:.1f}" ry="{30*s:.1f}" fill="#7a5a1c" stroke="{INK}" stroke-width="2"/>'
            + rect(x, y-13*s, 20*s, 26*s, '#4a4a55', f'stroke="{INK}"'))


# ---- 1: the square
b = [rect(0, 0, 760, 380, '#e6f1f5'), rect(0, 300, 760, 80, '#d9cba8')]
for x, w, h, c, r in ((0, 120, 120, '#efe0c0', '#b8452e'), (120, 96, 150, '#f3ead6', '#a63d28'), (216, 124, 110, '#e9d5b0', '#b8452e'), (600, 160, 190, '#efe6d2', '#a63d28')):
    b += [rect(x, 300-h, w, h, c, f'stroke="{INK}"'), f'<path d="M{x-8} {300-h} L{x+w/2} {300-h-50} L{x+w+8} {300-h} Z" fill="{r}" stroke="{INK}"/>']
    b += [rect(x+w*k-9, 300-h+28, 18, 24, '#8fb4c4', f'stroke="{INK}"') for k in (.28, .72)]
b += [rect(664, 240, 34, 60, '#7a4a2b', f'stroke="{INK}"'), line(0, 60, 560, 40, '#8a8a92', 1.5)]
b += [disc(x, 60-20*x/560+9, 7, '#fff3c9', f'stroke="{INK}"') for x in range(20, 560, 45)]
b += [line(560, 24, 560, 352, WOOD, 10), horn(548, 92), horn(548, 164)]
b += [f'<path d="M568 {y} C590 {y} 578 {y+40} 566 {y+60}" fill="none" stroke="{c}" stroke-width="3"/>' for y, c in ((88, INK), (98, RED), (160, RED), (170, INK))]
b += [line(604, 368, 582, 70, WOOD, 6), line(648, 368, 618, 70, WOOD, 6), *(line(604-22*t, 368-298*t, 648-30*t, 368-298*t, WOOD, 5) for t in (.1, .23, .36, .49, .62, .75, .88))]
b += [person('oliver', 612, 262, 1.0, -1, 34), line(580, 190, 570, 180, RED, 3)]
b += [rect(424, 322, 62, 34, '#a07a4e', f'stroke="{INK}"'), person(MAYOR, 455, 322, 1.0, -1, 40), line(396, 356, 396, 232, '#4a4a55', 4), disc(396, 226, 9, '#8a8a92', f'stroke="{INK}"')]
b += ['<path d="M34 262 H190 V310 H34 Z" fill="#26211f"/><path d="M34 262 L60 236 H190 V262 Z" fill="#3a332f"/>', rect(44, 310, 9, 44, '#26211f'), rect(172, 310, 9, 44, '#26211f'), rect(34, 292, 156, 8, '#5a5048'), disc(112, 281, 4, GOLD)]
b += [person(ELEANOR, 232, 362, 1.05, 1, -70), person('alice', 330, 366, 1.05, 1, 48)]
save('1-square.svg', 760, 380, b, 'A square with houses: two horns on one pole, a boy on a ladder with a red wire in his hand, a man in a hat on a box in front of a microphone, a woman beside a closed piano, a girl who points up')

# ---- 2: a hum and its opposite
b = []
for k, (f, c) in enumerate(((lambda t: 3*sin(t), BLUE), (lambda t: -3*sin(t), RED), (lambda t: 0*t, INK))):
    y = 74+132*k
    b += [line(110, y, 640, y, SOFT, 2), curve(f, 110, 640, y, 16, 4*pi, c, 4), text(80, y+9, ('+', '−', '0')[k], 30, c)]
    x, v = 110+530*(pi/2)/(4*pi), 16*f(pi/2)
    if v: b.append(arrow(x, y, x, y-v*.82, c, 3, 11))
    b.append(disc(x, y-v, 7, c, f'stroke="{PAPER}" stroke-width="2"'))
    if v: b.append(text(x-13, y-v*.45+6, '3' if v > 0 else '−3', 18, c, 'end'))
b += [line(80, 272, 640, 272, INK, 1.5)]
save('2-opposite.svg', 680, 376, b, 'Three lines one below the other: a wave, the same wave upside down, and a flat line as their sum; at one moment 3 and −3 are marked')

# ---- 3: two tones
b = []
low, high = (lambda t: 2*sin(t)), (lambda t: 1.3*sin(3*t))
for k, (f, c) in enumerate(((low, BLUE), (high, GREEN), (lambda t: low(t)+high(t), RED))):
    y = (60, 162, 290)[k]
    b += [line(60, y, 640, y, SOFT, 2), curve(f, 60, 640, y, 20, 4*pi, c, 4)]
for t in (pi/2, 2*pi+.55):
    x = 60+580*t/(4*pi)
    b += [line(x, 14, x, 352, INK, 1.2, 'stroke-dasharray="3 6"')]
    for f, y, c in ((low, 60, BLUE), (high, 162, GREEN)): b.append(disc(x, y-20*f(t), 6, c, f'stroke="{PAPER}" stroke-width="2"'))
    b += [line(x-5, 290, x-5, 290-20*low(t), BLUE, 6), line(x+5, 290-20*low(t), x+5, 290-20*(low(t)+high(t)), GREEN, 6), disc(x, 290-20*(low(t)+high(t)), 6, RED, f'stroke="{PAPER}" stroke-width="2"')]
b += [text(34, 122, '+', 28), text(34, 238, '=', 28)]
save('3-two-tones.svg', 680, 362, b, 'A slow wave, a fast wave and their sum; at two moments the two heights are put on top of each other')


# ---- 4: the rope
def bump(x): return 34*max(0, 1-(x/62)**2)**2


b = []
for k, d in enumerate((170, 0, 170)):
    y = 62+104*k
    def rope(x, d=d): return bump(x-340+d)-bump(x-340-d) if k < 2 else bump(x-340-d)-bump(x-340+d)
    b += [line(60, y, 620, y, SOFT, 1.5, 'stroke-dasharray="4 6"')]
    b.append(f'<polyline points="{" ".join(f"{x},{y-rope(x):.1f}" for x in range(60, 621, 4))}" fill="none" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>')
    b += [disc(56, y, 11, BLUE), rect(610, y-10, 20, 20, RED)]
    if k == 0: b += [arrow(150, 18, 196, 18, BLUE, 3, 11), arrow(530, 108, 484, 108, RED, 3, 11)]
    if k == 2: b += [arrow(484, 226, 530, 226, BLUE, 3, 11), arrow(196, 316, 150, 316, RED, 3, 11)]
save('4-rope.svg', 680, 330, b, 'A rope at three moments: a bump on one side comes from the left and a bump on the other side from the right; then the rope is straight; then the bumps have passed each other')

# ---- the play, standing still
b = [rect(0, 0, 420, 250, '#fffdf7'), horn(84, 62, .8), horn(84, 176, .8)]
b += [curve(lambda t: 3*sin(t)+2*sin(2*t), 130, 390, 62, 9, 4*pi, BLUE, 4), text(260, 190, '?', 54, RED), line(130, 118, 390, 118, SOFT, 2)]
save('play-still.svg', 420, 250, b, 'Two horns: from the first one comes a wave, and beside the second one stands a question mark')
