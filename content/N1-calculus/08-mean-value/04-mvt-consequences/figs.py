"""The pictures of N1 8.4: the yard at night, the glued strip, two sledges with one strip, and a function on two pieces."""
from math import sin

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, cat, line, save, text
from sums import EVENING, MIDNIGHT, MORNING, MOVED

SKY, SNOW, STONE, GREY = '#2f3b55', '#c9d4e2', '#8f93a0', '#8d8a86'


def gate(x, y, s=1.0):
    """The gate of the town: a tower with an arch, oak doors, one window and an iron lamp; (x, y) is the middle of its base."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">'
    g += f'<path d="M-90 0 V-250 h18 v14 h22 v-14 h24 v14 h26 v-14 h24 v14 h24 v-14 h18 V0 Z" transform="translate(6 0)" fill="{STONE}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-46 0 V-84 A46 46 0 0 1 46 -84 V0 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>'+line(0, 0, 0, -130, INK, 2)
    g += ''.join(line(a, 0, a, -122, '#8a6a42', 1.2) for a in (-30, -15, 15, 30))+f'<circle cx="-7" cy="-58" r="4" fill="{INK}"/><circle cx="7" cy="-58" r="4" fill="{INK}"/>'
    g += f'<rect x="-22" y="-212" width="44" height="46" fill="#4a4a55" stroke="{INK}" stroke-width="2"/><rect x="-28" y="-167" width="56" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'
    return g+'</g>'


def sledge(x, y, s=1.0, seal=True, c='#8f3d2c', edge=INK, dash=''):
    """The sledge of the miller; (x, y) is the ground below its middle."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -4 H44 C62 -4 66 -18 56 -26" fill="none" stroke="{edge}" stroke-width="5" stroke-linecap="round"/>'
    g += line(-44, -4, -44, -24, edge, 4)+line(28, -4, 28, -24, edge, 4)+f'<path d="M-62 -24 H46 L40 -46 H-58 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/><path d="M-58 -46 L-66 -72 L-52 -72 L-44 -46 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/>'
    if seal: g += f'<circle cx="-8" cy="-6" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><circle cx="-8" cy="-6" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


def furs(x, y, s):
    """Somebody asleep under furs, on the sledge at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -46 C-44 -66 -18 -62 -4 -58 C14 -66 30 -58 36 -46 Z" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/><circle cx="-46" cy="-54" r="9" fill="#f0d0b0" stroke="{INK}" stroke-width="1.6"/><path d="M-56 -56 a10 10 0 0 1 18 -6" fill="#e9e6de" stroke="{INK}" stroke-width="1.4"/></g>'


# 1: the yard at night
W, H = 640, 360
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>']+[f'<circle cx="{x}" cy="{y}" r="1.8" fill="{PAPER}"/>' for x, y in ((40, 40), (110, 84), (180, 30), (250, 70), (330, 36), (88, 140), (390, 90), (612, 44), (300, 120))]
body += [f'<path d="M0 252 L110 160 L200 236 L300 150 L400 240 L640 120 V{H} H0 Z" fill="#46536e"/>', f'<path d="M0 304 C160 292 420 296 640 300 V{H} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.4"/>', gate(520, 302, 1.02)]
# the well
body += [f'<rect x="40" y="262" width="62" height="42" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', line(48, 262, 48, 214, INK, 4), line(94, 262, 94, 214, INK, 4), f'<path d="M34 216 L71 190 L108 216 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
body += ['<path d="M186 322 H444 M186 329 H444" stroke="#8fa0b8" stroke-width="2.6"/>', sledge(176, 326, .92, False, '#5f6b86', '#93a0b8', 'stroke-dasharray="5 4"'), sledge(486, 326, .92, False), furs(486, 326, .92)]
body += [line(176, 346, 486, 346, GOLD, 2.4), f'<path d="M184 340 L176 346 L184 352 M478 340 L486 346 L478 352" fill="none" stroke="{GOLD}" stroke-width="2.4"/>', f'<rect x="294" y="332" width="74" height="26" rx="6" fill="{SKY}"/>', text(331, 352, f'{MOVED} m', 20, GOLD)]
save('1-night.svg', W, H, body, 'A yard at night. A dashed sledge stands beside a well. Forty metres further on the same sledge stands before the gate, and somebody sleeps in it under furs')

# 2: the glued strip
W, H = 640, 300
X = lambda h: 74+(h-EVENING)*50                                                # noqa: E731
m = X(MIDNIGHT)
body = [f'<path d="M{X(EVENING)} 60 H{m-12} V190 H{X(EVENING)} l-8 -16 l8 -16 l-8 -16 l8 -16 l-8 -16 l8 -16 l-8 -16 Z" fill="#f3e6bd" stroke="{INK}" stroke-width="2"/>', f'<path d="M{m+12} 60 H{X(MORNING)} l8 16 l-8 16 l8 16 l-8 16 l8 16 l-8 16 l8 16 l-8 18 H{m+12} Z" fill="#f3e6bd" stroke="{INK}" stroke-width="2"/>']
body += [line(X(EVENING)+2, y, m-13, y, '#dccb95', 1.4)+line(m+13, y, X(MORNING)-2, y, '#dccb95', 1.4) for y in (85, 110, 135)]
body += [line(X(EVENING)+2, 165, m-14, 165, BLUE, 4.6), line(m+14, 165, X(MORNING)-2, 165, BLUE, 4.6), text(X(-2), 152, '0', 24, BLUE), text(X(3), 152, '0', 24, BLUE)]
body += [f'<path d="M{m-8} 44 V206 M{m+8} 44 V206" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>', text(m, 34, '?', 28, RED)]
body += [text(X(h), 222, str(t), 20) for h, t in ((-4, 20), (-2, 22), (0, 24), (2, 2), (4, 4), (6, 6))]
body += [sledge(m-76, 282, .5, False), sledge(m+76, 282, .5, False), line(m-36, 270, m+34, 270, GOLD, 2.6), f'<path d="M{m+26} 264 L{m+35} 270 L{m+26} 276" fill="none" stroke="{GOLD}" stroke-width="2.6"/>', cat(600, 288, .52, look=-1)]
save('2-strips.svg', W, H, body, 'Two strips of paper with a gap between them at midnight. On both of them the pen has drawn a line at nought. Below the gap a sledge moves on')

# 3: two sledges with one strip
W, H = 640, 360

f = lambda t: 1.7*t+18*sin(t*.62)                                              # noqa: E731
X, Y = lambda t: 70+t*53, lambda s: 318-s*3.1                                  # noqa: E731
body = [line(70, 318, 620, 318, INK, 2), line(70, 318, 70, 20, INK, 2)]
for t in (0, 2.5, 5, 7.5, 10): body += [line(X(t), Y(f(t)), X(t), Y(f(t)+34), RED, 3), line(X(t)-7, Y(f(t)), X(t)+7, Y(f(t)), RED, 3), line(X(t)-7, Y(f(t)+34), X(t)+7, Y(f(t)+34), RED, 3)]
body += [f'<path d="{curve(f, 0, 10, X, Y)}" fill="none" stroke="{GREY}" stroke-width="5"/>', f'<path d="{curve(lambda t: f(t)+34, 0, 10, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="5"/>']
body += [sledge(470, Y(f(7.6))-24, .44, False, '#d8d5cc', GREY), sledge(180, Y(f(1.9)+34)-16, .44, False)]
save('3-pair.svg', W, H, body, 'Two curves of the same shape, one above the other. At five places the distance between them is marked, and it is always the same')

# 4: two pieces
W, H = 640, 260
X, Y = lambda x: 320+x*68, lambda v: 130-v*70                                  # noqa: E731
body = [line(40, 130, 600, 130, INK, 1.8), line(320, 20, 320, 240, INK, 1.8)]
body += [line(X(-4), Y(-1), X(0)-9, Y(-1), BLUE, 5), line(X(0)+9, Y(1), X(4), Y(1), BLUE, 5)]+[f'<circle cx="{X(0)}" cy="{Y(v)}" r="9" fill="{PAPER}" stroke="{BLUE}" stroke-width="4"/>' for v in (-1, 1)]
body += [line(X(x)-34, Y(v), X(x)+34, Y(v), WOOD, 9)+line(X(x)-60, Y(v), X(x)+60, Y(v), BLUE, 2.4) for x, v in ((-2, -1), (2, 1))]
body += [text(346, Y(1)-12, '1', 21), text(288, Y(-1)+30, '−1', 21), text(302, 122, '0', 20)]
save('4-gap.svg', W, H, body, 'Two level lines. The left one lies at minus one and the right one at one, and both end at nought in an open ring')

# the play without a program
W, H = 420, 236
X = lambda t: 34+t*36                                                          # noqa: E731
body = [f'<rect x="34" y="20" width="360" height="80" fill="#f3e6bd" stroke="{INK}" stroke-width="1.6"/>', line(34, 60, 394, 60, '#c9b77c', 1.4)]
body += [f'<circle cx="{X(t)}" cy="{y}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>' for t, y in ((0, 60), (2.5, 40), (5, 74), (7.5, 50), (10, 60))]
body += [line(34, 206, 394, 206, INK, 1.6), sledge(90, 206, .5, False, '#d8d5cc', GREY), sledge(190, 206, .5, False), line(90, 220, 190, 220, RED, 2.6), line(90, 214, 90, 226, RED, 2.6), line(190, 214, 190, 226, RED, 2.6), text(300, 200, '?', 26, RED)]
save('play-still.svg', W, H, body, 'A strip of paper with five points, and below it two sledges with a marked distance between them')
