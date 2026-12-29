"""The pictures of F1 7.5."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, line, person, save, text

ROCK, ROCK2, LIT, SKY, SNOW = '#6d6577', '#544d60', '#ffd36b', '#cfe3f1', '#f4f8fb'


def stairs(x, y, w, h, n, depth, c=ROCK, c2=ROCK2):
    """n steps that go up to the right from the foot (x, y); each step is w wide and h high."""
    d = f'M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))
    return f'<path d="{d} V{y+depth} H{x} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+k*w, y-k*h, x+k*w, y-(k+1)*h, c2, 3) for k in range(n))


def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


def clock(x, y, s=1.0, on=False, ice=False, num=None):
    """A lamp above the cloud; its foot is at (x, y). Under the glass hangs a letter, below it are the clockwork and the crank."""
    g = f'<circle cx="0" cy="-78" r="26" fill="{LIT}" opacity=".45"/>' if on else ''
    g += f'<path d="M0 0 V-60 M-9 0 H9" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M-9 -66 L-11 -88 H11 L9 -66 Z" fill="{LIT if on else "#8b8a86"}" stroke="{INK}" stroke-width="1.8"/><path d="M-14 -88 L0 -99 L14 -88 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -68 C-6 -73 -1 -77 0 -83 C2 -77 6 -73 0 -68 Z" fill="#e8762c"/>'
    g += f'<rect x="-13" y="-61" width="26" height="24" rx="2" fill="{PAPER}" stroke="{GOLD}" stroke-width="2.6"/>'
    g += text(0, -43, str(num), 17 if num < 100 else 13) if num is not None else ''.join(line(-8, v, 8 if v < -44 else 2, v, INK, 1.4) for v in (-54, -49, -44))
    g += f'<rect x="-10" y="-33" width="20" height="16" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M10 -25 H18 V-16 H24" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    if ice: g += '<path d="M-19 -66 Q-25 -48 -17 -33 Q0 -26 17 -32 Q26 -48 19 -65 Q0 -74 -19 -66 Z" fill="#a9d6ea" stroke="#4d8fb0" stroke-width="2" opacity=".93"/><path d="M-10 -58 l7 -5 M-12 -48 l14 -11 M4 -38 l8 -7" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def flight(x, y, w, h, n, depth):
    """Stairs with snow on each step."""
    return stairs(x, y, w, h, n, depth)+''.join(f'<path d="M{x+k*w} {y-(k+1)*h} q{w/2} -6 {w} 0 v3 h{-w} Z" fill="{SNOW}" stroke="#b9cbd8" stroke-width="1"/>' for k in range(n))


# ---- 1: ten letters
W, H, w, h = 760, 450, 62, 24
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', '<circle cx="86" cy="74" r="26" fill="#fff6d8"/>', flight(120, 420, w, h, 10, 60), f'<path d="M740 180 H{W} V{H} H740 Z" fill="{ROCK}"/>']
b += [clock(120+k*w+40, 420-(k+1)*h, .92, False, k == 0) for k in range(10)]
b += [person('abel', 46, 430, .92, 1), person('alice', 110, 414, .84, 1, 40), person('oliver', 260, 348, .84, -1, 60)]
b += [cloud(60, 446, 1.35, '#ffffff', 1), cloud(210, 462, 1.3, '#ffffff', 1), cloud(360, 470, 1.3, '#ffffff', 1), cloud(560, 474, 1.5, '#ffffff', 1), cloud(720, 470, 1.2, '#ffffff', 1)]
save('1-letters.svg', W, H, b, 'Above the cloud, under a cold blue sky: a snowy staircase with ten lamps, each with a letter behind glass, a clockwork and a crank; the lowest letter is under a lump of ice; Alice, Oliver and Professor Abel stand at the bottom')

# ---- 2: three bad letters
W, H = 760, 300
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']


def envelope(x, y, n):
    return f'<g transform="translate({x} {y})"><rect x="-74" y="-46" width="148" height="92" rx="4" fill="#f3e3bd" stroke="{INK}" stroke-width="2.2"/><path d="M-74 -44 L0 8 L74 -44" fill="none" stroke="#b79a5c" stroke-width="2"/></g>'+f'<circle cx="{x}" cy="{y+18}" r="19" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, y+26, n, 24)


b += [envelope(130, 205, 'n'), f'<path d="M96 154 C70 60 190 60 166 150" fill="none" stroke="{RED}" stroke-width="4"/><path d="M158 140 l8 13 l10 -11" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>', text(131, 70, '+ 1', 28, RED)]
b += [envelope(380, 205, 'n'), f'<path d="M346 154 C320 60 440 60 416 150" fill="none" stroke="{BLUE}" stroke-width="4"/><path d="M408 140 l8 13 l10 -11" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>', text(381, 70, '=', 32, BLUE)]
for k in range(4):
    x, y, s = 592+k*36, 226-k*52, 1-.17*k
    b += [f'<g transform="translate({x} {y}) scale({s})"><rect x="-46" y="-28" width="92" height="56" rx="4" fill="#f3e3bd" stroke="{INK}" stroke-width="2.2"/><path d="M-46 -26 L0 6 L46 -26" fill="none" stroke="#b79a5c" stroke-width="2"/></g>', f'<path d="M{x-40*s} {y-30*s} q-14 -18 6 -30" fill="none" stroke="{GREEN}" stroke-width="3.4"/><path d="M{x-40*s-3} {y-30*s-24} l10 -6 l1 12" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>']
b += [text(706, 28, '. . .', 26, GREEN)]
save('2-bad.svg', W, H, b, 'Three envelopes: the first has an arrow back to itself with plus 1, the second has an arrow back to itself with an equals sign, and from the third an arrow leads up to the next envelope, and from there to the next, without an end')

# ---- 3: two ways
W, H, w, h = 760, 400, 58, 40
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>']
w2 = 50
b += [flight(14, 372, w, h, 6, 60), f'<path d="M692 132 H748 V400 H692 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/><path d="M690 146 V390" stroke="{ROCK}" stroke-width="6"/>', flight(394, 372, w2, h, 6, 60), f'<path d="M692 132 q28 -6 56 0 v3 h-56 Z" fill="{SNOW}"/>']
b += [clock(14+k*w+30, 372-(k+1)*h, .8) for k in range(6)]+[clock(394+k*w2+15, 372-(k+1)*h, .8)+text(394+k*w2+37, 372-(k+1)*h-30, str(2**k), 20, RED) for k in range(6)]
for t, c in ((5, RED), (4, BLUE), (3, GREEN)):
    b += [f'<path d="M{14+j*w+30} {372-(j+1)*h-88-(t-3)*9} q-4 -20 -26 {-14} q-24 4 {-w+26} {h+14}" fill="none" stroke="{c}" stroke-width="3"/>' for j in range(1, t+1)]
b += [person('oliver', 62, 332, .74, 1, 30), person('alice', 724, 132, .74, -1), line(380, 0, 380, H, '#fff', 5), f'<rect x="0" y="372" width="{W}" height="28" fill="{ROCK2}"/>']
b += [f'<path d="M{394+j*w2+18} {372-(j+1)*h-86} q10 -34 {w2-12} {-h+6}" fill="none" stroke="{INK}" stroke-width="3"/><path d="M{394+(j+1)*w2-4} {372-(j+2)*h-89} l12 7 l-10 8" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for j in range(5)]
save('3-two-ways.svg', W, H, b, 'Two staircases: on the left Oliver, and three coloured paths that each go down from an upper lamp to the lowest one; on the right Alice at the top, and one path up, with the numbers 1, 2, 4, 8, 16, 32 written beside the lamps')

# ---- 4: one more than all of them
W, H, u = 560, 330, 19
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
col = ('#e8762c', '#e2b13c', '#7fa650', '#5b8db8', '#8d6bb0')
for r in range(4):
    y, x = 34+r*76, 40
    for k in range(r+1):
        b += [f'<rect x="{x+j*u}" y="{y}" width="{u}" height="24" fill="{col[k]}" stroke="{INK}" stroke-width="1.3"/>' for j in range(2**k)]
        x += 2**k*u
    b += [f'<rect x="{x}" y="{y}" width="{u}" height="24" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="4 3"/>', text(x+u+14, y+20, str(2**(r+1)-1), 22, INK, 'start')]
    b += [f'<rect x="{40+j*u}" y="{y+27}" width="{u}" height="24" fill="{col[r+1]}" stroke="{INK}" stroke-width="1.3"/>' for j in range(2**(r+1))]+[text(40+2**(r+1)*u+14, y+47, str(2**(r+1)), 22, INK, 'start')]
b += [clock(486, 236, 1.7, True)]
save('4-one-more.svg', W, H, b, 'Four pairs of bars: 1 and 2, 1 plus 2 and 4, 1 plus 2 plus 4 and 8, 1 plus 2 plus 4 plus 8 and 16; the upper bar is always one square shorter, and the missing square is dashed in red')

# ---- the play, standing still
b = ['<rect width="420" height="260" fill="#fffdf7"/>']
at = {(5, 0): (210, 34), (4, 0): (130, 92), (3, 0): (290, 92), (3, 1): (80, 150), (2, 0): (180, 150), (2, 1): (260, 150), (1, 0): (330, 150), (2, 2): (50, 210), (1, 1): (114, 210)}
for p, q in (((5, 0), (4, 0)), ((5, 0), (3, 0)), ((4, 0), (3, 1)), ((4, 0), (2, 0)), ((3, 0), (2, 1)), ((3, 0), (1, 0)), ((3, 1), (2, 2)), ((3, 1), (1, 1))): b += [line(*at[p], *at[q], INK, 2)]
for (n, _), (x, y) in at.items(): b += [f'<rect x="{x-20}" y="{y-16}" width="40" height="32" rx="3" fill="{col[5-n]}" stroke="{INK}" stroke-width="1.8"/>', text(x, y+8, str(n), 22, '#fff' if n != 4 else INK)]
b += [text(330, 226, '?', 46, RED)]
save('play-still.svg', 420, 260, b, 'A tree of letters: 5 asks 4 and 3, 4 asks 3 and 2, 3 asks 2 and 1; nine letters in all')
