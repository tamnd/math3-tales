"""The pictures of T1 5.2: the two tables for 5,036, the boards of 360, the sum for 12 as a rectangle, and the lamp at the window for odd numbers."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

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


def table(x, y, w, h=34):
    """A table from the side; (x, y) is the middle of its top."""
    return f'<path d="M{x-w/2+14} {y+6} V{y+h} M{x+w/2-14} {y+6} V{y+h}" stroke="#8a6a45" stroke-width="7"/><rect x="{x-w/2}" y="{y}" width="{w}" height="9" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'


def grid(x, y, rows, cols, w=84, h=44, red=(), size=24):
    """The table of the products: the divisors of one part on the left, those of the other on top."""
    b = ''
    for j, q in enumerate(cols): b += text(x+w*(j+.5), y-12, q, size, BLUE, 'middle', 'font-weight="700"')
    for i, p in enumerate(rows):
        b += text(x-16, y+h*(i+.5)+size*.35, p, size, RED, 'end', 'font-weight="700"')
        for j, q in enumerate(cols):
            twin = p*q in red
            b += f'<rect x="{x+w*j}" y="{y+h*i}" width="{w}" height="{h}" fill="{"#f0b9a4" if twin else PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x+w*(j+.5), y+h*(i+.5)+size*.35, p*q, size, INK, 'middle', 'font-weight="700"')
    return b


def tables():
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="398" width="760" height="32" fill="#c9b48f"/>']
    b.append(grid(68, 60, [1, 2], [1, 2, 1259, 2518], 78, 46, (2, 2518), 22)+grid(512, 60, [1, 2, 4], [1, 1259], 90, 46, (), 22))
    b.append(line(420, 30, 420, 390, SOFT, 3))
    b.append(folk(130, 410, 88, '#4d7c5a', '#8a5a2b', 1, 1, 45, 'short')+folk(268, 410, 176, '#4a4a55', '#3b3a36', 1, -1, -40, 'glass'))
    b.append(tag(66, 366, 2, 1.1, 24)+tag(344, 330, 2518, 1.1, 24))
    b.append(folk(560, 410, 104, '#7a4a72', '#2f2320', 1, 1, -50, 'skirt plait')+folk(664, 410, 138, '#2f6f8f', '#d9b25a', 1, -1, 20, 'beard'))
    b.append(tag(502, 350, 4, 1.1, 24)+tag(716, 262, 1259, 1.1, 24)+cat(420, 414, .8))
    save('1-tables.svg', 760, 430, b, 'On the left the products of the divisors of 2 and 2518, with 2 and 2518 twice. On the right the products of the divisors of 4 and 1259, each once.')


def boards():
    b = [f'<rect width="760" height="330" fill="{WALL}"/>']
    for k, x in ((1, 66), (5, 428)):
        b.append(f'<rect x="{x-58}" y="24" width="354" height="250" rx="14" fill="#a33a35" stroke="{INK}" stroke-width="2.4"/>')
        for i in range(3):
            for j in range(4):
                u, v = x+j*78, 78+i*72
                if j < 3: b.append(line(u+32, v, u+46, v, '#e8c9a0', 3))
                if i < 2: b.append(line(u, v+24, u, v+48, '#e8c9a0', 3))
                b.append(f'<ellipse cx="{u}" cy="{v}" rx="33" ry="23" fill="#f0d78f" stroke="{INK}" stroke-width="1.5"/>'+text(u, v+9, k*2**j*3**i, 26, INK, 'middle', 'font-weight="700"'))
    b.append(text(183, 312, '4 · 3 = 12', 28, INK, 'middle', 'font-weight="700"')+text(545, 312, '4 · 3 · 2 = 24', 28, INK, 'middle', 'font-weight="700"'))
    save('2-boards.svg', 760, 330, b, 'The 24 divisors of 360 on two boards of three rows and four columns. The second board is five times the first one.')


def total():
    u, x0, y0 = 72, 130, 40
    b = [f'<rect width="760" height="400" fill="{WALL}"/>']
    xs, ys = [(1, 0), (2, 1), (4, 3)], [(1, 0), (3, 1)]
    col = {1: '#f3dcae', 2: '#d7e6d2', 4: '#cfe0ee', 3: '#ecd0c8', 6: '#e4d5ea', 12: '#f0d78f'}
    for a, i in xs:
        for c, j in ys:
            b.append(f'<rect x="{x0+i*u}" y="{y0+j*u}" width="{a*u}" height="{c*u}" fill="{col[a*c]}" stroke="{INK}" stroke-width="2.4"/>')
            b.append(''.join(line(x0+(i+k)*u, y0+j*u, x0+(i+k)*u, y0+(j+c)*u, '#b9ae97', .9) for k in range(1, a))+''.join(line(x0+i*u, y0+(j+k)*u, x0+(i+a)*u, y0+(j+k)*u, '#b9ae97', .9) for k in range(1, c)))
            b.append(f'<circle cx="{x0+(i+a/2)*u}" cy="{y0+(j+c/2)*u}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'+text(x0+(i+a/2)*u, y0+(j+c/2)*u+10, a*c, 28, INK, 'middle', 'font-weight="700"'))
        b.append(text(x0+(i+a/2)*u, y0-12, a, 26, BLUE, 'middle', 'font-weight="700"'))
    for c, j in ys: b.append(text(x0-26, y0+(j+c/2)*u+9, c, 26, RED, 'middle', 'font-weight="700"'))
    b.append(text(x0+3.5*u, 372, '7 · 4 = 28', 32, INK, 'middle', 'font-weight="700"')+cat(696, 372, 1.0, INK, -1))
    save('3-sum.svg', 760, 400, b, 'A rectangle 7 wide and 4 high, cut into pieces of 1, 2, 4, 3, 6 and 12 squares. Together they are 28.')


def window():
    b = ['<rect width="760" height="400" fill="#4a4653"/><rect y="330" width="760" height="70" fill="#5c5348"/><path d="M0 330 H760" stroke="#6d5a43" stroke-width="6"/>']
    b.append(f'<circle cx="440" cy="176" r="210" fill="{GOLD}" opacity=".16"/><circle cx="440" cy="176" r="140" fill="{GOLD}" opacity=".2"/>')
    b.append('<rect x="70" y="80" width="180" height="180" fill="#6f6a5e" stroke="#6d5a43" stroke-width="10"/>'+''.join(line(76, 92+i*13, 244, 92+i*13, '#57534a', 2) for i in range(13)))
    b.append('<clipPath id="win"><rect x="350" y="80" width="180" height="180"/></clipPath><rect x="350" y="80" width="180" height="180" fill="#fff0c2" stroke="#b08a5b" stroke-width="10"/>')
    b.append('<g clip-path="url(#win)">'+folk(460, 300, 128, '#8f4331', '#c9c2b4', 1.5, 1, -20, 'bust bun')+'</g>')
    b.append(f'<g transform="translate(388 258)"><path d="M-14 0 H14 L9 -12 H-9 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><path d="M-10 -12 C-18 -34 -8 -40 -7 -52 H7 C8 -40 18 -34 10 -12 Z" fill="#fff7dc" stroke="{INK}" stroke-width="1.2"/><path d="M0 -16 C-9 -26 0 -32 0 -42 C6 -32 9 -26 0 -16 Z" fill="{GOLD}"/></g>')
    b.append(f'<rect x="60" y="260" width="200" height="12" fill="{WOOD}"/><rect x="340" y="260" width="200" height="12" fill="{WOOD}"/>')
    for x, t in ((160, '2 4 6'), (440, '1 3 5')): b.append(f'<rect x="{x-60}" y="26" width="120" height="38" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x, 53, t, 25, INK, 'middle', 'font-weight="700"'))
    b.append(person('oliver', 664, 388, 1.25, -1, -30)+tag(652, 304, 361, .95, 20)+person('alice', 584, 390, 1.15, -1, 35)+cat(300, 384, .95))
    save('4-window.svg', 760, 400, b, 'Evening in the hall. The window for even numbers is shut. In the window for odd numbers a lamp burns, and a woman looks at Oliver with the tag 361.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>', grid(94, 62, [1, 2, 4], [1, 3], 96, 50, (), 26), text(190, 240, '12', 26, INK, 'middle', 'font-weight="700"')]
    save('play-still.svg', 360, 250, b, 'The table for 12, cut into 4 and 3. Each divisor of 12 comes once.')


tables(); boards(); total(); window(); still()
