"""The pictures of T1 2.4: the side gate with its two plates, two mugs, and the list of the dials."""
from itertools import pairwise
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, SKIN, SOFT, WOOD, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
COAT = ['#8a7a55', '#c2410c', '#4d7c5a', '#8f86ad', '#2f6f8f', '#b57f9a', '#7a4a2b', '#6f9bb0', '#94a05f', '#7c3aed', '#b08d57', '#a9736a']


def lenn(x, y, s=1.0, look=1, arm=60):
    """Mistress Lennadom: long, straight, a dark red dress, a small grey knot of hair, on the points of her shoes."""
    a = radians(arm)
    ax, ay = 6+44*cos(a), -108-44*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -26 L-4 0 M5 -26 L6 0" stroke="{PAPER}" stroke-width="5"/><path d="M-5 -26 L-4 -9 M5 -26 L6 -9" stroke="#e8d9c8" stroke-width="4"/><path d="M-7 -10 L-3 1 L0 -10 Z M3 -10 L7 1 L10 -10 Z" fill="{INK}"/>'
    g += f'<path d="M-6 -116 C-9 -90 -7 -76 -16 -24 L17 -24 C8 -76 9 -92 7 -116 Z" fill="#7b2d3b" stroke="{INK}" stroke-width="1.3"/><rect x="-3" y="-128" width="7" height="14" fill="{SKIN}"/>'
    g += f'<line x1="4" y1="-110" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#7b2d3b" stroke-width="7" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{SKIN}"/><path d="M-4 -110 L-15 -88 L-5 -76" fill="none" stroke="#7b2d3b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<ellipse cx="1" cy="-140" rx="11" ry="13.5" fill="{SKIN}"/><path d="M-10 -136 C-14 -158 10 -160 12 -146 C4 -150 -4 -148 -10 -136 Z" fill="#8d8a86"/><circle cx="-7" cy="-157" r="6.5" fill="#8d8a86"/><circle cx="4" cy="-141" r="1.5" fill="{INK}"/><circle cx="9" cy="-141" r="1.5" fill="{INK}"/><path d="M4 -133 h6" stroke="{INK}" stroke-width="1.4"/></g>'
    return g


def dancer(x, y, k, s=1.0, up=False, c=None):
    """A dancer from behind, on tiptoe, with a number on the back; (x, y) is the point between the feet."""
    c = c or COAT[(k-1) % 12]
    arm = 'M-9 -44 L-22 -62 M9 -44 L22 -62' if up else 'M-10 -44 L-15 -22 M10 -44 L15 -22'
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-5 -18 L-4 0 M5 -18 L4 0" stroke="#4a4a55" stroke-width="5" stroke-linecap="round"/><path d="{arm}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M-11 -48 L11 -48 L14 -16 L-14 -16 Z" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><circle cx="0" cy="-59" r="10.5" fill="{["#5a4632", "#2f2320", "#a9742a", "#8a5a2b"][k % 4]}" stroke="{INK}" stroke-width=".8"/>'
    return g+text(0, -24, k, 22, PAPER, 'middle', 'font-weight="700"')+'</g>'


def spot(cx, cy, r, i, n=12, ry=None):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-(ry or r)*cos(a)


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


def ring(cx, cy, r, n, hit=(), rs=14, size=15, first=1):
    """A flat dial with the numbers first to n."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SOFT}" stroke-width="1.5"/>'
    for i in range(first, n+1):
        x, y = spot(cx, cy, r, i, n)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rs}" fill="{GOLD if i == 1 and 1 in hit else "#ead7b6" if i in hit else "#fff"}" stroke="{INK if i in hit else SOFT}" stroke-width="1.7"/>'+text(x, y+size*.35, i, size, INK if i in hit else '#9a9484', 'middle', 'font-weight="700"')
    return g


def go(cx, cy, r, n, i, j, c=BLUE, rs=14, w=2.6):
    """An arrow from place i to place j."""
    (x1, y1), (x2, y2) = spot(cx, cy, r, i, n), spot(cx, cy, r, j, n)
    d = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy = (x2-x1)/d, (y2-y1)/d
    return f'<path d="M{x1+ux*(rs+1):.1f} {y1+uy*(rs+1):.1f} L{x2-ux*(rs+3):.1f} {y2-uy*(rs+3):.1f}" stroke="{c}" stroke-width="{w}" fill="none" marker-end="url(#h{c[1:]})"/>'
OLD = ('edmund', dict(coat='#8a7a55', hair='#cfcac0'))


BRASS = '#d9b25a'


def umbrella(x, y, s=1.0, c='#2f4f6b'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V62 q0 9 8 7" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M-52 6 C-48 -44 48 -44 52 6 C42 -4 34 -4 26 6 C18 -4 8 -4 0 6 C-8 -4 -18 -4 -26 6 C-34 -4 -42 -4 -52 6 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/></g>'


def rain(w, h, n, c='#a9bccb', o=.8):
    return f'<g stroke="{c}" stroke-width="1.7" stroke-linecap="round" opacity="{o}">'+''.join(f'<path d="M{(i*97) % w} {(i*151) % h} l-5 15"/>' for i in range(n))+'</g>'


def plate(cx, cy, r, names, at=0, size=17):
    """A brass plate with places around it; the hand stands on place number at."""
    n = len(names)
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{r*.42:.1f}" fill="#c79a2b" stroke="{INK}" stroke-width="1"/>'
    x, y = spot(cx, cy, r*.5, at, n)
    g += line(cx, cy, round(x, 1), round(y, 1), INK, 4)+f'<circle cx="{cx}" cy="{cy}" r="{r*.1:.1f}" fill="{INK}"/>'
    for i, k in enumerate(names):
        x, y = spot(cx, cy, r*.72, i, n)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size*.72:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="{2.4 if i == at else 1}"/>'+text(round(x, 1), round(y+size*.35, 1), k, size, INK, 'middle', 'font-weight="700"')
    return g


def gate(x, y, s=1.0, dark=False):
    """The low side gate; (x, y) is the middle of its sill."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-128 0 V-206 C-90 -246 90 -246 128 -206 V0 Z" fill="#9b9384" stroke="{INK}" stroke-width="2"/><path d="M-110 0 V-196 C-78 -228 78 -228 110 -196 V0 Z" fill="#33302d" stroke="{INK}" stroke-width="2"/>'
    g += ''.join(f'<path d="M{i} 0 V{-212 if abs(i) < 70 else -200}" stroke="#4a4540" stroke-width="1.6"/>' for i in (-74, -37, 0, 37, 74))
    g += plate(-56, -138, 46, (0, 1, 2, 3), 2)+plate(56, -138, 46, (1, 3, 5, 7), 0)
    g += f'<circle cx="0" cy="-92" r="7" fill="{BRASS}" stroke="{INK}"/><path d="M0 -92 H26 V-80" fill="none" stroke="{BRASS}" stroke-width="5" stroke-linecap="round"/><ellipse cx="0" cy="-54" rx="13" ry="18" fill="{BRASS}" stroke="{INK}"/><path d="M0 -62 a5 5 0 0 1 3 9 l2 10 h-10 l2 -10 a5 5 0 0 1 3 -9" fill="{INK}"/>'
    g += '<path d="M44 -76 q26 8 52 0" fill="none" stroke="#b9b2a2" stroke-width="2" stroke-dasharray="4 2"/>'+''.join(f'<rect x="{40+i*15}" y="{-74+(3 if i in (1, 2) else 0)}" width="12" height="17" rx="2.5" fill="{BRASS}" stroke="{INK}" stroke-width="1"/>'+text(46+i*15, -61+(3 if i in (1, 2) else 0), k, 11, INK, 'middle', 'font-weight="700"') for i, k in enumerate((1, 3, 5, 7)))
    return g+('<path d="M-128 0 V-206 C-90 -246 90 -246 128 -206 V0 Z" fill="#1f2536" opacity=".35"/>' if dark else '')+'</g>'


def nettle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-40 M0 -10 L-13 -18 M0 -10 L13 -18 M0 -22 L-11 -31 M0 -22 L11 -31 M0 -34 L-7 -43 M0 -34 L7 -43" stroke="#3f6a4b" stroke-width="4.4" stroke-linecap="round"/></g>'


# ---- 1: the side gate
b = ['<rect width="720" height="430" fill="#b9c4cc"/><path d="M0 74 H720 V360 H0 Z" fill="#d8cdb6"/>', line(0, 74, 720, 74, INK, 1.6), '<path d="M0 74 L22 58 H698 L720 74 Z" fill="#8f4331"/>']
b += [f'<path d="M{(i*61) % 700} {96+(i*47) % 240} h{18+i % 3*8} v11 h-{18+i % 3*8} Z" fill="#cabd9f"/>' for i in range(34)]
b += [f'<rect y="356" width="720" height="74" fill="{HILL}"/>', gate(372, 366, 1.24), nettle(60, 372), nettle(100, 380, .8), nettle(566, 374, .9), nettle(690, 380)]
b += [f'<path d="M520 404 L524 352 H556 L560 404 Z" fill="#b8bfc4" stroke="{INK}" stroke-width="1.5"/>', umbrella(171, 206, 1.1, '#7b2d3b'), lenn(118, 408, 1.12, 1, 24)]
b += [person('oliver', 246, 412, 1.12, 1, 34), umbrella(566, 176, 1.1), person('abel', 612, 414, 1.08, -1, 58), person('alice', 540, 416, 1.06, -1, 20), rain(720, 430, 120, '#8fa3b3', .55)]
save('1-gate.svg', 720, 430, b, 'A low black gate in a wall in the rain; on it two brass plates, the left one with 0, 1, 2, 3 and the hand on 2, the right one with 1, 3, 5, 7 and the hand on 1, a crank, a keyhole and four pegs; Oliver reaches for it, Alice, the professor and Mistress Lennadom with umbrellas')


# ---- 2: the ring and the two mugs
def mugs(x, y, a, c='#f4f1e8'):
    g = f'<rect x="{x-40}" y="{y-30}" width="80" height="60" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
    for dx, down, blue in ((-18, a in (3, 7), '#6f9bb0'), (18, a in (5, 7), '#c2410c')):
        cup = f'<path d="M-11 -11 L-9 12 H9 L11 -11 Z" fill="{blue if down else c}" stroke="{INK}" stroke-width="1.5"/><path d="M10 -6 q9 0 7 8 q-1 6 -8 5" fill="none" stroke="{INK}" stroke-width="2"/>'+(f'<ellipse cx="0" cy="-11" rx="11" ry="3.4" fill="{blue}" stroke="{INK}" stroke-width="1.2"/>' if not down else '')
        g += f'<g transform="translate({x+dx-2} {y}) rotate({180 if down else 0}) scale(.95)">{cup}</g>'
    return g


b = [heads(BLUE, INK), line(330, 24, 330, 336, SOFT, 1.5), f'<circle cx="166" cy="180" r="100" fill="none" stroke="{SOFT}" stroke-width="1.5"/>']
for i in range(4): b.append(go(166, 180, 100, 4, i, i+1, BLUE, 24, 3.2))
for i in range(4):
    x, y = spot(166, 180, 100, i, 4)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="23" fill="{GOLD if i == 0 else "#ead7b6"}" stroke="{INK}" stroke-width="1.8"/>', text(x, y+8, i, 24, INK, 'middle', 'font-weight="700"')]
b.append(text(166, 188, '+ 1', 24, BLUE, 'middle', 'font-weight="700"'))
M = {1: (430, 80), 3: (640, 80), 5: (430, 280), 7: (640, 280)}
C = {3: '#3f7d99', 5: '#c2410c', 7: '#6b5b8c'}
for p, q, k, dx, dy in ((1, 3, 3, 0, -9), (5, 7, 3, 0, 24), (1, 5, 5, -26, 6), (3, 7, 5, 26, 6), (1, 7, 7, 0, -46), (3, 5, 7, 0, 60)):
    (x1, y1), (x2, y2) = M[p], M[q]
    b += [line(x1, y1, x2, y2, C[k], 4), text((x1+x2)/2+dx, (y1+y2)/2+dy, f'× {k}', 19, C[k], 'middle', 'font-weight="700"')]
for k, (x, y) in M.items(): b += [mugs(x, y, k), text(x, y-37 if y < 180 else y+52, k, 23, INK, 'middle', 'font-weight="700"')]
save('2-mugs.svg', 720, 354, b, 'Left a ring with the places 0, 1, 2, 3 and arrows for plus 1; right four pictures of two mugs for 1, 3, 5 and 7; times 3 turns the first mug over, times 5 the second one, times 7 both, and each line leads there and back')

# ---- 3: the list
WHY = {8: '8', 12: '4 · 3', 15: '3 · 5', 16: '16', 20: '4 · 5', 21: '3 · 7', 24: '8 · 3', 28: '4 · 7'}
b = [f'<rect width="720" height="336" fill="#e9dfc8"/><path d="M22 14 L702 20 L698 322 L18 318 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/><ellipse cx="640" cy="288" rx="40" ry="17" fill="none" stroke="#d9c9a4" stroke-width="5"/>']
for i, n in enumerate(range(2, 29)):
    x, y = 72+i % 9*72, 66+i//9*94
    bad = n in WHY
    b += [f'<circle cx="{x}" cy="{y}" r="26" fill="{"#fff" if bad else GOLD}" stroke="{INK}" stroke-width="1.8"/>', text(x, y+8, n, 23, '#8c8779' if bad else INK, 'middle', 'font-weight="700"')]
    if bad: b += [f'<path d="M{x-22} {y-22} L{x+22} {y+22} M{x+22} {y-22} L{x-22} {y+22}" stroke="#c2410c" stroke-width="3" stroke-linecap="round" opacity=".75"/>', text(x, y+46, WHY[n], 17, '#c2410c', 'middle', 'font-weight="700"')]
save('3-list.svg', 720, 336, b, 'The numbers 2 to 28 on a sheet of paper; 8, 12, 15, 16, 20, 21, 24 and 28 are crossed out, with the parts 4 and 3, 3 and 5, 4 and 5, 3 and 7, 8 and 3, 4 and 7 under them; all the others are gold')

# ---- 4: the evening
b = ['<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e3650"/><stop offset="1" stop-color="#8d86ad"/></linearGradient></defs><rect width="760" height="430" fill="url(#dusk)"/>']
b += ['<path d="M0 226 C160 176 340 190 480 214 S680 200 760 214 V430 H0 Z" fill="#4e6353"/>', f'<ellipse cx="640" cy="262" rx="92" ry="17" fill="#8fa3b9" stroke="{INK}" stroke-width="1"/><path d="M632 262 q4 -9 12 -5 l12 2 q5 5 -3 6 h-20 Z" fill="#7a4a2b"/>']
b += ['<path d="M0 220 H250 V400 H0 Z" fill="#8d8474"/><path d="M0 220 L10 208 H250 V220 Z" fill="#6b352a"/>', gate(128, 400, .82, True), person('oliver', 236, 412, 1.0, -1, 6)]
b += [f'<path d="M382 402 V112 H474 V402 Z" fill="#b5a98f" stroke="{INK}" stroke-width="1.6"/><path d="M370 114 L428 46 L486 114 Z" fill="#6b352a" stroke="{INK}" stroke-width="1.6"/><path d="M400 216 V166 C400 134 456 134 456 166 V216 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>']
b += ['<clipPath id="win"><path d="M400 216 V166 C400 134 456 134 456 166 V216 Z"/></clipPath><g clip-path="url(#win)">'+lenn(428, 282, .82, 1, 56)+'</g>', f'<path d="M416 114 C416 90 440 90 440 114 Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.3"/><path d="M350 78 q-13 18 0 36 M336 70 q-20 26 0 52 M506 78 q13 18 0 36 M520 70 q20 26 0 52" fill="none" stroke="{BRASS}" stroke-width="2.6"/>', f'<rect x="410" y="342" width="36" height="60" rx="3" fill="{WOOD}" stroke="{INK}"/>']
b += [person(('clara', dict(coat='#5d6b4a', hair='#d9d5cc')), 536, 414, .92, -1, 40), person(OLD, 592, 410, .86, -1, 10), dancer(498, 412, 6, .72, False, '#c2410c'), person(('dealer', dict(coat='#6f5b7d')), 644, 414, .84, -1, 4), person(('nell', dict(coat='#4d7c5a', hair='#5a4632')), 694, 412, .82, -1, 22)]
save('4-evening.svg', 760, 430, b, 'Evening; from the window of the bell tower Mistress Lennadom calls the numbers to the people below, among them the smallest dancer with the 6; far behind the meadow is a pond with a shoe in it; on the left, alone in front of the closed gate, stands Oliver')

# ---- the still picture of the play
b = [heads(BLUE, '#c2410c'), ring(94, 112, 66, 4, (), 17, 19, 5), ring(266, 112, 66, 4, (), 17, 19, 5)]
for cx, names, w, c in ((94, (0, 1, 2, 3), (0, 1, 2), BLUE), (266, (1, 3, 5, 7), (0, 1, 0), '#c2410c')):
    for i, k in enumerate(names):
        x, y = spot(cx, 112, 66, i, 4)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{GOLD if i == w[-1] else "#fff"}" stroke="{INK}" stroke-width="1.7"/>', text(x, y+7, k, 19, INK, 'middle', 'font-weight="700"')]
    b += [go(cx, 112, 66, 4, p, q, c, 17, 2.8) for p, q in pairwise(w)]
b += [text(94, 212, '+ 1', 20, BLUE, 'middle', 'font-weight="700"'), text(266, 212, '× 3', 20, '#c2410c', 'middle', 'font-weight="700"')]
save('play-still.svg', 360, 228, b, 'After two steps the left plate stands on 2, and the right plate with the peg 3 is on 1 again')
