"""The pictures of T1 5.4: the archive with the gap, the folded strip for 12, the cake with 12 slices, and the red book on page 12."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'


def folk(x, y, h, coat, hair, s=1.0, look=1, arm=-60, style='', legs='#3b3a36'):
    """A person of the office from the side of the reader; style: bun, bald, cap, plait, short; bust cuts the legs off."""
    a, sh = radians(arm), -h+36
    ax, ay, hy = 7+40*cos(a), sh+8-40*sin(a), -h+17
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if 'bust' not in style: g += f'<path d="M-6 -24 V-3 H1 M7 -24 V-3 H14" fill="none" stroke="{legs}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    if 'skirt' in style: g += f'<path d="M-10 {sh+2} H10 L20 -12 H-19 Z" fill="{coat}" stroke="{coat}" stroke-width="5" stroke-linejoin="round"/>'
    else: g += f'<path d="M-11 {sh} H11 L15 -20 H-15 Z" fill="{coat}" stroke="{coat}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<path d="M-2 {sh-2} L4 {sh+12} L10 {sh-2} Z" fill="{PAPER}"/>'
    g += f'<line x1="7" y1="{sh+8}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><line x1="7" y1="{sh+8}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{coat}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    if 'bun' in style: g += f'<circle cx="-13" cy="{hy-13}" r="8" fill="{hair}"/>'
    if 'plait' in style: g += f'<path d="M-12 {hy} q-9 16 -5 32" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="{hy}" r="15.5" fill="{SKIN}"/>'
    if 'bald' in style: g += f'<path d="M-15.5 {hy+6} C-22 {hy} -20 {hy-10} -13 {hy-10} C-12 {hy-3} -11 {hy+2} -15.5 {hy+6} Z" fill="{hair}"/>'
    else: g += f'<path d="M-16 {hy+5} C-20 {hy-19} 12 {hy-25} 15.5 {hy-5} C6 {hy-6} -5 {hy-8} -16 {hy+5} Z" fill="{hair}"/>'
    if 'pencil' in style: g += f'<path d="M-14 {hy-9} L10 {hy-3}" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/><path d="M10 {hy-3} l4 1" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
    if 'beard' in style: g += f'<path d="M7 {hy+4} C2 {hy+3} -2 {hy+7} -4 {hy+12} C2 {hy+12} 6 {hy+9} 8 {hy+7} C11 {hy+9} 16 {hy+12} 19 {hy+11} C17 {hy+6} 13 {hy+3} 7 {hy+4} Z" fill="{hair}"/>'
    eye = f'<path d="M1 {hy-1} h5 M9 {hy-1} h5" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>' if 'sleep' in style else f'<circle cx="4" cy="{hy-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{hy-1}" r="1.7" fill="{INK}"/>'
    if 'glass' in style: eye += f'<g fill="none" stroke="{INK}" stroke-width="1.2"><circle cx="3.4" cy="{hy-1}" r="4"/><circle cx="11.6" cy="{hy-1}" r="4"/></g>'
    return g+eye+f'<path d="M4 {hy+7} q4 3 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def book(x, y, w, h, c, s=''):
    """A closed book that stands, with a sign on its back."""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'+line(x+3, y-h+8, x+w-3, y-h+8, GOLD, 2)+line(x+3, y-8, x+w-3, y-8, GOLD, 2)+(text(x+w/2, y-h/2+6, s, 17, PAPER, 'middle', 'font-weight="700"') if s else '')


SHELF = '#6d5a43'


def spine(x, y, w, h, c, n, size=22, turn=0):
    """A book on the shelf with its bottom at y; the number is that of page 12."""
    b = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M{x+3} {y-h+14} H{x+w-3} M{x+3} {y-14} H{x+w-3}" stroke="{GOLD}" stroke-width="2.6"/>'
    if n == '': return b
    cx, cy = x+w/2, y-h/2
    r = f'rotate(-90 {cx} {cy})' if turn else ''
    return b+f'<g transform="{r}">'+text(cx, cy+size*.35, n, size, '#fff7dc', 'middle', 'font-weight="700"')+'</g>'


def night(w, h, x, y, floor=0):
    b = f'<rect width="{w}" height="{h}" fill="#4a4653"/>'+(f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="#5c5348"/>' if floor else '')
    return b+f'<circle cx="{x}" cy="{y}" r="250" fill="{GOLD}" opacity=".12"/><circle cx="{x}" cy="{y}" r="165" fill="{GOLD}" opacity=".15"/><circle cx="{x}" cy="{y}" r="85" fill="{GOLD}" opacity=".16"/>'


def candle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 0 H13 L10 -7 H-10 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.1"/><rect x="-5" y="-34" width="10" height="27" fill="#fff7dc" stroke="{INK}" stroke-width="1.1"/><path d="M0 -36 C-8 -45 0 -51 0 -60 C6 -50 8 -45 0 -36 Z" fill="{GOLD}"/></g>'


def archive():
    b = [night(760, 420, 330, 190, 354)]
    for y in (60, 214): b.append(f'<rect x="0" y="{y}" width="760" height="12" fill="{SHELF}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(''.join(spine(x, 60, w, 46, c, '') for x, w, c in ((30, 26, '#5b6b70'), (56, 22, '#6b5a70'), (120, 30, '#5f6b52'), (150, 20, '#70594d'), (214, 24, '#5b6b70'), (238, 26, '#5f6b52'), (330, 22, '#6b5a70'), (352, 30, '#70594d'), (440, 24, '#5b6b70'), (464, 24, '#6b5a70'), (560, 26, '#5f6b52'), (586, 22, '#5b6b70'), (660, 26, '#70594d'), (686, 22, '#6b5a70'))))
    b.append(spine(26, 214, 52, 116, '#4d6b66', 1, 28)+spine(78, 214, 40, 104, '#55753a', 6, 28))
    b.append(spine(166, 214, 44, 112, '#4a5a7a', 12, 26)+spine(210, 214, 46, 108, '#7a4a72', 28, 26))
    b.append(spine(306, 214, 42, 104, '#8a6a3a', 4, 28)+spine(348, 214, 44, 112, '#4a5a7a', 12, 26))
    b.append(spine(522, 214, 78, 130, '#a33a35', 4096, 28)+cat(480, 212, 1.02))
    b.append(spine(686, 214, 16, 92, '#8d8a86', 0, 15))
    b.append(folk(664, 402, 142, '#8f4331', '#c9c2b4', 1.12, -1, 62, 'skirt bun'))
    b.append(person('alice', 392, 402, 1.2, 1, 52)+candle(436, 296, .95)+person('oliver', 250, 402, 1.3, 1, 40))
    b.append(f'<g transform="translate(320 316)"><path d="M0 0 L-34 -7 V22 L0 28 L34 22 V-7 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M0 0 V28" stroke="{INK}" stroke-width="1.2"/>'+text(-17, 16, 1, 16, INK, 'middle', 'font-weight="700"')+text(17, 16, 1, 16, INK, 'middle', 'font-weight="700"')+'</g>')
    save('1-archive.svg', 760, 420, b, 'A long shelf by candlelight. The books stand in pairs, with 1 and 6, 12 and 28, 4 and 12 on their backs. Next to a red book with 4096 there is a gap, and a cat sits in it.')


def fold():
    u, x0, y0, ds = 84, 128, 128, (1, 2, 3, 4, 6, 12)
    b = [f'<rect width="760" height="400" fill="{WALL}"/>']
    for i, c in ((0, RED), (1, BLUE), (2, GREEN)):
        a, z = x0+u*(i+.5), x0+u*(5.5-i)
        b.append(f'<path d="M{a} {y0-6} C{a} {y0-(120-42*i)*.95:.0f} {z} {y0-(120-42*i)*.95:.0f} {z} {y0-6}" fill="none" stroke="{c}" stroke-width="4"/>')
    for i, d in enumerate(ds): b.append(f'<rect x="{x0+u*i}" y="{y0}" width="{u}" height="60" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'+text(x0+u*(i+.5), y0+42, d, 34, (RED, BLUE, GREEN, GREEN, BLUE, RED)[i], 'middle', 'font-weight="700"'))
    b.append(f'<path d="M{x0+3*u} {y0-34} V{y0+78}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 6"/>')
    y1 = 258
    b.append(f'<path d="M{x0+u} {y1} H{x0+4*u} C{x0+4*u+58} {y1} {x0+4*u+58} {y1+118} {x0+4*u} {y1+118} H{x0+u} V{y1+64} H{x0+4*u} C{x0+4*u+8} {y1+64} {x0+4*u+8} {y1+54} {x0+4*u} {y1+54} H{x0+u} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
    for i, (p, q, c) in enumerate(((1, 12, RED), (2, 6, BLUE), (3, 4, GREEN))):
        x = x0+u*(i+1.5)
        b.append(text(x, y1+39, p, 32, c, 'middle', 'font-weight="700"')+text(x, y1+103, q, 32, c, 'middle', 'font-weight="700"'))
        if i: b.append(f'<path d="M{x-u/2} {y1} V{y1+54} M{x-u/2} {y1+64} V{y1+118}" stroke="{SOFT}" stroke-width="1.6"/>')
    b.append(folk(672, 392, 132, '#8f4331', '#c9c2b4', 1.1, -1, 34, 'skirt bun')+cat(94, 392, 1.0))
    save('2-fold.svg', 760, 400, b, 'A strip with 1, 2, 3, 4, 6 and 12. Arcs join 1 and 12, 2 and 6, 3 and 4. Below, the strip is folded in the middle, and the partners lie on each other.')


def cake():
    col = {12: '#e9a27c', 6: '#a9cfa0', 4: '#9cc3e0', 3: '#f3d98b', 2: '#d9a9c4', 1: '#c8bfe6'}
    cx, cy, r = 220, 212, 178
    b = [f'<rect width="760" height="424" fill="{WALL}"/><ellipse cx="{cx}" cy="{cy+16}" rx="{r+22}" ry="{r+14}" fill="#d9d2c3"/>']
    for k in range(1, 13):
        g = {1: 1, 2: 2, 3: 3, 4: 4, 6: 6, 12: 12}[max(d for d in (1, 2, 3, 4, 6, 12) if k % d == 0)]
        a, z, m = radians(30*(k-1)-90), radians(30*k-90), radians(30*k-105)
        b.append(f'<path d="M{cx} {cy} L{cx+r*cos(a):.1f} {cy+r*sin(a):.1f} A{r} {r} 0 0 1 {cx+r*cos(z):.1f} {cy+r*sin(z):.1f} Z" fill="{col[12//g]}" stroke="{INK}" stroke-width="2"/>')
        b.append(text(round(cx+r*.76*cos(m), 1), round(cy+r*.76*sin(m)+8, 1), f'{k//g}/{12//g}' if k < 12 else 1, 22, INK, 'middle', 'font-weight="700"'))
    for i, (d, n) in enumerate(((12, 4), (6, 2), (4, 2), (3, 2), (2, 1), (1, 1))):
        y = 36+i*46
        b.append(f'<rect x="446" y="{y}" width="46" height="34" rx="5" fill="{col[d]}" stroke="{INK}" stroke-width="1.6"/>'+text(469, y+25, d, 23, INK, 'middle', 'font-weight="700"'))
        b.append(''.join(f'<circle cx="{524+j*30}" cy="{y+17}" r="11" fill="{col[d]}" stroke="{INK}" stroke-width="1.6"/>' for j in range(n))+text(672, y+26, n, 25, INK, 'middle', 'font-weight="700"'))
    b.append(f'<path d="M646 314 H698" stroke="{INK}" stroke-width="2.6"/>'+text(672, 344, 12, 29, INK, 'middle', 'font-weight="700"'))
    b.append(person('alice', 560, 414, .88, -1, 40)+cat(476, 414, .8))
    save('3-cake.svg', 760, 424, b, 'A cake with twelve slices, coloured by the number below after shortening. There are 4, 2, 2, 2, 1 and 1 of the six colours, together 12.')


def tea():
    b = [night(760, 420, 372, 150, 352)]
    b.append(f'<path d="M120 246 H640 V262 H120 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M150 262 V384 M610 262 V384" stroke="{SHELF}" stroke-width="14"/>')
    b.append(f'<path d="M380 246 L250 232 V120 L380 134 L510 120 V232 Z" fill="{PAPER}" stroke="#a33a35" stroke-width="7" stroke-linejoin="round"/><path d="M380 134 V246" stroke="{INK}" stroke-width="1.6"/>')
    b.append(text(314, 196, 12, 44, SOFT, 'middle', 'font-weight="700"')+text(446, 196, 4096, 44, INK, 'middle', 'font-weight="700"'))
    for i, d in enumerate((1, 2, 3, 4, 6, 12)):
        x = 152+i*78
        b.append(f'<rect x="{x}" y="24" width="62" height="50" rx="6" fill="#f7efdd" stroke="{INK}" stroke-width="1.6"/>'+text(x+31, 60, '?', 34, RED, 'middle', 'font-weight="700"')+text(x+31, 98, d, 21, '#f7efdd', 'middle', 'font-weight="700"'))
        if i: b.append(text(x-8, 58, '+', 22, '#f7efdd', 'middle', 'font-weight="700"'))
    b.append(candle(560, 246, 1.1))
    b.append(person('oliver', 90, 404, 1.35, 1, -20)+person('alice', 672, 404, 1.25, -1, 50)+cat(420, 402, 1.0))
    b.append(f'<g transform="translate(146 322)"><path d="M-17 0 H17 C16 18 9 24 0 24 C-9 24 -16 18 -17 0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M17 5 q12 1 9 9 q-3 6 -13 3" fill="none" stroke="{INK}" stroke-width="2"/><path d="M4 2 L12 -24" stroke="#cfcac0" stroke-width="3.4" stroke-linecap="round"/><path d="M-9 -8 q-5 -8 0 -15 t0 -15" fill="none" stroke="#f7efdd" stroke-width="2" opacity=".7"/></g>')
    save('4-tea.svg', 760, 420, b, 'An open red book shows 4096 on page 12. Above it stand six question marks for 1, 2, 3, 4, 6 and 12. Oliver holds a cup of tea.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>', spine(40, 190, 84, 140, '#4a5a7a', 12, 34)+spine(150, 190, 84, 140, '#4d6b66', 1, 34)+spine(262, 190, 76, 140, '#7a4a72', 28, 34)]
    b.append(text(137, 128, '·', 40, INK, 'middle', 'font-weight="700"')+text(248, 130, '=', 30, INK, 'middle', 'font-weight="700"')+f'<rect x="16" y="190" width="328" height="12" fill="{SHELF}"/>'+text(180, 236, 12, 26, INK, 'middle', 'font-weight="700"'))
    save('play-still.svg', 360, 250, b, 'Two books are mixed and give a third one. On page 12 they say 12, 1 and 28.')


archive(); fold(); cake(); tea(); still()
