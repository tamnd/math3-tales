"""The pictures of T1 5.3: the two windows with the frames, the perfect numbers as rectangles, the glasses of the odd numbers, and the door behind the empty frame."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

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


def tag(x, y, n, s=1.0, size=20):
    """A tin tag with a number and a hole."""
    n = str(n); w = (len(n)*11+18)*size/20
    g = f'<rect x="{x-w*s/2:.1f}" y="{y-15*s:.1f}" width="{w*s:.1f}" height="{30*s:.1f}" rx="{6*s:.1f}" fill="#e3e0d8" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>'
    return g+text(x, y+size*.35*s, n, size*s, INK, 'middle', 'font-weight="700"')


def counter(x, y, k, w=92, h=92, who='', shut=False):
    """A counter window with its number above; (x, y) is the middle of its sill."""
    cid = f'c{x:.0f}{y:.0f}'
    g = f'<clipPath id="{cid}"><rect x="{x-w/2+4}" y="{y-h}" width="{w-8}" height="{h}"/></clipPath><rect x="{x-w/2}" y="{y-h-4}" width="{w}" height="{h+4}" fill="{"#b9b2a4" if shut else "#fff6dd"}" stroke="{WOOD}" stroke-width="7"/>'
    g += f'<g clip-path="url(#{cid})">{who}</g>'
    if shut: g += f'<rect x="{x-w/2+4}" y="{y-h}" width="{w-8}" height="{h*.62}" fill="#8f8a7c"/>'+''.join(line(x-w/2+4, y-h+i*9, x+w/2-4, y-h+i*9, '#6f6a5e', 1.2) for i in range(1, 7))
    g += f'<rect x="{x-w/2-7}" y="{y}" width="{w+14}" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y-h-20}" r="15" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'
    return g+text(x, y-h-13, k, 20, INK, 'middle', 'font-weight="700"')


def frame(x, y, w, h, body=''):
    """A golden frame with its picture."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f7efdd" stroke="{INK}" stroke-width="13"/>'+body+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{GOLD}" stroke-width="9"/>'


def win(k, x, w, who):
    """A window of the fifth counter with somebody in it."""
    return f'<clipPath id="w{k}"><rect x="{x}" y="150" width="{w}" height="130"/></clipPath><rect x="{x}" y="150" width="{w}" height="130" fill="#d8c9a6" stroke="#8a6a45" stroke-width="9"/><g clip-path="url(#w{k})">{who}</g><rect x="{x-14}" y="278" width="{w+28}" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><rect x="{x-6}" y="291" width="{w+12}" height="100" fill="#a98c62" stroke="{INK}" stroke-width="1.4"/>'


def frames():
    b = [f'<rect width="760" height="440" fill="{WALL}"/><rect y="391" width="760" height="49" fill="#c9b48f"/>']
    looks = ((6, '#4d6b66', '#a8492e', 'bust short'), (28, '#7a4a72', '#d9b25a', 'bust bun'), (496, '#55753a', '#8d8a86', 'bust bald beard'), (8128, '#4a5a7a', '#26211f', 'bust glass'))
    for i, (n, c, h, st) in enumerate(looks):
        x = 34+i*92
        b.append(f'<clipPath id="f{i}"><rect x="{x}" y="24" width="70" height="68"/></clipPath>'+frame(x, 24, 70, 68, f'<g clip-path="url(#f{i})">'+folk(x+33, 122, 94, c, h, 1, 1, -80, st)+'</g>')+text(x+35, 122, n, 22, INK, 'middle', 'font-weight="700"'))
    b.append(frame(548, 20, 96, 92, '<rect x="555" y="27" width="82" height="78" fill="#b9b5aa"/>'))
    b.append(win(0, 120, 190, folk(215, 296, 112, '#4a5a7a', '#8a5a2b', 1.15, 1, 60, 'bust glass'))+win(1, 500, 190, folk(612, 298, 114, '#8f4331', '#c9c2b4', 1.15, -1, -40, 'bust bun')))
    b.append(f'<rect x="506" y="270" width="60" height="8" fill="#f7efdd" stroke="{INK}" stroke-width="1.3"/>')
    b.append(person('oliver', 92, 428, 1.25, 1, 64)+person('alice', 470, 428, 1.15, 1, 48)+cat(404, 428, .95))
    b.append(folk(690, 430, 78, '#5d8a8a', '#8a5a2b', 1.05, -1, -30, 'skirt plait')+tag(642, 372, 1, .9, 24)+folk(738, 430, 128, '#55753a', '#26211f', 1, -1, -70, ''))
    b.append(f'<path d="M716 316 H758" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><path d="M725 314 V292 H750 V314 Z" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>')
    save('1-frames.svg', 760, 440, b, 'Two windows. Over the left one hang the pictures of 6, 28, 496 and 8128. Over the right one hangs an empty golden frame.')


def rows():
    col = ['#f3c98b', '#a9cfa0', '#9cc3e0', '#d9a9c4', '#c8bfe6', '#f0d78f', '#b9d6cf', '#e8b7a2', '#cfd7a6']
    b = [f'<rect width="760" height="430" fill="{WALL}"/>']
    for q, h, u, x0, y0 in ((3, 2, 34, 40, 46), (7, 4, 34, 196, 46), (31, 16, 9.2, 456, 46)):
        run, y, k, c = 0, 0, 1, 0
        while k <= h:
            b.append(f'<rect x="{x0+run*u:.1f}" y="{y0}" width="{k*u:.1f}" height="{u}" fill="{col[c]}" stroke="{INK}" stroke-width="1.6"/>')
            if k*u > 20: b.append(text(round(x0+(run+k/2)*u, 1), y0+u-(1 if u < 20 else 9), k, 10 if u < 20 else 22, INK, 'middle', 'font-weight="700"'))
            run, k, c = run+k, 2*k, c+1
        y, k = 1, 1
        while y < h:
            b.append(f'<rect x="{x0}" y="{y0+y*u:.1f}" width="{q*u:.1f}" height="{k*u:.1f}" fill="{col[c]}" stroke="{INK}" stroke-width="1.6"/>')
            b.append(text(round(x0+q*u/2, 1), round(y0+(y+k/2)*u+(3.6 if u*k < 12 else 6 if u*k < 20 else 8), 1), q*k, 10.5 if u*k < 12 else 17 if u*k < 20 else 23, INK, 'middle', 'font-weight="700"'))
            y, k, c = y+k, 2*k, c+1
        if u > 20: b.append(''.join(line(x0+i*u, y0, x0+i*u, y0+h*u, '#3b3a36', .35) for i in range(1, q))+''.join(line(x0, y0+j*u, x0+q*u, y0+j*u, '#3b3a36', .35) for j in range(1, h)))
        b.append(text(round(x0+q*u/2, 1), round(y0+h*u+36), q*h, 30, INK, 'middle', 'font-weight="700"'))
    b.append(person('oliver', 110, 412, 1.35, 1, 58)+folk(330, 414, 128, '#4a5a7a', '#8a5a2b', 1.1, -1, 40, 'glass')+cat(230, 412, 1.0))
    b.append(f'<path d="M420 396 h250 v18 h-250 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M640 396 l-26 -52 l6 -3 l26 55 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/><rect x="450" y="386" width="120" height="10" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    save('2-rows.svg', 760, 430, b, 'Three rectangles for 6, 28 and 496. The doubles fill the first row, and each further divisor fills as many rows as are above it.')


def glasses():
    b = [f'<rect width="760" height="380" fill="{WALL}"/><rect y="322" width="760" height="58" fill="#c9b48f"/>']
    for i, (n, s) in enumerate(((3, 1), (15, 9), (45, 33), (105, 87), (315, 309), (945, 975))):
        x, h = 28+i*108, 210*min(s/n, 1)
        b.append(f'<path d="M{x+5} {318-h:.1f} H{x+79} V318 H{x+5} Z" fill="#7fb4d8"/>')
        if s > n: b.append(f'<path d="M{x-3} 108 C{x+10} 86 {x+74} 86 {x+87} 108 C{x+100} 140 {x+90} 200 {x+94} 322 H{x+84} V108 H{x} V322 H{x-10} C{x-6} 210 {x-16} 140 {x-3} 108 Z" fill="#7fb4d8"/>')
        b.append(f'<path d="M{x} 96 V322 H{x+84} V96" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>')
        b.append(text(x+42, 356, n, 28, INK, 'middle', 'font-weight="700"')+text(x+42, 78 if s > n else 82, s, 24, RED if s > n else BLUE, 'middle', 'font-weight="700"'))
    b.append(f'<path d="M18 108 H664" stroke="{RED}" stroke-width="2" stroke-dasharray="7 6"/>')
    b.append(person('alice', 712, 372, 1.25, -1, 62)+cat(20+664, 376, .7))
    save('3-glasses.svg', 760, 380, b, 'Six glasses for 3, 15, 45, 105, 315 and 945. The water is the sum of the smaller divisors. The glass of 315 is almost full, and the glass of 945 runs over.')


def door():
    b = [f'<rect width="760" height="410" fill="#4a4653"/><rect y="344" width="760" height="66" fill="#5c5348"/><circle cx="212" cy="196" r="250" fill="{GOLD}" opacity=".13"/><circle cx="212" cy="196" r="160" fill="{GOLD}" opacity=".16"/>']
    b.append('<path d="M336 344 V52 H520 V344" fill="#5a5366" stroke="#d9b25a" stroke-width="3"/><path d="M356 324 V72 H500 V324 Z" fill="none" stroke="#6d667a" stroke-width="3"/>')
    b.append(f'<circle cx="378" cy="196" r="15" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M378 187 a5 5 0 0 1 3 9 l3 10 h-12 l3 -10 a5 5 0 0 1 3 -9 Z" fill="{INK}"/>')
    b.append('<g transform="rotate(16 470 40)">'+frame(446, 86, 116, 110, '<rect x="454" y="94" width="100" height="94" fill="#cfcbc0"/>'+''.join(f'<path d="M464 {112+i*18} q8 -8 16 0 t16 0 t16 0 t16 0 t{w} 0" fill="none" stroke="{INK}" stroke-width="2"/>' for i, w in enumerate((14, 9, 14, 4))))+'</g>')
    b.append(f'<g transform="translate(130 296)"><path d="M-90 8 H80 V48 H-90 Z" fill="#a98c62"/><path d="M-100 0 H90 V10 H-100 Z" fill="{WOOD}"/><path d="M-14 0 H14 L9 -12 H-9 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><path d="M-10 -12 C-18 -34 -8 -40 -7 -52 H7 C8 -40 18 -34 10 -12 Z" fill="#fff7dc" stroke="{INK}" stroke-width="1.2"/><path d="M0 -16 C-9 -26 0 -32 0 -42 C6 -32 9 -26 0 -16 Z" fill="{GOLD}"/></g>')
    b.append(folk(286, 392, 142, '#8f4331', '#c9c2b4', 1.15, 1, 24, 'skirt bun'))
    b.append(f'<g fill="none" stroke="{GOLD}" stroke-width="4"><circle cx="336" cy="256" r="8"/><path d="M344 254 L366 246 M358 249 l3 8 M364 247 l3 8"/></g>')
    b.append(person('alice', 604, 394, 1.2, -1, 30)+f'<path d="M548 330 q-10 16 -4 34 q10 -6 18 0 q8 -16 0 -34 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>'+person('oliver', 684, 394, 1.3, -1, -40)+cat(440, 392, 1.0, INK, -1))
    save('4-door.svg', 760, 410, b, 'In the lamplight the empty frame hangs aside. Behind it a door with a keyhole can be seen, and the woman in the Sunday dress holds a key.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>', frame(110, 24, 140, 130, '<rect x="118" y="32" width="124" height="114" fill="#cfcbc0"/>')]
    for i, p in enumerate((2, 2, 7)): b.append(f'<circle cx="{110+i*70}" cy="202" r="25" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(110+i*70, 211, p, 27, INK, 'middle', 'font-weight="700"'))
    save('play-still.svg', 360, 250, b, 'An empty golden frame, and under it three primes, 2, 2 and 7.')


frames(); rows(); glasses(); door(); still()
