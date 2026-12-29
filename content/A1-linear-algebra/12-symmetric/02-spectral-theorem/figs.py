"""The pictures of A1 12.2: the stick that writes, the frame of the scribble, the score of two swings, three boards."""
from kit import *

UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))
R3 = 3 ** .5


def spring(x1, x2, y, c=INK, n=7, h=9, w=2.4):
    d = (x2 - x1 - 12) / n
    p = [(x1, y), (x1 + 6, y)] + [(x1 + 6 + d * (i + .5), y + (h if i % 2 else -h)) for i in range(n)] + [(x2 - 6, y), (x2, y)]
    return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def curve(pts, c=INK, w=1.6, extra=''):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def boards(t, s=2, q=1):
    """The places of the two boards at the time t, after a start with s together and q against."""
    a, b = s * cos(t), q * cos(R3 * t)
    return a + b, a - b


# ---- 1. the writing machine, seen from above
b = ['<rect width="760" height="440" fill="#e3cfa9"/>'] + [line(0, y, 760, y, '#d3bb8e', 1.5) for y in range(36, 440, 58)]
b += ['<rect width="24" height="440" fill="#a9825a"/><rect x="736" width="24" height="440" fill="#a9825a"/>']
Y = 40
for x1, x2 in ((24, 104), (336, 424), (656, 736)): b += [spring(x1, x2, Y + 22, INK, 9)]
b += [f'<rect x="296" y="{Y+30}" width="12" height="194" rx="3" fill="#8d6b43"/><rect x="616" y="{Y+30}" width="12" height="96" rx="3" fill="#8d6b43"/>']
for x1 in (104, 424):
    b += [f'<rect x="{x1}" y="{Y}" width="232" height="44" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M{x1+34+41*i} {Y+30} v9" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><circle cx="{x1+34+41*i}" cy="{Y+20}" r="12" fill="#d9b48a" stroke="{INK}" stroke-width="1.8"/><circle cx="{x1+34+41*i}" cy="{Y+20}" r="7.5" fill="#b98a5e"/>' for i in range(5)]
sx, sy = 164, 254
b += [f'<rect x="64" y="{sy-86}" width="200" height="172" rx="6" fill="#8d6b43" stroke="{INK}" stroke-width="2"/><rect x="74" y="{sy-76}" width="180" height="152" fill="#cdb7a3"/>']
b += [curve([(sx + 19 * boards(t / 12, 1.5, .8)[0], sy - 19 * boards(t / 12, 1.5, .8)[1]) for t in range(0, 330)], '#86654d', 1.6)]
# the strings: blue to the first board, red round the nail to the second board
b += [line(sx, sy, 296, sy, BLUE, 3), f'<path d="M{sx} {sy} L{sx} 154 Q{sx} 148 {sx+6} 148 L616 148" fill="none" stroke="{RED}" stroke-width="3"/>', f'<circle cx="{sx+7}" cy="155" r="7" fill="#6b6a66" stroke="{INK}" stroke-width="1.6"/>']
b += [line(sx, sy, 36, sy, '#6a8f5b', 3, 'stroke-dasharray="3 4"'), line(sx, sy, sx, 416, '#6a8f5b', 3, 'stroke-dasharray="3 4"'), f'<circle cx="36" cy="{sy}" r="5" fill="#6b6a66"/><circle cx="{sx}" cy="416" r="5" fill="#6b6a66"/>', f'<circle cx="{sx}" cy="{sy}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
b += [arrow(190, 24, 250, 24, BLUE, 4, 11), arrow(510, 24, 570, 24, RED, 4, 11), arrow(sx + 18, sy + 18, sx + 58, sy + 18, BLUE, 4, 10), arrow(sx - 18, sy - 14, sx - 18, sy - 54, RED, 4, 10)]
b += [person(UMBER, 660, 418, 1.05, -1, 20), '<g transform="translate(612 332) rotate(-20)"><rect x="-3" y="-6" width="7" height="40" fill="#8d6b43"/><rect x="-14" y="-16" width="30" height="13" rx="2" fill="#6b6a66"/></g>', person('oliver', 440, 418, 1.0, -1, -20), person('alice', 522, 420, 1.0, -1, -40), cat(334, 424, .8)]
save('1-stick.svg', 760, 440, b, 'The workshop from above. A blue string goes from the first board to a stick over a tray of clay, and a red string goes from the second board round a nail to the same stick. The stick has written a scribble. Two children, a cat and a girl with a hammer stand beside it')

# ---- 2. the scribble without and with the frame
U = 42
b = []
N = 2600
path = [boards(94.2 * i / N) for i in range(N + 1)]
for k in (0, 1):
    ox, oy = 162 + 336 * k, 162
    b += [f'<rect x="{ox-150}" y="{oy-150}" width="300" height="300" rx="5" fill="#d9c6b3" stroke="#8d6b43" stroke-width="5"/>', curve([(ox + U * x, oy - U * y) for x, y in path], '#86654d' if not k else '#a98b74', 1.3)]
    if k:
        C = [(ox + U * (s + q), oy - U * (s - q)) for s, q in ((2, 1), (2, -1), (-2, -1), (-2, 1))]
        for i, j, c in ((0, 1, RED), (1, 2, BLUE), (2, 3, RED), (3, 0, BLUE)): b += [line(*C[i], *C[j], c, 5)]
        b += [line(ox - U * 2.9, oy + U * 2.9, ox + U * 2.9, oy - U * 2.9, BLUE, 1.6, 'stroke-dasharray="6 6"'), line(ox - U * 2.2, oy - U * 2.2, ox + U * 2.2, oy + U * 2.2, RED, 1.6, 'stroke-dasharray="6 6"')]
    b += [f'<circle cx="{ox+U*3}" cy="{oy-U}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
save('2-frame.svg', 660, 324, b, 'Two trays of clay with the same scribble. In the right one a slanted rectangle lies round it. Its long sides are blue and climb to the right, its short sides are red and fall to the right, and the start is a gold dot in a corner')

# ---- 3. the score: slow, quick, and their sum
b = []
X0, W = 118, 560
for k, (f, c, _name) in enumerate(((lambda t: 2 * cos(t), BLUE, 'slow'), (lambda t: cos(R3 * t), RED, 'quick'), (lambda t: boards(t)[0], INK, 'sum'))):
    y = (70, 172, 304)[k]
    b += [line(X0, y + 14 * d, X0 + W, y + 14 * d, '#e4ddcb', 1.2) for d in (-3, -2, -1, 1, 2, 3) if k == 2 or abs(d) < 3] + [line(X0, y, X0 + W, y, SOFT, 1.8)]
    b += [curve([(X0 + W * i / 640, y - 14 * f(8 * 3.141592654 * i / 640)) for i in range(641)], c, 3.4)]
b += [text(58, 77, '2 ×', 22, BLUE, 'end'), arrow(66, 60, 88, 60, BLUE, 3.5, 9), arrow(66, 80, 88, 80, BLUE, 3.5, 9), text(58, 179, '1 ×', 22, RED, 'end'), arrow(66, 162, 88, 162, RED, 3.5, 9), arrow(88, 182, 66, 182, RED, 3.5, 9), text(30, 126, '+', 26), text(30, 242, '=', 26), f'<rect x="34" y="294" width="58" height="18" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
b += [line(X0 + 70 * i, 366, X0 + 70 * i, 374, INK, 1.6) for i in range(9)] + [line(X0, 366, X0 + W, 366, INK, 1.6)] + [text(X0 + 140 * i, 393, str(2 * i), 17) for i in range(5)] + [text(X0 + W + 24, 393, 's', 17)]
save('3-score.svg', 720, 404, b, 'Three curves over eight seconds. A slow wave with the height 2 swings four times, a quick wave with the height 1 swings almost seven times, and the sum of them has no visible rule')

# ---- 4. three boards
b = []
S2 = 2 ** .5
for k, v in enumerate(((1, S2, 1), (1, 0, -1), (1, -S2, 1))):
    y, amp = 62 + 104 * k, 26
    b += [f'<rect x="16" y="{y-36}" width="12" height="66" fill="#a9825a"/><rect x="692" y="{y-36}" width="12" height="66" fill="#a9825a"/>']
    xs = [116 + 184 * i + amp * v[i] for i in range(3)]
    ends = [28] + [e for x in xs for e in (x, x + 120)] + [692]
    b += [spring(ends[2 * i], ends[2 * i + 1], y, INK, 7, 8) for i in range(4)]
    for i in range(3):
        c = (BLUE, GREEN, RED)[k]
        b += [f'<rect x="{116+184*i}" y="{y-13}" width="120" height="26" rx="4" fill="none" stroke="{WOOD}" stroke-width="1.6" stroke-dasharray="5 5"/>' if v[i] else '', f'<rect x="{xs[i]:.1f}" y="{y-13}" width="120" height="26" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
        s = 1 if v[i] > 0 else -1
        b += [arrow(xs[i] + 60 - s * 26 * abs(v[i]), y, xs[i] + 60 + s * 26 * abs(v[i]), y, c, 5, 13) if v[i] else f'<circle cx="{xs[i]+60}" cy="{y}" r="5" fill="{c}"/>']
save('4-three-boards.svg', 720, 316, b, 'Three rows with three boards between springs. First row: all three go to the right, the middle one farthest. Second row: the first goes right, the middle one stands still, the third goes left. Third row: the outer ones go right and the middle one goes left')

# ---- the still picture of the play
b = []
ox, oy, U = 150, 140, 33
b += [f'<rect x="{ox-132}" y="{oy-126}" width="264" height="252" rx="5" fill="#d9c6b3" stroke="#8d6b43" stroke-width="4"/>', curve([(ox + U * x, oy - U * y) for x, y in (boards(.06 * i, 1, 2) for i in range(900))], '#86654d', 1.3), f'<circle cx="{ox+3*U}" cy="{oy+U}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
for v, y in ((3, 84), (-1, 164)):
    b += [line(330, y, 566, y, SOFT, 2), line(448, y - 20, 448, y + 20, SOFT, 2), f'<rect x="{448+26*v-34}" y="{y-14}" width="68" height="28" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', text(448 + 26 * v, y + 7, str(v).replace('-', '−'), 20)]
b += [text(448, 236, '3 = 1 + 2,   −1 = 1 − 2', 20)]
save('play-still.svg', 600, 280, b, 'A tray with a scribble that starts at three and minus one, and the two boards at these places. Three is one plus two, and minus one is one minus two')
