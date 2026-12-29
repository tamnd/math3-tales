"""The pictures of P1 2.5: the drum, the pots with all that is still to come, sixteen cases, and the play."""
import random
from math import log2

from kit import BLUE, GOLD, INK, RED, SKIN, WOOD, cat, line, person, save, text

GREY, YELLOW, VIOLET = '#8b8f98', '#f2c230', '#7c3aed'


def corlod(x, y, s=1.0, look=1, arm=None):
    return person(('sorrel', dict(coat='#b3563c', hair='#6a4a2c')), x, y, s, look, arm) + f'<path d="M-14 -88 Q0 -78 13 -88 L14 -78 Q0 -70 -4 -72 L-8 -40 H-18 L-14 -76 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4" transform="translate({x} {y}) scale({s*look} {s})"/>'


def drum(x, y, s=1.0, balls=((0, 0, 1),)):
    """A wooden drum with a crank on a stand; balls are (x, y, red)."""
    b = ''.join(f'<circle cx="{u}" cy="{v}" r="7" fill="{RED if r else "#fff"}" stroke="{INK}" stroke-width="1.5"/>' for u, v, r in balls)
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 66 L0 0 L46 66 M-34 48 H34" fill="none" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/><circle r="46" fill="#efe0c2" stroke="{WOOD}" stroke-width="8"/>'
            f'<circle r="33" fill="#faf8f3" stroke="{INK}" stroke-width="1.4"/>{b}<path d="M0 -50 L0 -62 H22 V-54" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>')


def crown(x, y, s=1.0):
    return f'<path d="M-17 0 L-20 -18 L-9 -8 L0 -22 L9 -8 L20 -18 L17 0 Z" transform="translate({x} {y}) scale({s})" fill="{GOLD}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'


def cases(seed, power, n=8, days=2**14):
    r = random.Random(seed)
    return [[d for d in range(1, days + 1) if r.random() < 1 / d**power] for _ in range(n)]


# ---- 1: the first day of the drum
b = ['<rect width="720" height="360" fill="#e3edee"/>'] + [line(x, 0, x, 286, '#c4d5d8', 1.4) for x in range(24, 720, 48)] + [line(0, y, 720, y, '#c4d5d8', 1.4) for y in range(-2, 286, 48)]
b += ['<rect y="286" width="720" height="74" fill="#cfc8b8"/>', line(0, 286, 720, 286, INK, 1.6)]
b += [f'<path d="M22 222 H178 Q174 280 142 280 H58 Q26 280 22 222 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M14 222 H186" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M40 218 V190 H56 V198" fill="none" stroke="{GOLD}" stroke-width="5"/>', cat(120, 219, .74)]
b += [drum(300, 216, 1.35, ((4, 18, 1),)), person(('magnus', dict(coat='#6d5b45', hair='#5b4a3a', h=138)), 408, 344, 1.08, -1, 24), f'<rect x="392.5" y="209" width="15" height="6.5" fill="{SKIN}"/>', line(393, 213, 398, 213, INK, 1.8), line(401, 213, 406, 213, INK, 1.8)]
b += [person('oliver', 494, 344, 1.04, -1), person('alice', 540, 348, 1.04, -1), corlod(604, 344, 1.08, -1), person(('oliver', dict(h=84, coat='#a7436b', hair='#3a2b22')), 672, 346, 1.0, -1), crown(673, 270, .92)]
save('5-drum.svg', 720, 360, b, 'A wooden drum with a crank and one red ball; a man reaches for it with his eyes shut, and a small boy with a crown looks on')

# ---- 2: all that is still to come
b = ['<rect width="720" height="350" fill="#faf8f3"/>']
B, H, W = 292, 330, 48
for i in range(6):
    x, y = 52 + 60 * i, B
    for d in range(2**i + 1, 2**(i + 1) + 1):
        h = H / d; y -= h; b += [f'<rect x="{x}" y="{y:.2f}" width="{W}" height="{h:.2f}" fill="{YELLOW}" stroke="{INK}" stroke-width="{1.4 if i < 3 else .6}"/>']
        if i < 3: b += [text(x + W / 2, y + h / 2 + 5, f'1/{d}', 15 if i < 2 else 13)]
    b += [text(x + W / 2, B + 24, str(2**(i + 1)) if i == 0 else f'{2**i+1} - {2**(i+1)}', 13)]
b += [line(36, B, 408, B, INK, 2), line(36, B - H / 2, 408, B - H / 2, RED, 2.4, 'stroke-dasharray="8 6"'), text(30, B - H / 2 + 5, '1/2', 15, RED, 'end')]
X, Y, S = 452, 62, 230
b += [f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="#fff" stroke="{INK}" stroke-width="3"/>']
y, d = 0, 2
for row in range(6):
    x = 0
    while d < 2**(row + 2):
        q = S / d; b += [f'<rect x="{X+x:.2f}" y="{Y+y:.2f}" width="{q:.2f}" height="{q:.2f}" fill="#9db8d9" stroke="{INK}" stroke-width="{1.2 if d < 16 else .5}"/>']
        if d < 8: b += [text(X + x + q / 2, Y + y + q / 2 + 5, f'1/{d*d}', 17 if d < 4 else 12)]
        x += q; d += 1
    y += S / 2**(row + 1)
save('5-pots.svg', 720, 350, b, 'Six columns that all reach above one half, and a square box in which smaller and smaller squares find room')

# ---- 3: sixteen cases
b, X, D = ['<rect width="720" height="372" fill="#faf8f3"/>'], 70, 44
for j in range(15): b += [line(X + D * j, 18, X + D * j, 340, '#e2ddd0', 1)] + ([text(X + D * j, 361, str(2**j), 14)] if j in (0, 2, 4, 6, 8, 10, 12, 14) else [])
for _part, (rows, y0, c) in enumerate(((cases(26, 1), 30, RED), (cases(1, 2), 200, BLUE))):
    for i, red in enumerate(rows):
        y = y0 + 19 * i
        b += [line(X, y, X + D * 14, y, '#b9b4a8', 1)] + [f'<circle cx="{X+D*log2(d):.1f}" cy="{y}" r="4.8" fill="{c}"/>' for d in red]
b += [drum(30, 92, .36, ((0, 0, 1),)), drum(20, 262, .3, ((0, 0, 1),)), drum(44, 262, .3, ((0, 0, 1),)), line(X - 60, 181, X + D * 14, 181, INK, 1.4, 'stroke-dasharray="4 4"')]
save('5-cases.svg', 720, 372, b, 'Eight lines with red points that go on to the right edge, and eight lines with blue points only at the left edge')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>', drum(110, 120, 1.25, ((-12, 14, 0), (8, 18, 1), (0, -2, 0), (18, 2, 0)))]
red = cases(26, 1)[0]
for j in range(13):
    y = 22 + 20 * j; lo, hi = (0, 1) if j == 0 else (2**(j - 1), 2**j)
    b += [f'<rect x="270" y="{y}" width="330" height="15" rx="4" fill="#ece7da"/>', text(258, y + 12, str(hi), 12, GREY, 'end')] + [f'<circle cx="{278+314*(d-lo)/(hi-lo):.1f}" cy="{y+7.5}" r="6" fill="{RED}"/>' for d in red if lo < d <= hi]
save('play-still.svg', 640, 290, b, 'A drum with one red ball among white ones, and rows of days with red points')
