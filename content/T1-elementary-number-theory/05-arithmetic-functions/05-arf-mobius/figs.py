"""The pictures of T1 5.5: the clerk with his new pillow, the six boxes of page 12, the sixteen cords, and the bottle of ink."""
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


def table(x, y, w, h=34):
    """A table from the side; (x, y) is the middle of its top."""
    return f'<path d="M{x-w/2+14} {y+6} V{y+h} M{x+w/2-14} {y+6} V{y+h}" stroke="#8a6a45" stroke-width="7"/><rect x="{x-w/2}" y="{y}" width="{w}" height="9" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'


def book(x, y, w, h, c, s=''):
    """A closed book that stands, with a sign on its back."""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'+line(x+3, y-h+8, x+w-3, y-h+8, GOLD, 2)+line(x+3, y-8, x+w-3, y-8, GOLD, 2)+(text(x+w/2, y-h/2+6, s, 17, PAPER, 'middle', 'font-weight="700"') if s else '')


def sign(x, y, s, r=17):
    """A round coin with plus, minus or nothing."""
    c = {1: GREEN, -1: RED, 0: '#b9b2a4'}[s]
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{c}" stroke-width="3.4"/>'
    if s: g += f'<path d="M{x-r*.5} {y} H{x+r*.5}'+(f' M{x} {y-r*.5} V{y+r*.5}' if s > 0 else '')+f'" stroke="{c}" stroke-width="4.2" stroke-linecap="round"/>'
    return g


def pillow():
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="350" width="760" height="70" fill="{STONE}"/>']
    for i, (n, s) in enumerate(((5038, -1), (2519, 1), (458, 1), (229, -1), (22, 1), (11, -1), (2, -1), (1, 1))):
        x = 288+(i % 4)*122; y = 38+(i//4)*64
        b.append(tag(x, y, n, 1.05, 23)+sign(x+56, y, s, 15))
    b.append(counter(140, 260, 6, 210, 158, '<g transform="rotate(30 104 292)">'+folk(104, 292, 88, '#7a6a5a', '#8d8a86', 1.55, 1, -20, 'bust bald sleep')+'</g>'))
    b.append(cat(196, 259, 1.35)+f'<rect x="34" y="269" width="212" height="82" fill="#a08765" stroke="{INK}" stroke-width="1.4"/>')
    b.append(folk(322, 402, 160, '#4a5a7a', '#3b3a36', 1.12, -1, 30, 'short')+tag(326, 302, 5038, .72))
    b.append(person('alice', 474, 404, 1.3, -1, 40)+f'<g transform="translate(424 292)"><path d="M0 0 L-32 -7 V32 L0 40 L32 32 V-7 Z" fill="{PAPER}" stroke="#77746c" stroke-width="5" stroke-linejoin="round"/><path d="M0 0 V40" stroke="{INK}" stroke-width="1.2"/><path d="M-23 12 H-9 M-16 5 V19 M9 12 H23" stroke="{INK}" stroke-width="3.2"/></g>')
    b.append(person('oliver', 606, 404, 1.36, -1, 30)+person('abel', 704, 404, 1.25, -1))
    save('1-pillow.svg', 760, 420, b, 'At counter 6 a clerk sleeps beside a cat. Alice holds a grey book with plus and minus. Above them hang the tags 5038, 2519, 458, 229, 22, 11, 2 and 1, four with a plus and four with a minus.')


def boxes():
    ds = (1, 2, 3, 4, 6, 12); x0, u = 214, 86
    b = [f'<rect width="760" height="430" fill="{WALL}"/>']
    for i, d in enumerate(ds): b.append(text(x0+i*u+34, 34, d, 25, INK, 'middle', 'font-weight="700"'))
    for r, (p, s) in enumerate(((12, 1), (6, -1), (4, -1), (2, 1))):
        y = 52+r*70
        b.append(sign(46, y+27, s, 19)+f'<path d="M80 {y+3} L122 {y-3} L164 {y+3} V{y+51} L122 {y+57} L80 {y+51} Z" fill="{PAPER}" stroke="#a33a35" stroke-width="4" stroke-linejoin="round"/>'+text(122, y+37, 2**p, 25, INK, 'middle', 'font-weight="700"'))
        for i, d in enumerate(ds):
            on = p % d == 0; c = GREEN if s > 0 else RED
            b.append(f'<rect x="{x0+i*u}" y="{y}" width="68" height="54" rx="7" fill="{("#d5e6cd" if s > 0 else "#f3cdb9") if on else "#efe8d8"}" stroke="{c if on else SOFT}" stroke-width="{2.6 if on else 1.2}"/>')
            if on: b.append(f'<path d="M{x0+i*u+24} {y+27} h20'+(' m-10 -10 v20' if s > 0 else '')+f'" stroke="{c}" stroke-width="4.4" stroke-linecap="round"/>')
    b.append(f'<path d="M24 336 H736" stroke="{INK}" stroke-width="2.6"/>'+text(122, 392, 4020, 32, INK, 'middle', 'font-weight="700"'))
    for i, d in enumerate(ds):
        last = d == 12
        b.append(f'<rect x="{x0+i*u}" y="352" width="68" height="60" rx="7" fill="{"#fff3cf" if last else PAPER}" stroke="{GOLD if last else SOFT}" stroke-width="{5 if last else 1.6}"/>'+text(x0+i*u+34, 392, 1 if last else 0, 30, INK if last else SOFT, 'middle', 'font-weight="700"'))
    save('2-boxes.svg', 760, 430, b, 'Four pages of the red book, 4096 with plus, 64 with minus, 16 with minus and 4 with plus. In the columns 1, 2, 3, 4 and 6 the signs cancel out, and only column 12 keeps 1. The result is 4020.')


def cords():
    b = [f'<rect width="760" height="410" fill="{WALL}"/><rect x="22" y="20" width="474" height="290" rx="12" fill="#c9a877" stroke="{INK}" stroke-width="2"/><rect x="34" y="32" width="450" height="266" rx="7" fill="#efe3c8"/>']
    words = [''.join('bg'[(k >> j) & 1] for j in (3, 2, 1, 0)) for k in range(16)]
    odd = [w for w in words if w[:2] == w[2:]]
    good = sorted((w for w in words if w not in odd), key=lambda w: (w.count('b'), w in ('bbgg', 'bggb', 'ggbb', 'gbbg')))
    for i, w in enumerate(good): b.append(beads(74+(i//4)*146, 68+(i % 4)*64, w, 13, 28))
    b.append(f'<rect x="528" y="20" width="212" height="290" rx="12" fill="#d9d2c3" stroke="{SOFT}" stroke-width="2" stroke-dasharray="8 6"/>')
    for i, w in enumerate(odd): b.append(f'<g opacity=".8">{beads(592, 68+i*64, w, 13, 28)}</g>')
    b.append(text(259, 360, 12, 40, INK, 'middle', 'font-weight="700"')+text(634, 360, 4, 40, '#8d8571', 'middle', 'font-weight="700"'))
    b.append(cat(446, 402, 1.05)+person('alice', 540, 404, .82, 1, 60))
    save('3-cords.svg', 760, 410, b, 'Sixteen cords with four beads in blue and gold. Twelve lie on the tray. Four lie apart, because they are a shorter cord repeated.')


def ink():
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="352" width="760" height="68" fill="{STONE}"/>']
    b.append(f'<rect x="28" y="40" width="210" height="150" fill="#fff6dd" stroke="{WOOD}" stroke-width="8"/><path d="M32 176 H234" stroke="#6d5a43" stroke-width="10"/>')
    b.append(''.join(f'<rect x="{x}" y="{171-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/>' for x, w, h, c in ((42, 24, 84, '#4d6b66'), (66, 20, 78, '#55753a'), (92, 22, 82, '#4a5a7a'), (114, 24, 80, '#7a4a72'), (196, 30, 96, '#a33a35'))))
    b.append(f'<rect x="146" y="82" width="42" height="88" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>'+text(167, 137, '?', 34, RED, 'middle', 'font-weight="700"'))
    b.append(shutter(656, 192, 116, 150)+shutter(496, 192, 116, 150))
    b.append(table(372, 262, 380, 90)+registrar(206, 404, 1.36, 1, 44))
    b.append(f'<path d="M300 258 L322 206 H430 L416 258 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(366, 245, 4020, 28, INK, 'middle', 'font-weight="700"'))
    b.append(f'<path d="M476 262 V230 Q476 222 486 220 V204 H512 V220 Q522 222 522 230 V262 Z" fill="#27344f" stroke="{INK}" stroke-width="2"/><rect x="482" y="192" width="34" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><rect x="480" y="234" width="38" height="20" fill="{PAPER}"/>'+text(499, 250, 500, 16, INK, 'middle', 'font-weight="700"'))
    b.append(person('alice', 610, 404, 1.3, -1, 44)+person('oliver', 704, 404, 1.36, -1, -20)+cat(420, 404, 1.0))
    save('4-ink.svg', 760, 420, b, 'The registrar stands at a table with a form that says 4020 and a bottle of ink that says 500. Behind glass is an empty place on the shelf. The shutters are closed.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>']
    for r, (p, s) in enumerate(((6, 1), (3, -1), (2, -1), (1, 1))):
        y = 16+r*44
        b.append(sign(34, y+17, s, 14)+text(80, y+26, p, 25, INK, 'middle', 'font-weight="700"'))
        for i, d in enumerate((1, 2, 3, 6)):
            on = p % d == 0
            b.append(f'<rect x="{120+i*56}" y="{y}" width="44" height="34" rx="5" fill="{("#d5e6cd" if s > 0 else "#f3cdb9") if on else "#efe8d8"}" stroke="{(GREEN if s > 0 else RED) if on else SOFT}" stroke-width="{2.2 if on else 1}"/>')
    for i in range(4): b.append(f'<rect x="{120+i*56}" y="200" width="44" height="36" rx="5" fill="{"#fff3cf" if i == 3 else PAPER}" stroke="{GOLD if i == 3 else SOFT}" stroke-width="{4 if i == 3 else 1.4}"/>'+text(142+i*56, 226, int(i == 3), 22, INK if i == 3 else SOFT, 'middle', 'font-weight="700"'))
    save('play-still.svg', 360, 250, b, 'The pages 6, 3, 2 and 1 with the signs plus, minus, minus and plus. Below, only the last of four boxes shows 1.')


pillow(); boxes(); cords(); ink(); still()
