"""Pictures of T1 5.6: the staircase of sugar in the hall of the office."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, arrow, cat, person, save, text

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


def table(x, y, w, h=34):
    """A table from the side; (x, y) is the middle of its top."""
    return f'<path d="M{x-w/2+14} {y+6} V{y+h} M{x+w/2-14} {y+6} V{y+h}" stroke="#8a6a45" stroke-width="7"/><rect x="{x-w/2}" y="{y}" width="{w}" height="9" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'


TILE = ('#cdb992', '#b9a277')


def tiles(x0, y0, u, n, m=None):
    """The floor of the hall: n columns and m rows of tiles."""
    m = m or n
    g = f'<rect x="{x0}" y="{y0}" width="{n*u}" height="{m*u}" fill="{TILE[0]}"/>'
    g += f'<path d="{"".join(f"M{x0+i*u} {y0+j*u}h{u}v{u}h-{u}z" for j in range(m) for i in range(j % 2, n, 2))}" fill="{TILE[1]}"/>'
    return g+f'<rect x="{x0}" y="{y0}" width="{n*u}" height="{m*u}" fill="none" stroke="{INK}" stroke-width="1.6"/>'


def lump(x, y, u, c='#fffdf6', w=1.1):
    return f'<rect x="{x+u*.14:.1f}" y="{y+u*.14:.1f}" width="{u*.72:.1f}" height="{u*.72:.1f}" rx="{u*.12:.1f}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'


def knock():
    u = 11.4; b = [f'<rect width="760" height="440" fill="{WALL}"/>', tiles(30, 48, u, 30), tiles(398, 48, u, 30)]
    for d in range(1, 31):
        for k in range(1, 30//d+1):
            b.append(lump(30+(d*k-1)*u, 48+(d-1)*u, u))
            if (d, k) != (4, 7): b.append(lump(398+(k-1)*u, 48+(d-1)*u, u))
    for i in (1, 10, 20, 30):
        for x0 in (30, 398): b.append(text(x0+(i-.5)*u, 40, i, 16, INK, 'middle', 'font-weight="700"'))
    for i in (1, 2, 3, 4, 5, 10, 15, 20, 30): b.append(text(24, 48+(i-.5)*u+4.5, i, 12.5, INK, 'end', 'font-weight="700"'))
    b.append(arrow(375, 219, 394, 219, RED, 3))
    save('1-knock.svg', 760, 440, b, 'Two square floors of 30 by 30 tiles. On the left row 1 has a lump of sugar on every tile, row 2 on every second tile, row 3 on every third. On the right the lumps of each row are pushed to the left and make a staircase.')


def mirror():
    u = 12.4; x0, y0 = 196, 30
    b = [f'<rect width="760" height="430" fill="{WALL}"/>', tiles(x0, y0, u, 30)]
    for d in range(1, 31):
        for k in range(1, 30//d+1):
            if (d, k) != (4, 7): b.append(lump(x0+(k-1)*u, y0+(d-1)*u, u, '#ffd76a' if (d, k) == (7, 4) else '#fffdf6'))
    b.append(f'<path d="M{x0} {y0} L{x0+13*u} {y0+13*u}" stroke="{RED}" stroke-width="2.6" stroke-dasharray="8 6"/>')
    b.append(f'<rect x="{x0+6*u-1}" y="{y0+3*u-1}" width="{u+2}" height="{u+2}" rx="2" fill="none" stroke="{RED}" stroke-width="3"/>')
    b.append(f'<path d="M{x0+4.4*u} {y0+6*u-2} L{x0+6*u-2} {y0+4.4*u}" stroke="{RED}" stroke-width="2"/>')
    b.append(person('oliver', 96, 402, 1.5, 1, 24)+person('alice', 664, 330, 1.36, -1, -20))
    b.append(table(660, 330, 170, 62)+cat(630, 404, 1.0, look=1)+lump(684, 384, 20, w=1.5))
    save('2-mirror.svg', 760, 430, b, 'The staircase of sugar with a dashed fold from the corner. In row 7 the fourth lump is gold. Its partner, the seventh in row 4, is an empty tile. Oliver stands at the left, Alice stands on a bench at the right, and under it sits Euclid beside a lump of sugar.')


def corner():
    u = 12.4; x0, y0 = 72, 42
    b = [f'<rect width="760" height="436" fill="{WALL}"/>', tiles(x0, y0, u, 30)]
    for d in range(1, 31):
        for k in range(1, 30//d+1):
            b.append(lump(x0+(k-1)*u, y0+(d-1)*u, u, '#9cc493' if d < 6 and k < 6 else '#9db9d9' if d < 6 else '#ffd76a'))
    b.append(f'<rect x="{x0}" y="{y0}" width="{5*u}" height="{5*u}" fill="none" stroke="{RED}" stroke-width="3.4"/>')
    for i, v in enumerate((30, 15, 10, 7, 6)): b.append(text(x0-8, y0+(i+.5)*u+4.5, v, 13, BLUE, 'end', 'font-weight="700"'))
    for i, (c, s, v) in enumerate((('#9db9d9', '', 68), ('#ffd76a', '+', 68), ('#9cc493', '−', 25))):
        y = 104+i*70
        b.append(text(528, y+13, s, 34, INK, 'middle', 'font-weight="700"')+lump(560, y-24, 48, c, 2)+text(700, y+13, v, 38, INK, 'end', 'font-weight="700"'))
    b.append(f'<path d="M508 288 H716" stroke="{INK}" stroke-width="2.8"/>'+text(700, 340, 111, 44, INK, 'end', 'font-weight="700"'))
    save('3-corner.svg', 760, 436, b, 'The staircase for 30. The first five rows are blue, the first five columns gold, and the square of five by five in the corner is green. Beside it stands 68 plus 68 minus 25 is 111.')


def signed():
    b = ['<rect width="760" height="420" fill="#d8ccb2"/>', tiles(0, 340, 20, 38, 4)]
    b.append(f'<circle cx="250" cy="120" r="150" fill="#fff3cf" opacity=".75"/><path d="M250 0 V74" stroke="{INK}" stroke-width="2.4"/><path d="M216 104 Q250 50 284 104 Z" fill="#55705f" stroke="{INK}" stroke-width="1.6"/><circle cx="250" cy="108" r="11" fill="#ffd76a" stroke="{INK}" stroke-width="1.2"/>')
    b.append(f'<circle cx="430" cy="82" r="42" fill="{PAPER}" stroke="{WOOD}" stroke-width="6"/><path d="M430 82 L411 102 M430 82 L413 49" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="430" cy="82" r="3.4" fill="{INK}"/>')
    b.append(table(250, 254, 250, 96)+registrar(112, 404, 1.36, 1, 42))
    b.append(f'<path d="M184 250 L200 206 H282 L272 250 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(233, 236, 482, 25, INK, 'middle', 'font-weight="700"'))
    b.append(f'<path d="M318 254 V222 Q318 214 328 212 V196 H354 V212 Q364 214 364 222 V254 Z" fill="#27344f" stroke="{INK}" stroke-width="2"/><rect x="324" y="184" width="34" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><rect x="322" y="226" width="38" height="20" fill="{PAPER}"/>'+text(341, 242, 500, 16, INK, 'middle', 'font-weight="700"'))
    b.append(person('alice', 440, 400, 1.3, -1, 20)+person('oliver', 526, 404, 1.36, -1, -20))
    b.append(folk(664, 408, 78, '#5d8a8a', '#8a5a2b', 1.5, -1, -24, 'skirt plait'))
    b.append(f'<path d="M578 372 Q580 404 604 404 Q628 404 630 372 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'+''.join(lump(x, y, 15) for x, y in ((582, 358), (596, 354), (610, 358), (590, 346), (603, 343))))
    b.append(''.join(lump(x, y, 15) for x, y in ((714, 384), (736, 394), (552, 398))))
    save('4-signed.svg', 760, 420, b, 'The clock shows five to eight. On the table lie a sheet with 482 and a bottle of ink with 500. The registrar, Alice and Oliver stand around it, and the tea girl collects lumps of sugar in a bowl.')


def still():
    u = 11; x0, y0 = 26, 16
    b = [f'<rect width="360" height="250" fill="{WALL}"/>', tiles(x0, y0, u, 20)]
    for d in range(1, 21):
        for k in range(1, 20//d+1): b.append(lump(x0+(k-1)*u, y0+(d-1)*u, u, '#9cc493' if d < 5 and k < 5 else '#9db9d9' if d < 5 else '#ffd76a', .8))
    b.append(f'<rect x="{x0}" y="{y0}" width="{4*u}" height="{4*u}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    for i, t in enumerate(('41', '+ 41', '− 16')): b.append(text(338, 76+i*34, t, 23, INK, 'end', 'font-weight="700"'))
    b.append(f'<path d="M268 156 H342" stroke="{INK}" stroke-width="2"/>'+text(338, 190, 66, 28, INK, 'end', 'font-weight="700"'))
    save('play-still.svg', 360, 250, b, 'A staircase of sugar for 20 doors. Four rows and four columns are coloured, the square in the corner is marked, and beside it stands 41 plus 41 minus 16 is 66.')


knock()
mirror()
corner()
signed()
still()
