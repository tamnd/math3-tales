"""The pictures of A1 13.7: the telegraph in the hall, the garden in pieces, three lines, the small square, and the other side of the gate."""
import runpy
import struct
import zlib
from base64 import b64encode
from math import cos, radians, sin
from pathlib import Path

from kit import BLUE, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
PICTURE, PIECES, SQUARE = S['PICTURE'], S['PIECES'], S['SQUARE']
STONE, JOINT, WALL, BRASS, CLOAK = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#8d8c88'
EDGE = f'stroke="{INK}" stroke-width="1.6"'
THOMAS, WILLIAM = ('officer', dict(coat='#2f4f7f', hair='#a9764a')), ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def lantern(x, y):
    return f'<path d="M{x-7} {y+6} q7 -12 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="{x-9}" y="{y+6}" width="18" height="22" rx="3" fill="#ffd95e" stroke="{INK}" stroke-width="2"/><path d="M{x-11} {y+6} h22 M{x-11} {y+28} h22" stroke="{INK}" stroke-width="3"/>'


def lastgate(x, y, s=1.0):
    """The last gate, 330 high at s = 1, with two lines that meet at a square corner, a gap under the door, writing and a black number."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-128 0 V-210 A128 128 0 0 1 128 -210 V0 H104 V-210 A104 104 0 0 0 -104 -210 V0 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-104 -10 V-210 A104 104 0 0 1 104 -210 V-10 Z" fill="#cdbb8f" stroke="{INK}" stroke-width="1.6"/><rect x="-104" y="-10" width="208" height="10" fill="{INK}"/>'
    g += line(-104, -56, 94, -254, INK, 2.2)+line(104, -56, -94, -254, INK, 2.2)
    g += ''.join(f'<path d="M{116*cos(radians(a)):.1f} {-210-116*sin(radians(a)):.1f} l{7*sin(radians(a)):.1f} {7*cos(radians(a)):.1f}" stroke="{INK}" stroke-width="2.4"/>' for a in range(8, 176, 7))
    return g+'</g>'


def cloth(x, y, w, h, c, rot=0):
    """A cloth that hangs, with two stripes and two pegs."""
    g = f'<path d="M0 0 H{w} V{h} q{-w/8:.1f} -5 {-w/4:.1f} 0 t{-w/4:.1f} 0 t{-w/4:.1f} 0 t{-w/4:.1f} 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    g += f'<path d="M0 {h*.72:.1f} H{w} M0 {h*.82:.1f} H{w}" stroke="{BLUE}" stroke-width="{max(1.4, h*.03):.1f}" opacity=".6"/>'+''.join(rect(u-2.5, -7, 5, 14, WOOD, f'stroke="{INK}" stroke-width="1"') for u in (w*.15, w*.85))
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'


def hall(W, H, y):
    """The wall of the hall and its floor from y down."""
    b = [rect(0, 0, W, H, WALL), rect(0, y, W, H-y, STONE), line(0, y, W, y, SOFT, 1.6)]
    return b+[line(x, y, W/2+(x-W/2)*1.5, H, JOINT, 1.2) for x in range(-60, W+61, 80)]+[line(0, y+36, W, y+36, JOINT, 1.2)]


def sitting(x, y, s=1.0):
    """The keeper on the floor, with the lantern beside them."""
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="58" cy="-20" r="62" fill="#ffe9a8" opacity=".35"/>'
    g += f'<path d="M-13 -66 C-26 -44 -34 -16 -40 0 H46 C40 -22 26 -46 13 -66 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/><path d="M0 -62 C4 -40 6 -20 6 0" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    g += f'<circle cx="1" cy="-83" r="15.5" fill="{SKIN}"/><path d="M-9 -88 C-9 -74 -6 -64 0 -62 C6 -64 10 -74 10 -88 Z" fill="{SKIN}"/>'
    g += f'<path d="M0 -106 C-22 -106 -25 -82 -16 -62 C-14 -66 -13 -74 -12 -84 C-11 -92 -6 -96 1 -96 C8 -96 12 -92 13 -84 C14 -74 15 -66 17 -62 C26 -82 23 -106 0 -106 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<circle cx="-5" cy="-83" r="1.7" fill="{INK}"/><circle cx="6" cy="-83" r="1.7" fill="{INK}"/><path d="M-4 -73 h9" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return g+lantern(58, -28)+'</g>'


def photo(rows, x, y, w, h, extra=''):
    """A table of brightnesses from 0 to 255 as a picture of dots. The dots are stored without packing, so that each computer writes the same file."""
    raw = b''.join(b'\0'+bytes(int(max(0, min(255, round(v)))) for v in r) for r in rows)
    blocks = [raw[i:i+65535] for i in range(0, len(raw), 65535)]
    packed = b'\x78\x01'+b''.join(struct.pack('<BHH', i == len(blocks)-1, len(b), len(b) ^ 0xffff)+b for i, b in enumerate(blocks))+struct.pack('>I', zlib.adler32(raw))
    png = b'\x89PNG\r\n\x1a\n'
    for kind, data in ((b'IHDR', struct.pack('>IIBBBBB', len(rows[0]), len(rows), 8, 0, 0, 0, 0)), (b'IDAT', packed), (b'IEND', b'')):
        png += struct.pack('>I', len(data))+kind+data+struct.pack('>I', zlib.crc32(kind+data))
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" style="image-rendering:pixelated" href="data:image/png;base64,{b64encode(png).decode()}"/>'+rect(x, y, w, h, 'none', f'stroke="{INK}" stroke-width="1.6" {extra}')


def leaf(x, y, s, c):
    return f'<circle cx="{x}" cy="{y}" r="{s}" fill="{c}"/>'


def tiles(m, x, y, k):
    """A table of noughts and ones, light where there is a one."""
    g = ''.join(rect(x+k*j, y+k*i, k, k, '#f6efd6' if v else '#4a4952', f'stroke="{SOFT}" stroke-width=".8"') for i, r in enumerate(m) for j, v in enumerate(r))
    return g+rect(x, y, k*len(m[0]), k*len(m), 'none', EDGE)


def gardener(x, y, s=1.0):
    """The somebody of the photograph: a green coat, a straw hat, thick spectacles, and a can that runs out onto a shoe. Looks to the left."""
    g = person(('clara', dict(coat='#4d7448', hair='#b9b4a8')), x, y, s, -1, -12)+f'<g transform="translate({x} {y}) scale({-s} {s})">'
    g += f'<ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += ''.join(f'<circle cx="{u}" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="{u}" cy="-108" r="2.2" fill="{INK}"/>' for u in (3.5, 13))
    g += f'<g transform="translate(50 -46) rotate(24)"><path d="M-14 -13 V13 H12 V-13 Z" fill="#7fa0b8" stroke="{INK}" stroke-width="1.5"/><path d="M12 8 L32 -12" stroke="#7fa0b8" stroke-width="5"/><path d="M28 -16 L37 -8" stroke="{INK}" stroke-width="3"/><path d="M-12 -13 C-10 -30 10 -30 10 -13" fill="none" stroke="{INK}" stroke-width="2.6"/></g>'
    g += '<path d="M86 -46 C86 -26 64 -8 26 -3" fill="none" stroke="#5c9ab8" stroke-width="2.6" stroke-dasharray="6 4"/><ellipse cx="22" cy="0" rx="20" ry="4" fill="#5c9ab8" opacity=".6"/>'
    return g+'</g>'


if __name__ == '__main__':
    # ---- 1: the hall with the telegraph
    Wd, H = 760, 430
    b = hall(Wd, H, 330)+[lastgate(618, 338, .82)]
    for u, v, w, h, c in ((40, 40, 62, 74, '#f6efe0'), (318, 40, 54, 66, '#e9d3b4'), (392, 38, 60, 78, '#f6efe0')): b += [cloth(u, v, w, h, c)]
    b += [cloth(196, 40, 58, 70, '#cfdcec')]
    b += [line(0, 34, Wd, 34, '#c9cfe2', 11), line(0, 34, Wd, 34, '#0f1015', 7)]
    b += [rect(u-6, 24, 12, 20, BRASS, EDGE) for u in (180, 272)]
    b += [f'<path d="M180 44 C176 150 146 200 158 262" fill="none" stroke="{INK}" stroke-width="2.6"/><path d="M272 44 C276 150 214 210 176 262" fill="none" stroke="{INK}" stroke-width="2.6"/>']
    b += [line(276, 338, 296, 34, WOOD, 6), line(322, 338, 306, 34, WOOD, 6)]+[line(278+20*(338-v)/304, v, 321-15*(338-v)/304, v, WOOD, 5) for v in range(70, 330, 36)]
    b += [rect(344, 156, 146, 132, WOOD, EDGE), rect(354, 166, 126, 112, '#8f8f8d'), f'<path d="M374 150 L366 186 L404 206" fill="none" stroke="{BRASS}" stroke-width="4.5"/><path d="M498 196 L472 214 L444 238" fill="none" stroke="{BRASS}" stroke-width="4.5"/>']
    b += [line(404, 206, 411, 212, '#fcf9f0', 8), line(444, 238, 437, 245, '#26252c', 8)]
    b += [rect(330, 292, 176, 12, WOOD, EDGE), f'<path d="M506 298 L536 270" stroke="{WOOD}" stroke-width="7"/>']+[f'<circle cx="{u}" cy="318" r="17" fill="#e3c877" {EDGE}/><circle cx="{u}" cy="318" r="4" fill="{INK}"/>' for u in (366, 470)]
    b += [f'<path d="M38 398 L48 350 H102 L112 398 Z" fill="#c9a46a" {EDGE}/>', person(THOMAS, 76, 372, 1.24, 1, 20)]
    b += [rect(116, 278, 86, 10, WOOD, EDGE), line(126, 288, 126, 392, WOOD, 7), line(192, 288, 192, 392, WOOD, 7), rect(134, 268, 52, 10, '#8a5a35', EDGE), f'<path d="M140 256 H178 M160 268 V256" stroke="{BRASS}" stroke-width="5" stroke-linecap="round"/><circle cx="140" cy="256" r="5.5" fill="{INK}"/>']
    b += [person('oliver', 244, 404, 1.18, 1, -50), person(WILLIAM, 322, 408, 1.14, 1, -60), person('alice', 420, 406, 1.14, -1, -60), person('abel', 502, 408, 1.1, -1, -60), sitting(596, 412, 1.0)]
    b += [cat(716, 416, 1.0)]
    save('1-hall.svg', Wd, H, b, 'A hall with a large brass gate. A black cable with dusters runs along the ceiling. Two wires come down from it to a telegraph where a postman sits. A grey board with two arms stands on a handcart. The keeper sits before the gate, and Alice, Oliver, the professor, a builder and a cat wait')

    # ---- 2: one, two, three, five, ten and twenty pieces
    Wd, H = 760, 460
    b = [rect(0, 0, Wd, H, PAPER)]
    for i, k in enumerate((1, 2, 3, 5, 10, 20)):
        x, y = 14+248*(i % 3), 12+226*(i//3)
        b += [photo(S['built'](PIECES, k), x, y, 236, 177), text(x+118, y+206, str(k), 26, INK)]
    save('2-pieces.svg', Wd, H, b, 'Six grey pictures with the numbers 1, 2, 3, 5, 10 and 20. The first is only stripes. In the third there is a dark square in a light band, in the fourth a dark post in the middle, in the fifth a round arch with a small post beside it, in the sixth a garden with trees, a wall and a lawn')

    # ---- 3: a line that lies, one that stands and one that slants
    Wd, H, n = 760, 300, 8
    b = [rect(0, 0, Wd, H, PAPER)]
    for x, t, k in ((32, [[i == 3 for _ in range(n)] for i in range(n)], 1), (276, [[j == 3 for j in range(n)] for _ in range(n)], 1), (520, [[i == j for j in range(n)] for i in range(n)], 8)):
        b += [tiles(t, x, 22, 26), text(x+104, 274, str(k), 36, INK)]
    save('3-lines.svg', Wd, H, b, 'Three dark tables of eight by eight. In the first a row is light, in the second a column, in the third the line from corner to corner. Below are the numbers 1, 1 and 8')

    # ---- 4: the small square
    Wd, H = 760, 420
    r0, r1, c0, c1 = SQUARE
    b = [rect(0, 0, Wd, H, PAPER), photo(S['built'](PIECES, 20), 20, 116, 252, 189)]
    x, y, w, h = 20+252*c0/160, 116+189*r0/120, 252*(c1-c0)/160, 189*(r1-r0)/120
    b += [rect(x, y, w, h, 'none', f'stroke="{RED}" stroke-width="3"'), line(x+w, y, 352, 20, RED, 1.8, 'stroke-dasharray="7 5"'), line(x+w, y+h, 352, 400, RED, 1.8, 'stroke-dasharray="7 5"')]
    b += [photo([r[c0:c1] for r in PICTURE[r0:r1]], 352, 20, 380, 380), rect(352, 20, 380, 380, 'none', f'stroke="{RED}" stroke-width="3"')]
    save('4-square.svg', Wd, H, b, 'On the left the garden made of twenty pieces, with a red square round the arch and the small post beside it. On the right this square, large and sharp: an arch with two light lines that cross, and a person with a hat, a pale face and a watering can')

    # ---- 5: the garden
    Wd, H = 760, 430
    b = [rect(0, 0, Wd, H, '#cfe3ee')]+[leaf(x, y, s, c) for x, y, s, c in ((36, 70, 60, '#7f9f6a'), (112, 84, 44, '#6f9160'), (620, 66, 58, '#7f9f6a'), (712, 78, 66, '#6f9160'), (300, 92, 34, '#7f9f6a'))]
    b += [rect(0, 92, Wd, 178, '#d6b79a', EDGE), rect(0, 84, Wd, 14, '#b98c6e', EDGE)]
    b += [line(x+(28 if r % 2 else 0), 98+22*r, x+(28 if r % 2 else 0), 120+22*r, '#c3a083', 1.1) for r in range(8) for x in range(10, 760, 56) if not 196 < x < 424]+[line(0, 98+22*r, Wd, 98+22*r, '#c3a083', 1.1) for r in range(1, 8)]
    b += [rect(0, 270+20*i, Wd, 20, '#cfe0b8' if i % 2 else '#b4cc98') for i in range(8)]
    b += [f'<path d="M222 276 V186 A92 92 0 0 1 406 186 V276 Z" fill="{BRASS}" {EDGE}/><path d="M238 276 V186 A76 76 0 0 1 390 186 V276 Z" fill="#26252c" {EDGE}/>']
    b += [f'<path d="M238 276 L160 292 V148 C172 118 206 104 238 118 Z" fill="#cdbb8f" {EDGE}/>', line(164, 284, 234, 132, INK, 2), line(166, 142, 236, 272, INK, 2)]
    b += ['<circle cx="352" cy="190" r="44" fill="#ffe9a8" opacity=".28"/><circle cx="352" cy="190" r="22" fill="#ffe9a8" opacity=".5"/>', lantern(352, 176)]
    b += [f'<g transform="translate(616 330) scale(-1.3 1.3)"><rect x="-9" y="-78" width="18" height="78" fill="#fffdf7" {EDGE}/><path d="M-12 -78 L0 -90 L12 -78 Z" fill="{WOOD}" {EDGE}/><path d="M-9 -52 L-27 -52 L-27 -44" fill="none" stroke="{INK}" stroke-width="6"/><path d="M9 -66 L38 -10" fill="none" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/></g>']
    b += [gardener(470, 330, 1.2)]
    b += [person('oliver', 254, 366, 1.2, 1, -60), person('alice', 332, 372, 1.18, 1, -60), person('abel', 176, 380, 1.18, 1, -60), cat(404, 366, 1.0)]
    b = ['<g transform="translate(760 0) scale(-1 1)">', *b, '</g>']                 # as in the photograph: the pump on the left, the arch on the right
    save('5-garden.svg', Wd, H, b, 'A lawn with broad stripes, a brick wall and in the wall an open arch, dark inside, with one lantern. Alice, Oliver and the professor stand on the grass. Beside the arch stands a person in a straw hat with a watering can that runs out onto a shoe. A cat sits there. On the left is a wooden pump with a slanting handle')

    # ---- the play
    b = [rect(0, 0, 460, 330, PAPER), photo(S['built'](PIECES, 5), 14, 14, 432, 250)]
    b += [line(40, 296, 420, 296, SOFT, 5), f'<circle cx="136" cy="296" r="11" fill="{BRASS}" {EDGE}/>']
    save('play-still.svg', 460, 330, b, 'A grey picture made of five pieces: broad stripes, a light band with a dark square and a dark post in the middle. Below it is a slider')
