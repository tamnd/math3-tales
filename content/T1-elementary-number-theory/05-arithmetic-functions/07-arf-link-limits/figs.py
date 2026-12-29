"""Pictures of T1 5.7: the quiet Friday and the visitors of the last days."""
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


def old360(x, y, s=1.0, look=1, arm=20):
    """The visitor 360: small and round, white whiskers, a red waistcoat with two rows of buttons."""
    g = folk(x, y, 118, '#6d5a43', '#efece4', s, look, arm, 'bald beard')
    b = f'<path d="M-9 -84 L10 -84 L16 -22 L-9 -22 Z" fill="#a33a35" stroke="{INK}" stroke-width="1.2"/>'
    b += ''.join(f'<circle cx="{x0+i*k:.1f}" cy="{-79+i*4.8:.1f}" r="1.9" fill="{GOLD}"/>' for x0, k in ((-3, -.1), (7, .4)) for i in range(12))
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{b}</g>'


def registrar(x, y, s=1.0, look=1, arm=-60):
    """The registrar: a grey dress, a grey bun, pencils behind the ears and slippers of felt."""
    return folk(x, y, 134, '#5d6b78', '#a9a39a', s, look, arm, 'skirt bun pencil', '#9a958a')


def tag(x, y, n, s=1.0, size=20):
    """A tin tag with a number and a hole."""
    n = str(n); w = (len(n)*11+18)*size/20
    g = f'<rect x="{x-w*s/2:.1f}" y="{y-15*s:.1f}" width="{w*s:.1f}" height="{30*s:.1f}" rx="{6*s:.1f}" fill="#e3e0d8" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>'
    return g+text(x, y+size*.35*s, n, size*s, INK, 'middle', 'font-weight="700"')


def shutter(x, y, w=80, h=110):
    """A closed pair of shutters; (x, y) is the middle of the sill."""
    g = f'<rect x="{x-w/2-5}" y="{y-h-5}" width="{w+10}" height="{h+8}" fill="{STONE}" stroke="{INK}" stroke-width="1.2"/>'
    for a in (x-w/2, x+1): g += f'<rect x="{a}" y="{y-h}" width="{w/2-1}" height="{h}" fill="#55705f" stroke="{INK}" stroke-width="1.4"/>'+''.join(line(a+5, y-h+10+i*10, a+w/2-6, y-h+10+i*10, '#3f5548', 2.2) for i in range(int((h-10)//10)))
    return g


def table(x, y, w, h=34):
    """A table from the side; (x, y) is the middle of its top."""
    return f'<path d="M{x-w/2+14} {y+6} V{y+h} M{x+w/2-14} {y+6} V{y+h}" stroke="#8a6a45" stroke-width="7"/><rect x="{x-w/2}" y="{y}" width="{w}" height="9" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'


def book(x, y, w, h, c, s=''):
    """A closed book that stands, with a sign on its back."""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'+line(x+3, y-h+8, x+w-3, y-h+8, GOLD, 2)+line(x+3, y-8, x+w-3, y-8, GOLD, 2)+(text(x+w/2, y-h/2+6, s, 17, PAPER, 'middle', 'font-weight="700"') if s else '')


def tau(n): return sum(1 for d in range(1, n+1) if n % d == 0)


def cup(x, y, s=1.0, c=PAPER):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-11 -14 H11 Q11 0 4 0 H-4 Q-11 0 -11 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M11 -12 q8 1 5 6 q-2 4 -7 2" fill="none" stroke="{INK}" stroke-width="1.8"/><path d="M-14 1.5 H14" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>'


def quiet():
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="350" width="760" height="70" fill="{STONE}"/>']
    b.append(f'<rect x="24" y="24" width="172" height="58" rx="6" fill="{PAPER}" stroke="{WOOD}" stroke-width="6"/>'+text(110, 64, 5039, 32, INK, 'middle', 'font-weight="700"'))
    b.append(shutter(640, 150, 100, 118)+shutter(500, 150, 100, 118))
    who = [('#7b5a46', '#3b2f28', 'bust short', 1), ('#4d6b66', '#a8492e', 'bust bun', 1), ('#7a4a72', '#d9b25a', 'bust bun glass', 1), ('#55753a', '#26211f', 'bust bun', -1), ('#4a5a7a', '#8a5a2b', 'bust glass', -1), ('#7a6a5a', '#8d8a86', 'bust bald', -1)]
    for i, (c, h, st, lk) in enumerate(who): b.append(folk(150+i*62, 316, 122, c, h, 1.16, lk, -34, st))
    b.append(f'<rect x="104" y="276" width="400" height="86" fill="#c9a877" stroke="{INK}" stroke-width="1.4"/>'+table(304, 270, 424, 92))
    for i in range(6): b.append(f'<path d="M{126+i*66} 268 l8 -13 h34 l-6 13 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>')
    b.append(f'<path d="M296 266 V244 Q296 238 303 237 V227 H319 V237 Q326 238 326 244 V266 Z" fill="#27344f" stroke="{INK}" stroke-width="1.8"/>')
    b.append(old360(58, 404, 1.2, 1, 10))
    b.append(folk(580, 402, 168, '#6b6f57', '#4a3a2c', 1.12, -1, 22, 'short')+tag(586, 300, 5039, .72)+cup(530, 280, 1.2))
    b.append(folk(690, 404, 78, '#5d8a8a', '#8a5a2b', 1.5, -1, 20, 'skirt plait')+cup(630, 340, 1.2)+tag(690, 372, 1, .7))
    save('1-quiet.svg', 760, 420, b, 'Under a board with 5039 six clerks sit at one long table and write. An old man with many buttons sits by. A tall man with the tag 5039 and the tea girl with the tag 1 each hold a cup.')


def circles():
    x0, u, y0, v = 92, 58, 74, 30
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect x="{x0+10*u-27}" y="16" width="54" height="{44+10*v}" rx="9" fill="#ffe9ae" stroke="{GOLD}" stroke-width="3"/>']
    cols = (BLUE, RED, GREEN, '#8a5a2b', '#7a4a72', '#c8992b', '#4d6b66', '#a8492e', '#4a5a7a', '#55753a')
    for j, n in enumerate(range(5030, 5041)): b.append(text(x0+j*u, 46, n, 19, INK, 'middle', 'font-weight="700"'))
    for d in range(1, 11):
        y = y0+(d-1)*v+8; c = cols[d-1]; on = [j for j in range(11) if (5030+j) % d == 0]
        b.append(text(40, y+6, d, 20, c, 'middle', 'font-weight="700"')+line(x0-26, y, x0+10*u+14, y, SOFT, 1))
        for p, q in zip([on[0]-d, *on[:-1]], on, strict=True):
            a = max(p, -.45); b.append(f'<path d="M{x0+a*u:.0f} {y if a == p else y-9} Q{x0+(a+q)/2*u:.0f} {y-(20 if a == p else 14)} {x0+q*u} {y}" fill="none" stroke="{c}" stroke-width="1.8"/>')
        b.append(''.join(f'<circle cx="{x0+j*u}" cy="{y}" r="8" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for j in on))
    b.append(text(x0+10*u, 406, 60, 30, INK, 'middle', 'font-weight="700"'))
    save('2-circles.svg', 760, 420, b, 'A row for each visitor from 1 to 10 and a column for each day from 5030 to 5040. Each visitor has a dot on each of the days that belong to him. The last column is full.')


def bars(b, x0, y0, w, k, ns, guess=False):
    """A bar for each day; k pixels for one visitor."""
    for i, n in enumerate(ns):
        t = tau(n); x = x0+i*w
        if guess and i == len(ns)-1: b.append(f'<rect x="{x+1}" y="{y0-t*k}" width="{w-3}" height="{t*k}" fill="#fff3cf" stroke="{RED}" stroke-width="2.2" stroke-dasharray="6 5"/>')
        else: b.append(f'<rect x="{x+1}" y="{y0-t*k}" width="{w-3}" height="{t*k}" fill="{"#9db9d9" if t > 2 else RED}" stroke="{INK}" stroke-width="1"/>')
    b.append(line(x0-6, y0, x0+len(ns)*w+6, y0, INK, 2))


def longline():
    ns = list(range(5011, 5041)); x0, y0, w, k = 62, 376, 22, 5.2; b = [f'<rect width="760" height="420" fill="{WALL}"/>']
    for h in (10, 20, 30, 40, 50, 60): b.append(line(x0-6, y0-h*k, x0+30*w+6, y0-h*k, '#d5cbb6', 1)+text(x0-12, y0-h*k+5, h, 15, INK, 'end'))
    bars(b, x0, y0, w, k, ns, True)
    b.append(line(x0-6, y0-8.68*k, x0+30*w+6, y0-8.68*k, GOLD, 5)+text(x0+30*w+8, y0-8.68*k+6, '8.7', 18, '#8a6412', 'start', 'font-weight="700"'))
    b.append(text(x0+29.5*w, y0-60*k-10, 60, 24, RED, 'middle', 'font-weight="700"'))
    for n in (5011, 5016, 5022, 5030, 5040): b.append(text(x0+(n-5011+.5)*w, y0+24, n, 15, INK, 'middle'))
    save('3-line.svg', 760, 420, b, 'Bars for the visitors on the days 5011 to 5040. Most are lower than ten, a few reach 20 or 32, the primes have only 2. A golden line at 8.7 runs through. The last bar is dashed and reaches 60.')


def gap():
    b = ['<rect width="760" height="420" fill="#d8ccb2"/><rect y="352" width="760" height="68" fill="#bfb49c"/>']
    b.append(f'<rect x="26" y="40" width="250" height="150" fill="#fff6dd" stroke="{WOOD}" stroke-width="8"/><path d="M30 176 H272" stroke="#6d5a43" stroke-width="10"/>')
    b.append(''.join(f'<rect x="{x}" y="{171-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/>' for x, w, h, c in ((40, 24, 84, '#4d6b66'), (64, 20, 78, '#55753a'), (84, 22, 82, '#8a8d92'), (106, 24, 80, '#7a4a72'), (130, 22, 86, '#4a5a7a'), (212, 34, 96, '#a33a35'))))
    b.append(book(153, 171, 58, 94, GOLD)+'<circle cx="182" cy="124" r="62" fill="#ffd76a" opacity=".22"/>')
    b.append(f'<circle cx="372" cy="88" r="42" fill="{PAPER}" stroke="{WOOD}" stroke-width="6"/><path d="M372 88 L340 69.5 M372 88 L358 66" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="372" cy="88" r="3.4" fill="{INK}"/>')
    b.append(registrar(94, 404, 1.36, 1, 40)+person('alice', 208, 404, 1.3, -1, 44)+person('oliver', 308, 404, 1.36, -1, 24))
    b.append(folk(412, 402, 128, '#7a6a5a', '#8d8a86', 1.22, -1, 30, 'bald')+cat(478, 402, .9))
    b.append(f'<rect x="522" y="20" width="224" height="332" fill="#c9a877" stroke="{INK}" stroke-width="2"/>')
    for r in range(10): b.append(f'<path d="M526 {52+r*33} H742" stroke="{WOOD}" stroke-width="5"/>'+''.join(cup(546+c*36, 47+r*33, .92) for c in range(6)))
    save('4-gap.svg', 760, 420, b, 'On the shelf behind glass the new golden book stands in its gap. The registrar, Alice, Oliver and the sixth clerk look at it. The clock shows ten minutes to eleven. In a cupboard on the right stand sixty cups.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>']; ns = list(range(5025, 5041))
    bars(b, 26, 218, 17.5, 3.1, ns, True)
    b.append(line(20, 218-8.68*3.1, 312, 218-8.68*3.1, GOLD, 4)+text(352, 218-8.68*3.1+5, '8.7', 16, '#8a6412', 'end', 'font-weight="700"')+text(26+13.6*17.5, 106, '?', 44, RED, 'middle', 'font-weight="700"'))
    b.append(text(26+15.5*17.5, 239, 5040, 15, INK, 'middle', 'font-weight="700"'))
    save('play-still.svg', 360, 250, b, 'Bars for fifteen days, a golden line at 8.7, and a dashed bar with a question mark for day 5040.')


quiet()
circles()
longline()
gap()
still()
