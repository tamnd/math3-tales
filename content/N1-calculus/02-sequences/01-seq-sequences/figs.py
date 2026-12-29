"""The pictures of N1 2.1: rows of lamps on ropes across the river. The marks come from the same rules as in sums.py."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

FOG, DEEP, LAMP, SNOW = '#e3e9ec', '#a9cfdd', '#f2b632', '#f4f6f5'


def palsev(x, y, s=1.0, look=1, arm=None):
    """The pilot: a yellow oilskin, a hat with a wide brim, and a pipe that is not lit."""
    hy = -103
    return (person(('sorrel', dict(coat='#d8a51f', hair='#b9b4aa')), x, y, s, look, arm)+f'<g transform="translate({x} {y}) scale({s*look} {s})">'
            f'<path d="M-15 {hy-6} C-17 {hy-27} 13 {hy-28} 15 {hy-7} Z" fill="#e3b32c" stroke="{INK}" stroke-width="1.3"/><path d="M-27 {hy+1} C-18 {hy-9} 12 {hy-10} 24 {hy-5}" fill="none" stroke="{INK}" stroke-width="7.4" stroke-linecap="round"/>'
            f'<path d="M-27 {hy+1} C-18 {hy-9} 12 {hy-10} 24 {hy-5}" fill="none" stroke="#e3b32c" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M10 {hy+8} L25 {hy+10}" stroke="{WOOD}" stroke-width="2.6"/><path d="M22 {hy+3} h7 v8 h-7 Z" fill="#6b4a2f"/></g>')


def west(n):
    return 20 + 10*(-1)**n


def east(n):
    return 10 if n == 1 else 30


def river(n):
    return 20 - 20/n*(-1)**n


def lamp(x, y, s=1.0, glow=True):
    """A lamp on a rope; (x, y) is the middle of its light."""
    halo = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((26, .13), (17, .22))) if glow else ''
    return (halo+f'<rect x="{x-5*s:.1f}" y="{y-7*s:.1f}" width="{10*s:.1f}" height="{14*s:.1f}" rx="{3*s:.1f}" fill="{LAMP}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>'
            f'<path d="M{x-6*s:.1f} {y-7*s:.1f} L{x:.1f} {y-13*s:.1f} L{x+6*s:.1f} {y-7*s:.1f} Z" fill="{INK}"/>')


def chart(rows, n, x0, y0, dx, k, top=40, ropes=True):
    """Ropes as upright lines, the mark goes up. rows is a list of (rule, colour)."""
    b = []
    for m in range(0, top+1, 10):
        b += [line(x0, y0-m*k, x0+dx*n+dx*.6, y0-m*k, SOFT, 1), text(x0-8, y0-m*k+5, str(m), 13, INK, 'end')]
    for i in range(1, n+1):
        x = x0+dx*i
        if ropes:
            b.append(line(x, y0, x, y0-top*k, WOOD, 1.6))
        b.append(text(x, y0+18, str(i), 13))
    for rule, c in rows:
        for i in range(1, n+1):
            b.append(f'<circle cx="{x0+dx*i:.1f}" cy="{y0-rule(i)*k:.1f}" r="5.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/>')
    return b


def arm(x0, other):
    """What one sees from the jetty: a rope with marks and only two lights; other is the number of ropes that one guesses behind it."""
    y, w = 96, 230
    b = [f'<path d="M{x0+76} 92 L{x0+w-76} 92 L{x0+w+4} 208 L{x0-4} 208 Z" fill="{DEEP}"/>', f'<path d="M{x0+92} 92 L{x0+w-92} 92 L{x0+w-52} 208 L{x0+52} 208 Z" fill="#8fbccd" opacity=".6"/>']
    b += [line(x0, y-34, x0, y+42, WOOD, 6), line(x0+w, y-34, x0+w, y+42, WOOD, 6)]
    b += [line(x0+6*i, y-26+other*i, x0+w-6*i, y-26+other*i, WOOD, 2.4-.4*i) for i in range(4)]
    for m in range(5, 40, 5):
        b.append(line(x0+w*m/40, y-30, x0+w*m/40, y-22, INK, 1.4))
    for m in (10, 30):
        b += [text(x0+w*m/40, y-38, str(m), 15), lamp(x0+w*m/40, y-9, 1.35)]
    return b


# 1: the two arms from the jetty
W, H = 620, 300
body = [f'<rect width="{W}" height="{H}" fill="{FOG}"/>']
body += arm(40, 3)+arm(350, 3)
body += [f'<path d="M262 212 C276 120 292 92 310 88 C328 92 344 120 358 212 Z" fill="{SNOW}" stroke="{SOFT}"/>']
body += [line(310, 100, 310, 70, WOOD, 4), f'<path d="M310 50 L296 82 L324 82 Z" fill="{GREEN}"/>', f'<path d="M310 36 L300 62 L320 62 Z" fill="{GREEN}"/>']
body += [f'<rect y="206" width="{W}" height="94" fill="{DEEP}"/>']
body += [f'<rect x="150" y="262" width="320" height="16" fill="{WOOD}"/>'] + [line(x, 278, x, 300, WOOD, 8) for x in (170, 250, 370, 450)]
body += [person('oliver', 212, 262, .95, -1, 42), person('abel', 268, 262, .95, 1), person('alice', 330, 262, .95, 1, 20), palsev(404, 262, .95, -1), cat(448, 262, .6, INK, 1)]
save('1-jetty.svg', W, H, body, 'Two arms of a river in fog, each with two lights at the marks 10 and 30')

# 2: the two arms as rows
W, H = 620, 330
body = chart([(west, RED)], 8, 44, 145, 28, 2.9)+chart([(east, BLUE)], 8, 344, 145, 28, 2.9)
for x0, rule, c in ((44, west, RED), (344, east, BLUE)):
    pts = ' '.join(f'{x0+28*i:.1f},{145-rule(i)*2.9:.1f}' for i in range(1, 9))
    body.insert(0, f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="13" opacity=".16" stroke-linejoin="round" stroke-linecap="round"/>')
    body += [text(x0+250, 145-20*2.9+5, '. . .', 16, INK, 'start')]
for x0 in (44, 344):   # the same two places, seen from the jetty
    y = 240
    body += [line(x0+20, y, x0+230, y, WOOD, 3)]
    for m in range(0, 41, 10):
        body += [line(x0+25+m*5, y-6, x0+25+m*5, y+6, INK, 1.4), text(x0+25+m*5, y+26, str(m), 13)]
    body += [lamp(x0+25+m*5, y, 1.25) for m in (10, 30)]
body += [f'<path d="M{x} 178 v24 m-6 -8 l6 9 l6 -9" fill="none" stroke="{INK}" stroke-width="1.8"/>' for x in (169, 469)]
body += [text(310, 246, '=', 30)]
save('2-arms.svg', W, H-40, body, 'The lamps of the west arm jump between 10 and 30, those of the east arm stay at 30 after the first one')

# 3: the main river
W, H = 620, 300
n = 24
body = [f'<polyline points="{" ".join(f"{50+22*i:.1f},{262-river(i)*5.6:.1f}" for i in range(1, n+1))}" fill="none" stroke="{BLUE}" stroke-width="1.3" opacity=".5"/>']
for m in range(0, 41, 10):
    body += [line(50, 262-m*5.6, 600, 262-m*5.6, SOFT, 1), text(42, 267-m*5.6, str(m), 13, INK, 'end')]
body += [line(50, 262-20*5.6, 600, 262-20*5.6, GREEN, 2, 'stroke-dasharray="7 6"')]
for i in range(1, n+1):
    x = 50+22*i
    body += [line(x, 262, x, 38, WOOD, 1, 'opacity=".45"'), text(x, 281, str(i), 11), f'<circle cx="{x}" cy="{262-river(i)*5.6:.1f}" r="5" fill="{LAMP}" stroke="{INK}" stroke-width="1.2"/>']
for i, s in ((1, '40'), (2, '10'), (3, '26.7'), (4, '15'), (5, '24'), (6, '16.7')):
    y = 262-river(i)*5.6
    body += [text(50+22*i+(12 if i == 1 else 0), y+(-12 if i % 2 else 22), s, 13, INK, 'start' if i == 1 else 'middle', f'stroke="{PAPER}" stroke-width="4" paint-order="stroke"')]
save('3-river.svg', W, H, body, 'The lamps of the main river: 40, 10, 26.7, 15, 24, 16.7 and so on, closer and closer to 20')

# the play on paper: a hidden rule, and one number after the other
W, H = 620, 210
body = [line(40, 150, 420, 150, WOOD, 3)]
for m in range(0, 41, 10):
    x = 50+m*9
    body += [line(x, 143, x, 157, INK, 1.4), text(x, 176, str(m), 13)]
body += [lamp(50+m*9, 150, 1.2) for m in (10, 30, 25, 22.5)]
seen = (10, 30, 25, 22.5)
body += [text(50+m*9, 116-(18 if m == 22.5 else 0), str(i+1), 14) for i, m in enumerate(seen)]
body += [text(50+22.5*9, 74, '?', 26, RED), person('oliver', 492, 188, 1.15, -1, 25), person('alice', 566, 188, 1.15, -1, 10)]
save('play-still.svg', W, H, body, 'Four lamps on one rope, with their numbers')
