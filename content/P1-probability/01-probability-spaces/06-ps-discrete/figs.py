"""The pictures of P1 1.6: bags that are all alike, the jar after each key, and the same pound cut in two ways."""
import math

from kit import GOLD, INK, RED, WOOD, cat, line, person, save, text

VIOLET, LIGHT, GREY, LAMP, SAND = '#7c3aed', '#c9b7ee', '#8b8f98', '#f5cf5b', '#e3c27a'


def key(x, y, s=1.0, a=0, c=GOLD):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s:.3f})"><circle cy="8" r="7" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M0 15 V38 M0 36 H8 M0 29 H6" fill="none" stroke="{c}" stroke-width="3.6"/></g>'


def bag(x, y, r, c=SAND):
    """A paper bag that hangs at (x, y); its area is as r squared."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({r/20:.3f})"><path d="M-5 0 C-6 6 -20 14 -19 28 C-18 42 18 42 19 28 C20 14 6 6 5 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M-9 -6 L-4 1 H4 L9 -6 L3 -4 L0 -8 L-3 -4 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/></g>')


def jar(x, y, w, h, p):
    """A glass jar with its foot at (x, y); p is the part that is full."""
    f = (h - 8) * p
    return (f'<rect x="{x-w/2+3:.1f}" y="{y-3-f:.1f}" width="{w-6}" height="{f:.1f}" fill="{SAND}"/>'
            f'<path d="M{x-w/2} {y-h} V{y-8} Q{x-w/2} {y} {x-w/2+8} {y} H{x+w/2-8} Q{x+w/2} {y} {x+w/2} {y-8} V{y-h}" fill="#dcecf3" fill-opacity=".3" stroke="{INK}" stroke-width="2.4"/><path d="M{x-w/2-5} {y-h} H{x+w/2+5}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')


def chain(x, y0, y1, c='#4d5159'):
    n = round((y1 - y0) / 13)
    return ''.join(f'<ellipse cx="{x}" cy="{y0+(k+.5)*(y1-y0)/n:.1f}" rx="{5 if k % 2 else 2.4}" ry="8.4" fill="none" stroke="{c}" stroke-width="2.8"/>' for k in range(n))


# ---- 1: all alike
b = ['<rect width="720" height="380" fill="#6b4a38"/>', '<rect y="326" width="720" height="54" fill="#4c342a"/>', chain(360, 0, 40, '#c4c8cf')]
b += [f'<rect x="16" y="40" width="720" height="52" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<rect x="334" y="48" width="52" height="20" rx="3" fill="{LAMP}" stroke="{INK}" stroke-width="1.4"/>', text(360, 63, '1', 15)]
x, w, k = 48, 56.0, 0
while x < 716:
    r = w / 56
    b += [f'<circle cx="{x:.1f}" cy="80" r="{max(1.2, 3.4*r):.1f}" fill="{INK}"/>', key(x, 82, r)]
    if k < 8: b += [bag(x, 82 + 47 * r, 13 * r)]
    x += w; w *= .932; k += 1
b += [f'<rect x="300" y="252" width="190" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="314" y="265" width="162" height="80" fill="#8f6a48" stroke="{INK}" stroke-width="2"/>', jar(400, 252, 50, 70, .0)]
b += [person('oliver', 268, 358, 1.25, 1, 40), person('alice', 120, 358, 1.25, 1, 62), cat(345, 252, .62)]
b += [f'<path d="M590 224 V350 M590 292 H660 M656 292 V350" fill="none" stroke="{WOOD}" stroke-width="8"/>']
b += [person(('edmund', dict(coat='#39424e', hair='#b9b5ab', legs='#39424e', h=142)), 622, 308, 1.1, -1), '<path d="M622 286 L588 290 L588 350 L576 350" fill="none" stroke="#2d2d33" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>']
b += ['<g transform="translate(592 274)"><ellipse rx="25" ry="6" fill="#1f1f24"/><path d="M-16 0 C-16 -24 16 -24 16 0 Z" fill="#1f1f24"/></g>']
save('6-alike.svg', 720, 380, b, 'A long board with keys hangs on a chain; the first eight keys have bags of the same size, the others have none, and the jar on the desk is empty')

# ---- 2: what stays in the jar
b = ['<rect width="720" height="352" fill="#faf8f3"/>', '<rect y="306" width="720" height="46" fill="#e4d9c4"/>']
for k in range(5):
    x = 66 + 130 * k
    b += [jar(x, 306, 74, 158, 1 / (k + 1)), text(x, 336, ['1', '1/2', '1/3', '1/4', '1/5'][k], 21, VIOLET)]
    if k < 4:
        r = 40 * math.sqrt(1 / ((k + 1) * (k + 2)))
        b += [line(x + 65, 24, x + 65, 34, INK, 3), key(x + 65, 32, .9), bag(x + 65, 78, r), text(x + 65, 78 + 2 * r + 24, ['1/2', '1/6', '1/12', '1/20'][k], 19)]
b += [f'<rect x="24" y="10" width="672" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', cat(668, 306, .8, look=-1)]
save('6-jar.svg', 720, 352, b, 'Five jars with one, a half, a third, a quarter and a fifth of the sand; between them hang bags with a half, a sixth, a twelfth and a twentieth')


# ---- 3: the same pound twice
def strip(y, ends, h=62, x0=30, w=660):
    b, a = [f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="#ece8df"/>'], 0
    for n, e in enumerate(ends, 1):
        b += [f'<rect x="{x0+w*a:.2f}" y="{y}" width="{max(w*(e-a), .3):.2f}" height="{h}" fill="{VIOLET if n % 2 else LIGHT}"/>']
        if w * (e - a) > 15: b += [text(x0 + w * (a + e) / 2, y + h / 2 + 7, n, 20 if w * (e - a) > 30 else 13, '#fff' if n % 2 else INK)]
        a = e
    return b + [f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2"/>']


b = ['<rect width="720" height="300" fill="#faf8f3"/>'] + strip(44, [1 - .5**n for n in range(1, 25)]) + strip(186, [1 - 1 / (n + 1) for n in range(1, 60)])
for y, e in ((44, 1 - .5**9), (186, .9)):
    x = 30 + 660 * e
    b += [f'<path d="M{x:.1f} {y+70} V{y+80} H690 V{y+70}" fill="none" stroke="{RED}" stroke-width="2.4"/>', text((x + 690) / 2, y + 98, '10, 11, 12 ...', 14, RED, 'middle' if e < .95 else 'end')]
save('6-two.svg', 720, 300, b, 'Two strips of the same length: the upper one is cut in halves again and again, the lower one into a half, a sixth, a twelfth and so on; the far rooms have a tenth below and almost nothing above')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>', chain(320, 0, 34), f'<rect x="40" y="34" width="560" height="34" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
b += [f'<circle cx="{80+68*k}" cy="58" r="4" fill="{INK}"/>' + bag(80 + 68 * k, 68, 46 * math.sqrt(.5 / 3**k)) for k in range(8)]
b += [f'<rect x="60" y="216" width="440" height="30" fill="#f4f5f7" stroke="{INK}" stroke-width="1.6"/><rect x="60" y="216" width="330" height="30" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/><path d="M500 202 V260" stroke="{RED}" stroke-width="3.4"/>', text(500, 280, '1', 18, RED), text(225, 238, '3/4', 18), cat(570, 262, .9, look=-1)]
save('play-still.svg', 640, 290, b, 'A board on a chain with bags that get smaller, and below it a strip of sand that is three quarters full')
