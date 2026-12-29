"""The pictures of N1 8.8: the baking paper on the stable door, the portrait of the drive, the speed with the six songs, and the cubic of the handbook."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import SONG, TABLE, cubic, pole, songs, speed

STONE, SNOW = '#c9c2b2', '#f4f6f7'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


def dot(x, y, r=6.5, c=PAPER):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'


def lath(x, y, slope, r):
    """A lath through (x, y); slope is in pixels, upward counts as plus."""
    k = r/(1+slope**2)**.5
    return line(round(x-k, 1), round(y+k*slope, 1), round(x+k, 1), round(y-k*slope, 1), WOOD, 8)


def pony_head(x, y, s=1.0, c='#8d6a48'):
    """The head of the pony, looking down and to the left."""
    b = f'<g transform="translate({x} {y}) scale({s})"><path d="M64 60 L58 -8 C40 -34 8 -30 -4 -10 L-34 30 C-40 42 -28 54 -16 48 L10 34 L22 60 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    b += f'<path d="M22 -26 L18 -52 L38 -30 Z M40 -24 L46 -48 L56 -18 Z" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M58 -8 C74 6 74 36 70 60 L58 60 Z M28 -28 C16 -26 8 -14 10 -2 L22 -14 Z" fill="#4a3626"/>'
    return b+f'<circle cx="6" cy="2" r="3.4" fill="{INK}"/><circle cx="-26" cy="36" r="2.4" fill="{INK}"/><path d="M-22 46 q6 -2 9 -7" fill="none" stroke="{INK}" stroke-width="1.8"/></g>'


# 1: the baking paper on the door
W, H = 640, 390
X, Y = lambda t: 204+t*8.3, lambda p: 262-p*1.05                              # noqa: E731
body = [f'<rect width="{W}" height="{H}" fill="#cfe0e8"/>', f'<rect x="92" y="34" width="470" height="282" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', f'<path d="M70 38 L326 -34 L584 38 Z" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>', f'<rect x="160" y="60" width="332" height="256" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
body += [line(x, 62, x, 314, '#8a6a42', 1.6) for x in range(188, 480, 34)]+[f'<rect x="250" y="44" width="172" height="64" fill="#4a4a55" stroke="{INK}" stroke-width="2"/>', pony_head(330, 68, .66)]
body += [f'<path d="M0 316 Q320 296 640 316 V{H} H0 Z" fill="{SNOW}"/>', f'<rect x="182" y="124" width="292" height="162" fill="#f3e6c8" stroke="{INK}" stroke-width="1.6"/>']+[f'<circle cx="{x}" cy="{y}" r="3.4" fill="{RED}"/>' for x in (190, 466) for y in (132, 278)]
body += [line(X(0), Y(0), X(30), Y(0), INK, 1.6), line(X(0), Y(0), X(0), Y(122), INK, 1.6), f'<path d="{curve(pole, 0, 30, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4"/>', dot(X(0), Y(0), 5), dot(X(30), Y(120), 5), dot(X(13), Y(57), 5, GOLD), dot(X(15), Y(54), 5, GOLD)]
body += [person('alice', 150, 366, .96, 1, 60), person('oliver', 520, 366, .96, -1), person(('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), 60, 370, .96, 1), person('abel', 592, 368, .92, -1), cat(400, 366, .74, look=-1)]
save('1-door.svg', W, H, body, 'A big paper with a rising curve is pinned to a stable door. Above it a pony puts its head out and looks down at the paper. Alice, Oliver, the clerk and the professor stand before it, and the cat sits in the snow')

# 2: the portrait with the strong glass
W, H = 640, 420
X, Y = lambda t: 62+t*18.4, lambda p: 376-p*2.8                                # noqa: E731
body = [line(62, 376, 628, 376, INK, 1.8), line(62, 376, 62, 20, INK, 1.8), f'<path d="{curve(pole, 0, 30, X, Y, 240)}" fill="none" stroke="{BLUE}" stroke-width="5"/>']
body += [dot(X(t), Y(pole(t)), 5.5) for t in (0, 4, 10, 19, 26, 30)]+[text(X(30)-14, 402, '10.30', 20), text(X(0)+6, 402, '10.00', 20), text(X(15), 402, '10.15', 20), text(52, Y(120)+8, '120', 20, INK, 'end'), text(52, Y(54)+8, '54', 20, INK, 'end'), line(62, Y(54), X(15), Y(54), SOFT, 1.8, 'stroke-dasharray="5 5"')]
cx, cy, R = 206, 122, 104
U, V = lambda t: cx+(t-14)*32, lambda p: cy-(p-55.5)*17                        # noqa: E731
body += [line(X(14)-15, Y(55.5)-10, cx+72, cy+76, INK, 8), f'<circle cx="{X(14):.1f}" cy="{Y(55.5):.1f}" r="22" fill="none" stroke="{INK}" stroke-width="2.4"/>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>']
body += [lath(U(13), V(57), 0, 30), lath(U(15), V(54), 0, 30), f'<clipPath id="g8"><circle cx="{cx}" cy="{cy}" r="{R-3}"/></clipPath><path clip-path="url(#g8)" d="{curve(pole, 10.6, 17.4, U, V, 160)}" fill="none" stroke="{BLUE}" stroke-width="5.5"/>']
body += [dot(U(13), V(57), 6, GOLD), dot(U(15), V(54), 6, GOLD), dot(U(14), V(55.5), 7, RED), text(U(13)-2, V(57)-16, '57', 21), text(U(15)+4, V(54)+30, '54', 21)]
save('2-portrait.svg', W, H, body, 'A curve rises from the bottom left to the top right, with a small dent in the middle. A magnifying glass shows the dent: a little hill, then a red dot, then a little hollow, with a level lath on the hill and in the hollow')

# 3: the speed and the six songs
W, H = 640, 358
X, Y = lambda t: 62+t*18.4, lambda v: 236-v*7                                  # noqa: E731
body = [line(62, Y(0), 628, Y(0), INK, 1.8), line(62, 330, 62, 18, INK, 1.8)]
body += [line(62, Y(k), 620, Y(k), GOLD, 3, 'stroke-dasharray="7 6"') for k in (SONG, -SONG)]
body += ['<path d="M'+' L'.join(f'{X(a):.1f} {Y(v):.1f}' for a, v in TABLE)+f'" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>']
body += [dot(X(t), Y(speed(t)), 7.5 if speed(t) > 0 else 4.4, RED if speed(t) > 0 else GREEN) for t in songs()]
body += [text(52, Y(v)+7, s, 20, INK, 'end') for v, s in ((27, '27'), (12, '12'), (0, '0'), (-12, '−12'))]
body += [text(X(t)+(-13 if k in (0, 2, 4) else 13), Y(speed(t))+(-10 if speed(t) > 0 else 26), str(k+1), 21, INK, 'end' if k in (0, 2, 4) else 'start') for k, t in enumerate(songs())]
save('3-songs.svg', W, H, body, 'The speed over the minutes: up, level, down below nought, up again, level and down. It goes through the height twelve four times and through minus twelve twice, and these six places have dots with the numbers one to six')

# 4: the cubic
W, H = 640, 380
X, Y = lambda x: 320+x*128, lambda y: 190-y*56                                 # noqa: E731
body = [line(40, Y(0), 600, Y(0), INK, 1.6), line(X(0), 368, X(0), 12, INK, 1.6), line(X(-1.02), Y(3.06), X(1.02), Y(-3.06), WOOD, 7)]
body += [f'<path d="{curve(cubic, a, b, X, Y)}" fill="none" stroke="{c}" stroke-width="5.5"/>' for a, b, c in ((-2.12, 0, RED), (0, 2.12, BLUE))]
body += [dot(X(-1), Y(2), 7, GOLD), dot(X(1), Y(-2), 7, GOLD), dot(X(0), Y(0), 7, PAPER), text(X(-1), Y(0)+26, '−1', 21), text(X(1), Y(0)-12, '1', 21), text(X(-1)-14, Y(2)-14, '2', 22), text(X(1)+16, Y(-2)+28, '−2', 22)]
save('4-cubic.svg', W, H, body, 'A curve that rises to a hill, falls through the middle to a hollow and rises again. The left half is red and bends like a bridge, the right half is blue and sags. A lath passes through the curve in the middle')

# the play without a program
W, H = 420, 240
X, Y = lambda x: 210+x*82, lambda y: 118-y*42                                  # noqa: E731
body = [line(30, Y(0), 390, Y(0), SOFT, 2)]+[line(X(a), Y(cubic(a)), X(a+1), Y(cubic(a+1)), SOFT, 4) for a in (-2, -1)]
body += [f'<path d="{curve(cubic, 0, 2, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="5"/>']+[dot(X(a), Y(cubic(a)), 7) for a in range(-2, 3)]
save('play-still.svg', W, H, body, 'Five dots. On the left they are joined with straight pieces, and on the right with a curve that sags')
