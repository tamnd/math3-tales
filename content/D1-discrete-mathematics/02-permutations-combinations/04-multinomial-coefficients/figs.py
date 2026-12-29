"""The pictures of D1 2.4. The twelve hoists and the 72 signals after the washing are computed."""
from itertools import permutations

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

SEA, SKY = '#a9cfdd', '#e6f1f5'
OIL, HEMP = '#8f9a3c', '#c9a66b'
COAT = dict(B=OIL, D='#4a6a8a', Y='#f3ecd9', W='#b8372e', R='#6b5b4a', C='#4a6a78', P='#1f7a70', K='#2b2a2e', E='#4a5560', O='#2f6f8f')
NAVY, BLUE, YELLOW, BLACK, BROWN = '#26365e', '#1d4ed8', '#e3b21c', '#2b2a2e', '#8a5a2b'


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def waves(spots):
    return [f'<path d="M{x} {y} q7 -6 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in spots]


def brennisk(x, y, s=1.0, look=1, arm=None):
    """The bridge master in oilskins, with a rope as a belt, the hammer in it and the seal of the ropemaker at the end."""
    g = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), x, y, s, look, arm)
    hat = f'<path d="M-19 -100 C-22 -132 15 -130 16 -101 L25 -96 C10 -99 -14 -98 -27 -91 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    coat = f'<path d="M-2 -62 L13 -62 L16 -16 L-7 -16 Z" fill="{OIL}"/><path d="M3 -74 L4 -17" stroke="{INK}" stroke-width="1.1"/>'
    hammer = '<path d="M-10 -52 L-14 -24" stroke="#8a6a48" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-58" width="17" height="8" rx="2" fill="#6b7280"/>'
    belt = f'<path d="M-14 -44 H15 M9 -44 C12 -36 9 -32 12 -26" stroke="{HEMP}" stroke-width="5" fill="none"/><path d="M-14 -44 H15" stroke="#8a6a3c" stroke-width="5" stroke-dasharray="1.5 4"/><circle cx="12" cy="-22" r="6" fill="{RED}" stroke="{INK}"/>'
    front = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), 0, 0, 1, 1, arm)
    a = front[front.index('<line x1="7" y1="-70.0"'):front.index('<circle cx="0"')]
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{coat}{hammer}{belt}{a}{hat}</g>'


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker, standing, with a roll of ropes under her arm."""
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.08, 1, -52)
    bulk = '<path d="M-19 -102 C-42 -86 -42 -44 -34 -16 H36 C42 -48 38 -86 19 -102 Z" fill="#4a6a8a"/>'
    roll = ''.join(f'<ellipse cx="{24+3*i}" cy="{-62+3*i}" rx="17" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3)) + '<ellipse cx="30" cy="-56" rx="7" ry="4" fill="#5a4632"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{bulk}{roll}<g transform="scale(1.08)">{front}</g></g>'


TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'


def watch(x, y, s=1.0, look=1, arm=(24, -62)):
    """The night watch in the red coat and the tall hat."""
    c, (ax, ay) = COAT['W'], arm
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    g += ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-119" r="14" fill="{SKIN}"/><path d="M13 -121 l6 5 l-6 2 Z" fill="{SKIN}"/><path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 -111 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{TALL}</g>'


def clerk(kind, x, y, s=1.0, look=1, arm=(32, -66)):
    """A clerk of the town hall, standing: 'R' is broad, 'C' is tall, and 'K' signs for the mayor."""
    h, w = dict(R=(120, 21), C=(144, 12), K=(128, 13))[kind]
    c, top, (ax, ay) = COAT[kind], -h+17, arm
    g = f'<path d="M-7 -20 V-3 H0 M7 -20 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-{w*.75:.0f} {top+22} H{w*.75:.0f} L{w} -18 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    if kind == 'K': g += f'<path d="M2 {top+17} L10 {top+17} L6 {top+34} Z" fill="#fff"/><path d="M-13 {top+26} L12 -34" stroke="{GOLD}" stroke-width="4"/>'
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/><circle cx="0" cy="{top}" r="15" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-15 {top+4} C-20 {top-14} -8 {top-18} -3 {top-16} C-8 {top-6} -8 {top} -15 {top+4} Z" fill="#8d8a86"/><path d="M6 {top+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-15 {top+5} C-20 {top-18} 10 {top-24} 15 {top-5} C4 {top-8} -6 {top-8} -15 {top+5} Z" fill="#8d4a2a"/><circle cx="-11" cy="{top-13}" r="8" fill="#8d4a2a"/>',
          'K': f'<path d="M-15 {top+5} C-19 {top-4} -16 {top-10} -9 {top-10} C-8 {top-4} -9 {top+2} -15 {top+5} Z" fill="#b9a27a"/><path d="M-9 {top-12} q8 -5 16 -1" fill="none" stroke="#b9a27a" stroke-width="2"/>'}[kind]
    g += f'<circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    if kind != 'R': g += f'<path d="M4 {top+6} q4 {3 if kind == "C" else 1} 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def baker(x, y, s=1.0, look=1, arm=None):
    """The baker: a white coat and a soft white hat."""
    hat = f'<path d="M-15 -120 C-30 -128 -22 -146 -8 -142 C-2 -154 14 -150 14 -140 C26 -140 26 -124 14 -120 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -120 H14" stroke="{INK}" stroke-width="3"/>'
    return person(('edmund', dict(h=130, coat=COAT['Y'], hair='#5a4632')), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def flag(x, y, w, h, k, edge=1.4):
    """Flag number k of the drawer; (x, y) is the corner at the top left."""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{(RED, BLUE, YELLOW, "#fff", BLACK, GREEN)[k]}" stroke="{INK}" stroke-width="{edge}"/>'
    if k == 5: g += f'<rect x="{x+edge/2:.1f}" y="{y+h*.3:.1f}" width="{w-edge:.1f}" height="{h*.4:.1f}" fill="#6fa8dc"/><rect x="{x+w*.42:.1f}" y="{y+h*.2:.1f}" width="{w*.16:.1f}" height="{h*.6:.1f}" fill="{BROWN}"/>'
    return g


LINEN = '#f7edd4'


def letter(x, y, w, h, c, mark=''):
    """A pillowcase with a letter: 'p' has a patch, 'b' a burn, 'g' the trace of a gull and 'k' a button."""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="3" fill="{LINEN}" stroke="{INK}" stroke-width="1.6"/>' + text(x+w*.42, y+h*.79, c, round(h*.82))
    u, v, r = x+w*.86, y+h*.26, h*.17
    if mark == 'p': g += f'<rect x="{u-r:.1f}" y="{v-r:.1f}" width="{2*r:.1f}" height="{2*r:.1f}" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>'
    if mark == 'b': g += f'<path d="M{u-r:.1f} {v+r:.1f} C{u-r:.1f} {v-r*.6:.1f} {u:.1f} {v-r*1.3:.1f} {u:.1f} {v-r*1.3:.1f} C{u:.1f} {v-r*1.3:.1f} {u+r:.1f} {v-r*.6:.1f} {u+r:.1f} {v+r:.1f} Z" fill="#7a4a22"/>'
    if mark == 'g': g += f'<path d="M{u-r:.1f} {v:.1f} q{r:.1f} {-r*1.6:.1f} {2*r:.1f} 0 q{-r*.2:.1f} {r*2.4:.1f} {-r:.1f} {r*1.1:.1f} q{-r*.9:.1f} {r*.9:.1f} {-r:.1f} {-r*1.1:.1f} Z" fill="#8a9a6a"/>'
    if mark == 'k': g += f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{r:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
    return g


def word(x, y, marks, w=52, h=38, gap=5, name='BANANA', top=14, tail=14):
    """A rope with the letters of a word, one under the other."""
    return line(x, y, x, y+top+len(name)*(h+gap)+tail, '#8a6a3c', 3) + ''.join(letter(x, y+top+i*(h+gap), w, h, c, m) for i, (c, m) in enumerate(zip(name, marks, strict=True)))


def washed():
    """The signals that are left, in three heaps: no red, one red, two reds."""
    seen = {tuple(0 if k == 3 else k for k in s) for s in permutations(range(6), 3)}
    return [sorted(s for s in seen if s.count(0) == n) for n in range(3)]


if __name__ == '__main__':
    # ---- 1: the name of the boat
    b = [f'<rect width="800" height="480" fill="{SKY}"/><rect y="170" width="800" height="310" fill="{SEA}"/>', '<path d="M520 170 C600 138 710 140 800 170 Z" fill="#bcd0a4"/>']
    b += [f'<path d="M662 154 L668 74 H696 L702 154 Z" fill="#d8ccb4" stroke="{INK}" stroke-width="1.8"/><path d="M660 74 H704 V64 H660 Z" fill="#b9a98a" stroke="{INK}" stroke-width="1.8"/><path d="M682 64 V28" stroke="#7a5a3a" stroke-width="4"/>']
    b += waves(((330, 200), (460, 214), (740, 196), (360, 270), (590, 230), (20, 210)))
    b += ['<path d="M150 390 V14" stroke="#7a5a3a" stroke-width="11"/><path d="M150 26 H206" stroke="#7a5a3a" stroke-width="7"/>', word(200, 26, ' gkp b', 74, 42, 4, top=6, tail=60)]
    b += [person(('clara', dict(h=132, coat='#c98a1b', hair='#4a3426')), 88, 400, 1.2, 1, -34)]
    b += [f'<path d="M10 366 H322 C316 420 290 452 262 462 H62 C34 448 16 410 10 366 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="2.6"/><path d="M14 386 H318" stroke="{BROWN}" stroke-width="5"/>']
    b += [f'<path d="M216 338 H306 V368 H216 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', *(f'<path d="M{x} 336 q12 -24 34 -16 q-20 2 -22 18 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.6"/>' for x in (222, 244, 266))]
    b += ['<path d="M350 380 H800 V480 H350 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="2.5"/>', *(line(x, 380, x-20+x/20, 480, '#a5774a', 1.8) for x in range(380, 830, 54))]
    b += [f'<path d="M402 392 H474 V436 H402 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', person('oliver', 438, 396, 1.16, -1, 40)]
    b += [line(508+15*i+10*(i//6), 424, 504+15*i+10*(i//6), 450, '#fff', 4.5) for i in range(12)]
    b += [fendrisk(744, 412, 1.24, -1, 26), f'<path d="M676 318 L712 312 L716 352 L680 358 Z" fill="#7a2f2a" stroke="{INK}" stroke-width="2"/><path d="M680 358 L716 352 V360 L681 366 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', cat(590, 404, .95)]
    save('4-banana.svg', 800, 480, b, 'A yellow boat with six flags on the mast, and on each flag is a letter. Together they are the word BANANA. On the landing Oliver sits on a box beside twelve chalk strokes, and a thin man in a blue coat holds a thick book')

    # ---- 2: twelve hoists, one word
    b = []
    for n, (a, k) in enumerate((a, k) for k in ('k ', ' k') for a in permutations('pbg')):
        b += [word(14+66*n+(6 if n > 5 else 0)-3, 6, ' '+a[0]+k[0]+a[1]+k[1]+a[2], 52, 38, 5)]
    save('4-twelve.svg', 800, 294, b, 'Twelve ropes, and on each of them hangs the word BANANA. The patch, the burn, the trace of the gull and the button sit on other letters each time')

    # ---- 3: the washing
    b = [f'<rect width="800" height="470" fill="{SKY}"/>']
    for x, w, h, c in ((0, 130, 190, '#e8c9a0'), (130, 110, 220, '#d9b8a8'), (240, 140, 180, '#e6dcc0'), (380, 120, 214, '#c9d3b8'), (500, 150, 186, '#e8c9a0'), (650, 150, 216, '#d5c4d8')):
        b += [f'<path d="M{x} 300 V{300-h} L{x+w/2} {262-h} L{x+w} {300-h} V300 Z" fill="{c}" stroke="{SOFT}" stroke-width="1.6"/>']
    b += ['<path d="M0 292 H800 V470 H0 Z" fill="#d6cbb4"/>', '<path d="M0 60 C260 104 540 104 800 60" fill="none" stroke="#8a6a3c" stroke-width="4"/><path d="M0 172 C260 212 540 212 800 172" fill="none" stroke="#8a6a3c" stroke-width="4"/>']
    for y0, sag, ks in ((60, 33, (0, 1, 0, 2, 4, 0, 5, 0, 1, 0, 2)), (172, 30, (5, 0, 4, 0, 0, 1, 2, 0, 0, 5, 4))):
        b += [flag(16+71*i, y0+sag*(1-((16+71*i+28-400)/400)**2)+1, 56, 42, k) for i, k in enumerate(ks)]
    b += [f'<path d="M{x} {y} q-5 9 0 12 q5 -3 0 -12 Z" fill="#e58a8a"/>' for x, y in ((46, 118), (188, 140), (402, 148), (544, 146), (118, 252), (330, 266), (616, 256), (258, 262))]
    b += [brennisk(56, 408, 1.14, 1), dallisk(136, 404, 1.06, 1), baker(222, 404, 1.12, 1)]
    b += [person('oliver', 356, 416, 1.24, 1, -30), f'<path d="M388 336 L430 420" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/>']
    b += [f'<path d="M322 392 C324 440 344 456 366 458 H510 C534 456 552 440 554 392 Z" fill="#9a7448" stroke="{INK}" stroke-width="2.4"/><ellipse cx="438" cy="392" rx="116" ry="17" fill="#e58a8a" stroke="{INK}" stroke-width="2.4"/><path d="M328 424 H548" stroke="#5a4632" stroke-width="5"/><path d="M380 392 q12 -6 24 0 t24 0 M456 396 q12 -6 24 0 t24 0" fill="none" stroke="#fff" stroke-width="2.4"/>']
    b += [watch(608, 410, 1.1, -1), clerk('K', 676, 408, 1.1, -1), fendrisk(756, 404, 1.16, -1, 40)]
    save('4-washing.svg', 800, 470, b, 'On a square two long ropes are full of wet flags. They are blue, yellow, black and striped, and very many are red, but none is white. Oliver stands at a big tub with pink water, and six grown-ups look up at the ropes')

    # ---- 4: what is left
    b, x = [], 12
    for heap in washed():
        cols = len(heap)//4
        b += [f'<rect x="{x-8}" y="54" width="{40*cols+4}" height="312" rx="10" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>', text(x+20*cols-6, 42, len(heap), 40)]
        b += [flag(x+40*(i % cols), 64+76*(i//cols)+21*j, 28, 19, k, 1) for i, s in enumerate(heap) for j, k in enumerate(s)]
        x += 40*cols+28
    save('4-left.svg', 800, 374, b, 'The 72 signals that are left, in three heaps. In the first heap are 24 signals without red, in the second 36 with one red flag, and in the third 12 with two red flags')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{SKY}"/>', word(60, 4, 'p k ', 104, 50, 6, 'ANNA', 8, 14), f'<path d="M196 124 h48 m-15 -12 l15 12 l-15 12" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>', word(300, 44, '    ', 58, 34, 4, 'ANNA', 6, 10)]
    save('play-still.svg', 418, 250, b, 'On the left hangs the word ANNA from close to, with a patch on one A and a button on one N. On the right is the same word from far away, and there the patch and the button cannot be seen')
