"""The pictures of N1 7.1: the cork in the race, the best stopwatch, and the averages from both sides."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, WATER, WALL, BRASS, GLOW = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#efe6d3', '#c79a2b', '#f3d98b'
MILLER = ('clara', dict(coat='#efe9dc', hair='#8a7f74'))


def cork(x, y, r=7):
    return f'<rect x="{x-r}" y="{y-r*.7:.1f}" width="{2*r}" height="{1.4*r:.1f}" rx="2.5" fill="#c98f55" stroke="{INK}" stroke-width="1.4"/>'


def watch(x, y, r, s, c=INK, hand=0):
    b = [f'<rect x="{x-6}" y="{y-r-14}" width="12" height="14" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>', f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{BRASS}" stroke-width="7"/>', f'<circle cx="{x}" cy="{y}" r="{r+3.5}" fill="none" stroke="{INK}" stroke-width="1.4"/>', f'<circle cx="{x}" cy="{y}" r="{r-3.5}" fill="none" stroke="{INK}" stroke-width="1.2"/>']
    b += [line(x+(r-6)*cos(k*pi/6), y+(r-6)*sin(k*pi/6), x+(r-12)*cos(k*pi/6), y+(r-12)*sin(k*pi/6), INK, 1.4) for k in range(12)]
    return b+[f'<rect x="{x-30}" y="{y-2}" width="60" height="28" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', text(x, y+19, s, 20, c), line(x, y-8, x+(r-18)*sin(hand), y-8-(r-24)*cos(hand), RED, 2.6)]


if __name__ == '__main__':
    # 1: the race, forty pixels for a metre
    W, H = 640, 320
    def X(t): return 34+4*t*t
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 128 Q120 96 250 120 T640 104 V320 H0 Z" fill="{SNOW}"/>', f'<rect x="0" y="176" width="{W}" height="44" fill="{WATER}"/>', f'<rect x="20" y="212" width="{W-20}" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(20, 176, W, 176, INK, 1.6)]
    b += [f'<rect x="22" y="112" width="10" height="100" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', line(27, 122, 63, 73, INK, 5), person(MILLER, 86, 172, .86, -1, 62)]
    b += [f'<circle cx="{X(10)}" cy="128" r="64" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 7"/>']+[line(X(10), 128, X(10)+64*cos(k*pi/4), 128+64*sin(k*pi/4), INK, 1.4, 'stroke-dasharray="4 7"') for k in range(8)]
    b += [line(X(t), 214, X(t), 250, '#fff', 3.6) for t in range(1, 13)]+[text(X(t), 274, str(t), 18, RED if t == 10 else INK) for t in (0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)]
    b += [cork(X(t), 180, 6 if t < 9 else 8) for t in (2, 3, 4, 5, 6, 7, 8, 9)]+[person('oliver', 306, 172, .9, 1, 34)]
    b += [line(X(a)+2, 296, X(a+1)-2, 296, BLUE, 2.6) for a in (4, 8, 10)]+[line(X(a)+d, 291, X(a)+d, 301, BLUE, 2.6) for a, d in ((4, 2), (5, -2), (8, 2), (9, -2), (10, 2), (11, -2))]
    save('1-race.svg', W, H, b, 'A long wooden channel with a gate on the left. The marks of twelve seconds get further and further apart, and a dashed circle stands at the tenth')

    # 2: three times the same watch
    W, H = 640, 270
    b = []
    for x, s, hand in ((106, '10.0', 5.2), (320, '0.0', .05), (534, '?', 0)):
        b += watch(x, 82, 56, s, RED if s != '10.0' else INK, hand)
    b += [line(24, 196, 188, 196, INK, 5)]+[line(24+16.4*k, 188, 24+16.4*k, 204, INK, 1.6) for k in range(11)]+[text(106, 240, '10 m', 21)]
    b += [f'<path d="M292 222 V188 Q292 181 299 181 V170 Q302 164 306 170 V178 V166 Q310 160 314 166 V178 V165 Q318 159 322 165 V178 V169 Q326 163 330 169 V196 L340 188 Q347 186 346 193 L332 214 V222 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>', text(320, 252, '10 cm', 21)]
    b += [f'<circle cx="534" cy="196" r="4.5" fill="{INK}"/>', text(534, 240, '0 cm', 21)]
    save('2-watch.svg', W, H, b, 'Three stopwatches. Over ten metres the watch shows 10.0, over a hand of ten centimetres it shows 0.0, and over a single point there is a question mark')

    # 3: from both sides
    W, H = 640, 330
    b = [f'<path d="M298 {y-90} L70 {y-14} H570 L342 {y-90} Z" fill="{GLOW}" opacity=".45"/>' for y in (166, 266)]
    for y, lo, hi in ((66, '1.9', '2.1'), (166, '1.99', '2.01'), (266, '1.999', '2.001')):
        b += [line(50, y, 590, y, INK, 2)]+[line(70+25*j, y-(9 if j % 10 == 0 else 5), 70+25*j, y+(9 if j % 10 == 0 else 5), INK, 1.8 if j % 10 == 0 else 1.1) for j in range(21)]
        b += [arrow(70, y, 296, y, BLUE, 5, 14), arrow(570, y, 344, y, GREEN, 5, 14), f'<circle cx="320" cy="{y}" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>']
        b += [text(70, y+32, lo, 21, BLUE), text(570, y+32, hi, 21, GREEN), text(320, y+34, '2', 26, RED)]
    save('3-sides.svg', W, H, b, 'Three number lines, each ten times finer than the one above. From the left and from the right an arrow comes closer to the 2 in the middle')

    # the play on paper: two marks move towards the instant
    W, H = 620, 220
    b = [f'<rect x="96" y="96" width="428" height="26" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="96" y="122" width="428" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', cork(310, 98, 13)]
    b += [arrow(150, 66, 286, 66, BLUE, 4, 13), arrow(470, 66, 334, 66, GREEN, 4, 13), text(180, 52, '1.9', 21, BLUE), text(442, 52, '2.1', 21, GREEN), text(310, 62, '?', 32, RED)]
    b += [line(x, 124, x, 134, '#fff', 3.4) for x in (150, 230, 286, 310, 334, 390, 470)]
    b += [person('alice', 52, 206, 1, 1, 34), person('oliver', 570, 206, 1.02, -1, 30), cat(310, 206, .6, INK, 1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A cork in a channel. From the left comes 1.9 and from the right comes 2.1, and above the cork stands a question mark')
