"""The pictures of D11 3.2. The table, the strings and the stair are computed in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, RED, SKIN, arrow, line, save, text
from sums import START, WAY, star, states

WOOD, DARK = '#b98a55', '#6b4526'
WHO = ('fat', 'son', 'feather', 'sailor', 'chips')


def m(v): return f'−{-v}' if v < 0 else str(v)


def head(x, y, who, s=1.0):
    """The five of the round table: the fat man, his elder son, the woman with the feather, the sailor, the man with the chips."""
    c, r, hat = {'fat': ('#5f8f6b', 21, '<path d="M-22 -10 H22 M-13 -11 V-26 H13 V-11" fill="#3b3a36" stroke="#3b3a36" stroke-width="4" stroke-linejoin="round"/>'),
                 'son': (RED, 14, f'<path d="M-14 -5 A14 14 0 0 1 14 -5 H21" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'),
                 'feather': ('#8c5a78', 15, '<path d="M-17 2 C-22 -20 22 -20 17 2 L20 12 M-17 2 L-20 12" fill="none" stroke="#7a5230" stroke-width="5"/><path d="M-22 -7 C-14 -24 14 -24 22 -7 Z" fill="#5c3a56"/><path d="M12 -16 C16 -36 28 -40 32 -34 C30 -24 22 -18 12 -16 Z" fill="#d9a41c"/>'),
                 'sailor': ('#e9e6de', 16, '<path d="M-15 -6 H15 L10 -19 H-10 Z" fill="#35506e"/><path d="M-10 9 C-6 18 6 18 10 9" fill="none" stroke="#7a5230" stroke-width="4"/>'),
                 'chips': ('#a98a5b', 16, '<path d="M-15 -4 C-14 -20 14 -20 15 -4 L8 -8 L2 -5 L-5 -9 Z" fill="#b8501e"/>')}[who]
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M{-r-7} {r+22} C{-r-7} {r} {r+7} {r} {r+7} {r+22} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>{hat}<circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/><path d="M-4 {r*.5:.1f} q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/></g>'


def seat(i, cx, cy, r): return cx+r*sin(2*pi*i/5), cy-r*cos(2*pi*i/5)


def saucer(x, y, v, r=24):
    """A saucer with its marbles: white ones one has, red ones one owes."""
    g, n = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#dfe7ea" stroke="{INK}" stroke-width="1.8"/>', abs(v)
    for k in range(n):
        a = 2*pi*k/n if n > 1 else 0; d = 0 if n == 1 else r*.42
        g += f'<circle cx="{x+d*sin(a):.1f}" cy="{y-d*cos(a):.1f}" r="{r*.34:.1f}" fill="{RED if v < 0 else "#fff"}" stroke="{INK}" stroke-width="1.6"/>'
    return g


def table(cx, cy, x, s=1.0, call=None):
    g = f'<circle cx="{cx}" cy="{cy}" r="{112*s:.1f}" fill="{WOOD}" stroke="{DARK}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{100*s:.1f}" fill="none" stroke="{DARK}" stroke-width="1.4" opacity=".5"/>'
    for i in range(5):
        a, b = seat(i, cx, cy, 152*s); g += head(a, b-6, WHO[i], 1.12*s)
    for i in range(5): g += saucer(*seat(i, cx, cy, 72*s), x[i], 26*s)
    if call is not None:
        a, b = seat(call, cx, cy, 72*s)
        for j in ((call-1) % 5, (call+1) % 5):
            c, d = seat(j, cx, cy, 72*s); g += arrow(c+(a-c)*.36, d+(b-d)*.36, c+(a-c)*.66, d+(b-d)*.66, INK, 3, 10)
    return g


def strings(cx, cy, x, r, stay=None, size=25):
    """The star: a string from each one to the next but one, with the square of the difference on it. String i passes player i."""
    g, sq = '', star(x)
    for i in range(5):
        (a, b), (c, d) = seat((i-1) % 5, cx, cy, r), seat((i+1) % 5, cx, cy, r); g += line(a, b, c, d, GOLD if i == stay else BLUE, 4)
    for i in range(5):
        (a, b), (c, d) = seat((i-1) % 5, cx, cy, r), seat((i+1) % 5, cx, cy, r); mx, my = (a+c)/2, (b+d)/2
        g += f'<rect x="{mx-19:.1f}" y="{my-15:.1f}" width="38" height="30" rx="5" fill="#fff8ea" stroke="{GOLD if i == stay else BLUE}" stroke-width="2.4"/>'+text(mx, my+size*.33, sq[i], size, INK)
    for i in range(5):
        a, b = seat(i, cx, cy, r); v = x[i]
        g += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="22" fill="{RED if v < 0 else "#fff"}" stroke="{INK}" stroke-width="2"/>'+text(a, b+9, m(v), 25, '#fff' if v < 0 else INK)
    return g


if __name__ == '__main__':
    S = states(); f = [sum(star(x)) for x in S]
    # ---- 1: the slide of the cake and the stair
    b = ['<rect width="760" height="380" fill="#f3ead6"/>', line(30, 330, 360, 330, DARK, 6), line(400, 330, 734, 330, DARK, 6)]
    for k in range(7):
        h = 256/2**k; x = 40+45*k
        b += [f'<rect x="{x}" y="{327-h:.1f}" width="38" height="{h:.1f}" fill="#efc989" stroke="{DARK}" stroke-width="2"/><rect x="{x}" y="{327-h:.1f}" width="38" height="{min(h*.24, 22):.1f}" fill="#b0304a" stroke="{DARK}" stroke-width="1.4"/>']
        if k < 5: b += [text(x+19, 318-h, ('1', '1/2', '1/4', '1/8', '1/16')[k], 21, INK)]
    b += [f'<circle cx="59" cy="50" r="10" fill="#c1121f" stroke="{INK}" stroke-width="1.4"/><path d="M59 40 C60 30 66 26 72 26" fill="none" stroke="#4d7a3a" stroke-width="2.4"/>']
    n = 7
    for k in range(n):
        x, h = 408+45*k, 42*(n-1-k)
        b += [f'<rect x="{x}" y="{327-h}" width="45" height="{h}" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/>' if h else '', text(x+22, 318-h, n-1-k, 21, INK)]
        if k < n-1: b += [arrow(x+34, 318-h-24, x+58, 318-h+10, RED, 3, 9)]
    save('2-slide.svg', 760, 380, b, 'On the left seven pieces of cake: 1, a half, a quarter, an eighth, a sixteenth and two smaller ones, and none of them is nothing. On the right a stair with the numbers 6, 5, 4, 3, 2, 1, 0 that ends on the floor')

    # ---- 2: the round table
    b = ['<rect width="800" height="420" fill="#efe3cc"/>', table(204, 218, S[0], 1, 0), table(596, 218, S[1], 1), arrow(382, 214, 418, 214, INK, 5, 14)]
    save('2-table.svg', 800, 420, b, 'A round table with five people, before and after the first call. Before: the fat man has three red marbles, his son one white, the woman with the feather one white, the sailor two white and the man with the chips one white. After: the fat man has three white marbles, the son and the man with the chips have two red ones each, and the other two have what they had')

    # ---- 3: the star
    b = ['<rect width="760" height="404" fill="#f7f0df"/>', strings(190, 196, S[0], 154, 0), strings(570, 196, S[1], 154, 0), arrow(362, 200, 398, 200, INK, 5, 14)]
    b += [text(190, 392, '42', 32, BLUE), text(570, 392, '30', 32, BLUE)]
    save('2-star.svg', 760, 404, b, 'The star of five strings, before and after the first call. Before: −3, 1, 1, 2, 1 at the points and the squares 0, 16, 1, 0, 25 on the strings, together 42. After: 3, −2, 1, 2, −2 and the squares 0, 4, 16, 9, 1, together 30. The string beside the one who calls keeps its 0')

    # ---- 4: the stair of the table
    b = ['<rect width="780" height="400" fill="#efe3cc"/>']
    for k, v in enumerate(f):
        x, h = 24+94*k, 6.4*v
        b += [f'<rect x="{x}" y="{360-h:.1f}" width="94" height="{h:.1f}" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/>', text(x+(47 if k < 1 else 62), 350-h, v, 29, INK)]
        if k: b += [head(x+6, 360-6.4*f[k-1]+(-34 if k < 7 else 0), WHO[WAY[k-1]], .84)]
    b += [line(10, 360, 770, 360, DARK, 7), text(730, 388, '0', 22, INK)]
    save('2-stair.svg', 780, 400, b, 'A stair with the heights 42, 30, 22, 14, 10, 6 and 2. Between the steps stand the heads of those who call: the fat man, his son, the man with the chips, the fat man, the woman with the feather, the sailor')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="344" rx="8" fill="#f7f0df" stroke="#6b4526" stroke-width="3"/>', strings(209, 190, START, 142), text(24, 40, '42', 30, BLUE, 'start')]
    save('play-still.svg', 418, 352, b, 'The star of the round table with the numbers −3, 1, 1, 2, 1 at its points. On the strings lie 0, 16, 1, 0 and 25 tiles, together 42')
