"""The pictures of T1 5.1: the hall with seven counters, the waistcoat of 360, the backs of three tags, and the steps in the evening."""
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


def counter(x, y, k, w=92, h=92, who='', shut=False):
    """A counter window with its number above; (x, y) is the middle of its sill."""
    cid = f'c{x:.0f}{y:.0f}'
    g = f'<clipPath id="{cid}"><rect x="{x-w/2+4}" y="{y-h}" width="{w-8}" height="{h}"/></clipPath><rect x="{x-w/2}" y="{y-h-4}" width="{w}" height="{h+4}" fill="{"#b9b2a4" if shut else "#fff6dd"}" stroke="{WOOD}" stroke-width="7"/>'
    g += f'<g clip-path="url(#{cid})">{who}</g>'
    if shut: g += f'<rect x="{x-w/2+4}" y="{y-h}" width="{w-8}" height="{h*.62}" fill="#8f8a7c"/>'+''.join(line(x-w/2+4, y-h+i*9, x+w/2-4, y-h+i*9, '#6f6a5e', 1.2) for i in range(1, 7))
    g += f'<rect x="{x-w/2-7}" y="{y}" width="{w+14}" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y-h-20}" r="15" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'
    return g+text(x, y-h-13, k, 20, INK, 'middle', 'font-weight="700"')


def beads(x, y, word, r=6, gap=15):
    """A cord with beads of two colours, one for each letter of the word."""
    g = line(x-10, y, x+gap*(len(word)-1)+10, y, WOOD, 2.4)
    return g+''.join(f'<circle cx="{x+i*gap}" cy="{y}" r="{r}" fill="{BLUE if c == "b" else GOLD}" stroke="{INK}" stroke-width="1.2"/>' for i, c in enumerate(word))


def shutter(x, y, w=80, h=110):
    """A closed pair of shutters; (x, y) is the middle of the sill."""
    g = f'<rect x="{x-w/2-5}" y="{y-h-5}" width="{w+10}" height="{h+8}" fill="{STONE}" stroke="{INK}" stroke-width="1.2"/>'
    for a in (x-w/2, x+1): g += f'<rect x="{a}" y="{y-h}" width="{w/2-1}" height="{h}" fill="#55705f" stroke="{INK}" stroke-width="1.4"/>'+''.join(line(a+5, y-h+10+i*10, a+w/2-6, y-h+10+i*10, '#3f5548', 2.2) for i in range(int((h-10)//10)))
    return g


def hall():
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="330" width="760" height="100" fill="#c9b48f"/><path d="M0 330 H760" stroke="{WOOD}" stroke-width="6"/>']
    who = [('#7b5a46', '#3b2f28', 'bust short'), ('#4d6b66', '#a8492e', 'bust bun'), ('#7a4a72', '#d9b25a', 'bust bun glass'), ('#55753a', '#26211f', 'bust bun'), ('#4a5a7a', '#8a5a2b', 'bust glass'), ('#7a6a5a', '#8d8a86', 'bust bald sleep')]
    for i in range(6):
        c, h, st = who[i]
        b.append(counter(66+i*105, 226, i+1, who=folk(66+i*105, 246, 112, c, h, .9, 1 if i < 3 else -1, -75, st)))
    b.append(counter(696, 226, 7, shut=True)+beads(676, 217, 'gbgb', 4.4, 11))
    b.append(f'<rect x="250" y="16" width="260" height="60" rx="6" fill="#3e4a44" stroke="{WOOD}" stroke-width="6"/>'+text(380, 59, '5035', 36, PAPER, 'middle', 'font-weight="700"'))
    b.append(old360(420, 392, 1.12, -1, 30)+tag(484, 296, 360, 1.0, 22)+line(462, 304, 440, 312, INK, 1.3))
    b.append(folk(76, 392, 108, '#8a5a6a', '#b9b2a4', 1.05, -1, -40, 'skirt bun')+f'<rect x="98" y="360" width="44" height="32" rx="5" fill="#7a4a2b" stroke="{INK}" stroke-width="1.4"/><path d="M110 360 v-8 h20 v8" fill="none" stroke="#7a4a2b" stroke-width="4"/>')
    b.append(registrar(196, 396, 1.05, 1, 10)+person('alice', 560, 398, 1.05, -1, -40)+person('oliver', 624, 398, 1.05, -1, 30)+person('abel', 706, 400, 1.02, -1)+cat(318, 398, .8))
    save('1-hall.svg', 760, 430, b, 'The hall with seven counters. All look at the old man with the tag 360. The seventh counter is shut.')


def waistcoat(x, y, small, large, one=None, s=1.0, size=22):
    """The buttons in pairs: the small ones on the left, the large ones on the right."""
    n = len(small); H = 30*s; h = (n+(1 if one else 0))*H+26*s
    b = f'<path d="M{x-112*s} {y} L{x-34*s} {y-30*s} L{x} {y+4*s} L{x+34*s} {y-30*s} L{x+112*s} {y} L{x+118*s} {y+h} L{x} {y+h+24*s} L{x-118*s} {y+h} Z" fill="#a33a35" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    for i, (p, q) in enumerate(zip(small, large, strict=True)):
        v = y+30*s+i*H
        b += line(x-46*s, v, x+46*s, v, '#e8c9a0', 2.6*s)
        for u, k in ((x-62*s, p), (x+62*s, q)): b += f'<ellipse cx="{u}" cy="{v}" rx="{25*s}" ry="{13*s}" fill="#f0d78f" stroke="{INK}" stroke-width="1.3"/>'+text(u, v+size*.35*s, k, size*s, INK, 'middle', 'font-weight="700"')
    if one:
        v = y+34*s+n*H
        b += f'<ellipse cx="{x}" cy="{v}" rx="{25*s}" ry="{14*s}" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'+text(x, v+size*.35*s, one, size*s, INK, 'middle', 'font-weight="700"')
    return b


def buttons():
    d = [k for k in range(1, 361) if 360 % k == 0]
    b = [f'<rect width="760" height="470" fill="{WALL}"/>', waistcoat(230, 46, d[:12], d[12:][::-1]), waistcoat(560, 150, [1], [361], 19)]
    b.append(tag(230, 452, 360, 1.0, 22)+tag(560, 290, 361, 1.0, 22)+cat(690, 452, .9, INK, -1)+text(560, 340, '19 · 19 = 361', 24, INK, 'middle', 'font-weight="700"'))
    save('2-waistcoat.svg', 760, 470, b, 'The waistcoat of 360 has twelve pairs of buttons. The waistcoat of 361 has one pair and one button in the middle.')


def tags():
    b = ['<rect width="760" height="330" fill="#c9b48f"/>', ''.join(line(0, v, 760, v, '#b59f78', 1.4) for v in (80, 165, 250))]
    for i, (n, q) in enumerate(((360, [2, 2, 2, 3, 3, 5]), (12, [2, 2, 3]), (361, [19, 19]))):
        v = 62+i*102
        b.append(f'<g transform="rotate({(-1.5, 1, -.8)[i]} 330 {v})"><rect x="150" y="{v-40}" width="470" height="80" rx="16" fill="#e3e0d8" stroke="{INK}" stroke-width="2.4"/><circle cx="176" cy="{v}" r="9" fill="#c9b48f" stroke="{INK}" stroke-width="2"/>')
        for j, p in enumerate(q):
            u = 232+j*70
            b.append(f'<circle cx="{u}" cy="{v}" r="26" fill="{ {2: "#cfe0ee", 3: "#f3dcae", 5: "#d7e6d2"}.get(p, "#ecd0c8")}" stroke="{INK}" stroke-width="1.6"/>'+text(u, v+10, p, 30, INK, 'middle', 'font-weight="700"')+(text(u+35, v+8, '·', 30, INK, 'middle', 'font-weight="700"') if j < len(q)-1 else ''))
        b.append('</g>'+text(80, v+12, n, 36, INK, 'middle', 'font-weight="700"'))
    b.append(cat(694, 318, 1.15, INK, -1))
    save('3-tags.svg', 760, 330, b, 'The backs of three tags: 360 is 2 times 2 times 2 times 3 times 3 times 5, 12 is 2 times 2 times 3, and 361 is 19 times 19.')


def steps():
    b = ['<rect width="760" height="430" fill="#e9c9a0"/><rect width="760" height="150" fill="#d8a98a" opacity=".5"/>', f'<path d="M380 330 C480 210 640 200 760 240 V430 H380 Z" fill="{HILL2}"/><path d="M560 330 C620 260 700 262 760 280 V430 H560 Z" fill="{HILL}"/>']
    b.append(f'<path d="M598 214 V176 H628 V210" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/><path d="M592 178 L613 156 L634 178 Z" fill="#8f4331" stroke="{INK}" stroke-width="1.2"/><circle cx="613" cy="192" r="6" fill="{GOLD}" stroke="{INK}"/>')
    b.append(''.join(f'<path d="M{613-20-i*15} {178-i*7} q{-9-i*4} {16+i*7} 0 {32+i*14}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>' for i in range(3)))
    b.append(f'<rect x="0" y="40" width="420" height="330" fill="{WALL}" stroke="{INK}" stroke-width="1.6"/><path d="M-10 44 L20 8 H410 L436 44 Z" fill="#8f4331" stroke="{INK}" stroke-width="1.6"/>'+shutter(80, 210)+shutter(366, 334, 84, 130)+f'<rect x="174" y="150" width="86" height="190" fill="#7a5638" stroke="{INK}" stroke-width="2"/><circle cx="246" cy="250" r="5" fill="{GOLD}"/>')
    b.append(f'<path d="M150 340 H284 V356 H300 V372 H316 V430 H118 V372 H134 V356 H150 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/><rect y="388" width="760" height="42" fill="#c9b48f"/>')
    b.append(person('alice', 352, 394, 1.0, 1, 40)+person('oliver', 176, 372, .95, 1, -20)+person('abel', 238, 374, .95, 1, -30)+cat(288, 390, .75))
    b.append(person(('edmund', {'coat': '#8a7a55', 'hair': '#cfcac0'}), 480, 402, 1.0, -1, 20)+''.join(f'<rect x="{520+i*44}" y="{372-(i % 2)*0}" width="38" height="30" rx="4" fill="{c}" stroke="{INK}" stroke-width="1.3"/><path d="M{531+i*44} 372 v-6 h16 v6" fill="none" stroke="{INK}" stroke-width="2.4"/>' for i, c in enumerate(('#7a4a2b', '#6b5b8c', '#4d6b66', '#a33a35'))))
    b.append(f'<g transform="rotate(-6 434 330)"><rect x="410" y="300" width="42" height="50" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><rect x="410" y="300" width="42" height="12" fill="{RED}"/>'+text(431, 340, '1', 24, INK, 'middle', 'font-weight="700"')+'</g>')
    b.append(folk(728, 404, 108, '#8a5a6a', '#b9b2a4', .95, 1, -40, 'skirt bun'))
    save('4-steps.svg', 760, 430, b, 'Evening on the steps of the office. Alice has her ear on a closed shutter. A bell rings on another hill. Edmund sells calendars.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>', waistcoat(180, 34, [1, 2, 3], [12, 6, 4], None, 1.15), tag(180, 214, 12, 1.1, 22)]
    save('play-still.svg', 360, 250, b, 'A waistcoat with six buttons: 1 and 12, 2 and 6, 3 and 4.')


hall(); buttons(); tags(); steps(); still()
