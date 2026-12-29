"""The pictures of N1 1.3. The threads are 1/2, 2/3, 3/4 and so on, and the marks near the square root of two."""
from math import gcd, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

ROPE, TWIST, EDGE, IRON = '#d9c49a', '#c0a873', '#8a7348', '#55606a'
MAKER = ('clara', dict(coat='#5b6b3f', hair='#b8703a', h=112))
R2 = sqrt(2)


def rope(x, y, w, h=26, end=''):
    """A piece of rope from x to x + w; end='cut' gives it a clean end on the right."""
    g = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{ROPE}" stroke="{EDGE}" stroke-width="1.5"/>'
    u = x+6
    while u < x+w-14:
        g += line(u, y+h-2, u+13, y+2, TWIST, 1.4); u += 17
    return g + (line(x+w, y-3, x+w, y+h+3, INK, 2.4) if end else '')


def thread(x, y, c, h=26, w=2.4):
    """A thread that is tied round the rope, with two short ends."""
    return line(x, y-3, x, y+h+3, c, w)+line(x, y+h+3, x-3, y+h+11, c, w*.7)+line(x, y+h+3, x+3, y+h+11, c, w*.7)


def knife(x, y, s=1.0):
    """The knife, with its point at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 0 L0 -44 C9 -40 13 -22 0 0 Z" fill="#dfe6ea" stroke="{INK}" stroke-width="1.3"/>'
            f'<rect x="-3" y="-72" width="12" height="29" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/></g>')


# ---- 1: the order that nobody picked up, with three cuts
b, X = [], lambda v: 60+470*v
for row, (at, look) in enumerate(((.93, 'early'), (1.2, 'late'), (1, 'good'))):
    y = 92+118*row
    b += [rope(X(0), y, X(at)-X(0), end='cut'), text(X(0), y+48, '0', 14)]
    for n in range(2, 140):
        v = 1-1/n
        if v <= at: b.append(thread(X(v), y, RED, w=2.4 if n < 9 else 1.4))
        elif n < 60: b.append(line(X(v)+(n % 7)*5+6, y+44+(n*5) % 11, X(v)+(n % 7)*5+15, y+40+(n*7) % 13, RED, 1.6))
    if row == 0: b += [text(X(v), y+52, t, 13) for v, t in ((1/2, '1/2'), (2/3, '2/3'), (3/4, '3/4'))]
    b.append(knife(X(at), y-4, .92))
    if look == 'late': b += [arrow(X(1.1), y-14, X(1.02), y-14, INK, 1.8, 7), arrow(X(1.1), y-14, X(1.18), y-14, INK, 1.8, 7)]
    b.append(text(X(1.32), y+22, {'early': '✗', 'late': '✗', 'good': '✓'}[look], 30, GREEN if look == 'good' else RED))
    if look == 'good': b.append(text(X(1), y+48, '1', 15))
save('1-order.svg', 740, 400, b, 'Three times the same rope with red threads that stand closer and closer. First the knife is too early, and threads lie on the floor. Then it is too late, and there is empty rope. The third time it stands at 1, just behind all the threads')

# ---- 2: red and blue on the rope of Edmund
lo, hi, y = 1.30, 1.53, 210


def px(v):
    return 40+(v-lo)/(hi-lo)*680


b = [rope(30, y, 700)]
for q in range(1, 61):
    for p in range(int(lo*q), int(hi*q)+2):
        if gcd(p, q) == 1 and lo < p/q < hi:
            c = RED if p*p < 2*q*q else BLUE
            top = y-max(4, 210/(q+1)**.62)
            b.append(line(px(p/q), y+26, px(p/q), top, c, 2.4 if q < 13 else 1.3))
for p, q in ((3, 2), (4, 3), (7, 5), (10, 7), (13, 9), (17, 12), (15, 11), (41, 29)):
    dx = {12: 12, 29: -14}.get(q, 0)
    b.append(text(px(p/q)+dx, y-210/(q+1)**.62-8, f'{p}/{q}', 14, RED if p*p < 2*q*q else BLUE))
b += [f'<rect x="60" y="{y+52}" width="{px(R2)-66:.1f}" height="7" rx="3" fill="{RED}" opacity=".55"/>', f'<rect x="{px(R2)+6:.1f}" y="{y+52}" width="{714-px(R2):.1f}" height="7" rx="3" fill="{BLUE}" opacity=".55"/>', text(px(R2), y+66, '?', 24, INK)]
save('2-colours.svg', 760, 292, b, 'A piece of rope with many marks. On the left all the threads are red, for example 4/3, 7/5 and 41/29, and on the right all are blue, for example 17/12, 10/7 and 3/2. Between the two colours is a question mark')

# ---- 3: the two complaints
b = []
for ox, side in ((20, -1), (400, 1)):
    mid, cut, y = ox+170, ox+170+side*62, 130
    b += [rope(ox, y, 340, 30)]
    for i, d in enumerate((160, 128, 100, 78, 60, 44, 31, 21, 13, 7, 3)):
        w = 2.8 if i < 5 else 1.7
        b += [line(mid-d, y-7, mid-d, y+37, RED, w), line(mid+d, y-7, mid+d, y+37, BLUE, w)]
    witness = mid+side*31
    b += [knife(cut, y-6, 1.05), line(cut, y-6, cut, y+38, INK, 2, 'stroke-dasharray="4 4"'), f'<circle cx="{witness}" cy="{y+15}" r="17" fill="none" stroke="{GOLD}" stroke-width="4"/>']
    b += [line(mid, y+42, mid, y+62, INK, 2), text(mid, y+80, '?', 20), arrow(witness, y+66, witness, y+37, GOLD, 3, 10)]
save('3-complaints.svg', 760, 230, b, 'Two pieces of rope. On the left the knife stands before the place, and a red thread lies behind the knife. On the right the knife stands behind the place, and a blue mark lies before the knife')

# ---- 4: the strip of paper
b, X = [], lambda v: 40+32*v
b.append(f'<rect x="{X(0)}" y="60" width="{X(20)-X(0)}" height="62" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
prev = 0
for k, c in zip(range(1, 9), ('#f0b27a', '#f6d98a', '#b9d5a2', '#9cc3d8', '#c4b3dc', '#f0b27a', '#f6d98a', '#b9d5a2'), strict=True):
    v = 20*(1-.5**k)
    b += [f'<rect x="{X(prev):.1f}" y="60" width="{X(v)-X(prev):.1f}" height="62" fill="{c}"/>', line(X(v), 60, X(v), 122, INK, 2 if k < 6 else 1)]
    if k < 5: b.append(text(X(v), 146, ('10', '15', '17.5', '18.75')[k-1] if k != 4 else '', 15))
    prev = v
b += [knife(X(20), 54, .7), text(X(20), 146, '20', 15), f'<rect x="{X(0)}" y="60" width="{X(20)-X(0)}" height="62" fill="none" stroke="{INK}" stroke-width="1.6"/>']
save('4-strip.svg', 740, 166, b, 'A strip of paper 20 long. Half is coloured, then half of the rest, and so on, with lines at 10, 15 and 17.5 that come closer and closer. The knife stands at 20')

# ---- 0: the shed
b = ['<rect width="760" height="400" fill="#dcc7a1"/>'] + [line(x, 0, x, 300, '#c9b189', 1.6) for x in range(24, 760, 38)] + ['<rect y="300" width="760" height="100" fill="#b99a6b"/>'] + [line(0, y, 760, y, '#a0824f', 1.3) for y in (326, 356)]
b += [f'<circle cx="150" cy="176" r="124" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'] + [f'<circle cx="150" cy="176" r="{r}" fill="none" stroke="{ROPE}" stroke-width="13"/><circle cx="150" cy="176" r="{r+6.5}" fill="none" stroke="{EDGE}" stroke-width="1.3"/>' for r in (44, 60, 76, 92, 108)]
b += [f'<circle cx="150" cy="176" r="22" fill="#7a5c36" stroke="{INK}" stroke-width="2"/>', '<path d="M92 330 L150 176 L208 330" fill="none" stroke="#7a5c36" stroke-width="13" stroke-linejoin="round"/>']
b += [f'<rect x="604" y="104" width="104" height="198" fill="#8d6d44" stroke="{INK}" stroke-width="3"/>', line(640, 106, 640, 300, '#6f5433', 1.6), line(674, 106, 674, 300, '#6f5433', 1.6), f'<circle cx="618" cy="208" r="5" fill="{GOLD}" stroke="{INK}"/>', line(604, 300, 708, 300, '#f8e08a', 4)]
b += [f'<path d="M{x} 96 l12 -13 m-2 13 l12 -13" stroke="{INK}" stroke-width="2" opacity=".6"/>' for x in (628, 660)]
for i, vs in enumerate(((.3, .9, .5), tuple(1-1/n for n in range(2, 20)), (.2, .4, .6, .8))):
    y = 60+44*i
    b += [f'<rect x="330" y="{y}" width="230" height="11" fill="{ROPE}" stroke="{EDGE}"/>', line(330, y-7, 330, y+5, INK, 2), line(560, y-7, 560, y+5, INK, 2)] + [line(330+210*v, y-3, 330+210*v, y+20, RED, 2) for v in vs]
b += [person(MAKER, 372, 330, 1.04, 1, 14), knife(424, 262, .8), person('oliver', 520, 330, 1, -1, 12), person('alice', 584, 334, 1, -1, -40), person('abel', 268, 336, 1, 1, -60)]
b += [f'<rect x="392" y="262" width="104" height="14" fill="#a27f4e" stroke="{INK}" stroke-width="1.6"/>', line(404, 276, 400, 340, '#7a5c36', 9), line(484, 276, 488, 340, '#7a5c36', 9), rope(396, 250, 96, 12), cat(690, 352, .8, look=-1)]
save('0-shed.svg', 760, 400, b, 'A shed with a big drum of thick rope. A woman in a leather apron stands at a bench with a knife, and two children look on. On the wall hang ropes with red threads. At the back is a second door, and light comes from below it')

# ---- the still picture of the play
b = [rope(20, 120, 300, 28, 'cut')] + [thread(20+260*(1-1/n), 120, RED, 28, 2.4 if n < 9 else 1.3) for n in range(2, 60)] + [knife(320, 114, 1.2), text(320, 190, '?', 28, INK), rope(330, 120, 70, 28), f'<rect x="20" y="206" width="380" height="2" fill="{SOFT}"/>', f'<circle cx="372" cy="52" r="20" fill="{PAPER}" stroke="{INK}"/>', text(372, 59, '!', 22, RED)]
save('play-still.svg', 420, 220, b, 'A rope with red threads that stand closer and closer, and a knife a little behind them')
