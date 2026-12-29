"""The pictures of A1 14.1: two cups, one flower as four numbers, a heap under a cat, and the lawn seen from the pump."""
import runpy
from math import hypot
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
IRIS, FIVE = S['IRIS'], S['FIVE']
GLASS, LAWN, LAWN2, BRICK, VIOLET, WATER = '#e4eee6', '#cfe0b8', '#c2d6a8', '#c98f6f', '#6a62b7', '#bcd3e6'


def margaret(x, y, s=1.0, look=1, arm=None):
    """The gardener: a green coat with pockets, grey hair, a straw hat and thick spectacles."""
    g = person(('clara', dict(coat='#4d7448', hair='#b9b4a8')), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += f'<circle cx="3.5" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="13" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="4" cy="-108" r="2.4" fill="{INK}"/><circle cx="13" cy="-108" r="2.4" fill="{INK}"/>'
    return g+'<rect x="-11" y="-52" width="10" height="11" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/><rect x="-12" y="-34" width="11" height="12" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/></g>'


def cup(x, y, c, rim, s=1.0):
    return f'<path d="M{x-13*s} {y-22*s} L{x-10*s} {y} L{x+10*s} {y} L{x+13*s} {y-22*s} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+12*s} {y-17*s} q{11*s} {2*s} {-2*s} {12*s}" fill="none" stroke="{INK}" stroke-width="2.2"/><path d="M{x-13*s} {y-20*s} L{x+13*s} {y-20*s}" stroke="{rim}" stroke-width="{3.4*s}"/>'


def pot(x, y, s=1.0):
    return f'<path d="M{x-12*s} {y-20*s} L{x-8*s} {y} L{x+8*s} {y} L{x+12*s} {y-20*s} Z" fill="#c8703f" stroke="{INK}" stroke-width="1.3"/><rect x="{x-14*s}" y="{y-25*s}" width="{28*s}" height="{6*s}" rx="1.5" fill="#d98352" stroke="{INK}" stroke-width="1.3"/>'


def tomato(x, top):
    g = line(x, 318, x, top, '#8a6a3a', 3)+f'<path d="M{x} 318 C{x-7} 270 {x+8} 220 {x} {top}" fill="none" stroke="{GREEN}" stroke-width="4"/>'
    for k, y in enumerate(range(int(top)+10, 300, 26)):
        d = 1 if k % 2 else -1
        g += f'<path d="M{x} {y} q{d*16} -12 {d*28} 3 q{-d*14} 10 {-d*28} -3" fill="{GREEN}"/>'
        if k % 2 == 0: g += f'<circle cx="{x+d*11}" cy="{y+15}" r="8" fill="#cf3f2b"/>'
    return g


def pump(x, y, s=1.0):
    """The wooden pump from the side, foot at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-9" y="-78" width="18" height="78" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><path d="M-12 -78 L0 -90 L12 -78 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M9 -52 L27 -52 L27 -44" fill="none" stroke="{INK}" stroke-width="6"/><path d="M-9 -64 L-30 -74 L-34 -34" fill="none" stroke="{WOOD}" stroke-width="5" stroke-linejoin="round"/>'+''.join(line(-5, t, 5, t, SOFT, 1.4) for t in (-40, -33, -26, -19))+'</g>'


def pump_top(x, y, r=9):
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M{x-r} {y-r} L{x+r} {y+r} M{x+r} {y-r} L{x-r} {y+r}" stroke="{WOOD}" stroke-width="2"/>'


def pebble(x, y, r=8, c='#8f8b80'):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r*.8:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


# ---- 1: the greenhouse
b = [f'<rect width="760" height="370" fill="{GLASS}"/>'] + [line(x, 0, x, 318, '#fff', 5) for x in range(40, 760, 97)] + [line(0, y, 760, y, '#fff', 5) for y in (40, 170)]
b += ['<rect y="318" width="760" height="52" fill="#cdb78f"/>', tomato(34, 92), tomato(96, 118), tomato(728, 86), tomato(676, 122)]
b += [f'<rect x="300" y="112" width="200" height="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', line(316, 120, 316, 136, WOOD, 5), line(484, 120, 484, 136, WOOD, 5), cup(452, 112, '#fff', BLUE, 1.35)]
b += [pot(332, 112), pot(366, 112), pot(400, 112)]
b += [f'<rect x="226" y="246" width="308" height="11" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', line(246, 257, 246, 344, WOOD, 9), line(514, 257, 514, 344, WOOD, 9)]
b += [cup(462, 246, '#8a5a35', '#6d4323'), f'<path d="M352 246 C338 222 352 208 374 208 C398 208 410 222 398 246 Z" fill="#7fa0b8" stroke="{INK}" stroke-width="1.5"/><path d="M400 228 L422 214" stroke="#7fa0b8" stroke-width="7"/><path d="M350 214 q-20 8 -2 24" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="375" cy="206" r="4" fill="{INK}"/>']
b += [person('abel', 160, 350, 1.12, 1, -30), person('oliver', 262, 354, 1.1, 1, 46), pot(300, 229, .9), person('alice', 622, 354, 1.1, -1, -20), margaret(556, 350, 1.12, -1, 24), cat(424, 350, 1.05)]
save('1-cups.svg', 760, 370, b, 'Breakfast in a greenhouse with tomatoes. Oliver drinks from a flower pot. On the shelf stands a clean white cup with a blue rim, and Margaret, in a green coat and a straw hat, points at the brown one')

# ---- 2: one flower
b = [f'<rect width="760" height="360" fill="{PAPER}"/>', f'<path d="M250 350 C246 300 252 262 250 214" fill="none" stroke="{GREEN}" stroke-width="9"/><path d="M244 350 C214 280 190 200 140 150 C196 184 238 260 252 350 Z" fill="{GREEN}" opacity=".85"/>']
b += [f'<path d="M250 206 C226 178 222 120 250 84 C278 120 274 178 250 206 Z" fill="#8f88d6" stroke="{INK}" stroke-width="1.6"/>', line(250, 96, 250, 200, '#d9d6f4', 2)]
for d in (-1, 1):
    b += [f'<path d="M250 206 C{250+d*50} 176 {250+d*128} 194 {250+d*132} 268 C{250+d*130} 300 {250+d*92} 306 {250+d*78} 270 C{250+d*66} 238 {250+d*40} 226 250 214 Z" fill="{VIOLET}" stroke="{INK}" stroke-width="1.6"/>',
          f'<path d="M{250+d*26} 210 C{250+d*64} 210 {250+d*92} 224 {250+d*104} 256" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>']
b += [f'<circle cx="250" cy="210" r="10" fill="{GREEN}" stroke="{INK}" stroke-width="1.4"/>']
b += [line(294, 84, 294, 206, BLUE, 2.2), line(288, 84, 300, 84, BLUE, 2.2), line(288, 206, 300, 206, BLUE, 2.2), line(227, 66, 273, 66, BLUE, 2.2), line(227, 60, 227, 72, BLUE, 2.2), line(273, 60, 273, 72, BLUE, 2.2)]
b += [f'<path d="M262 190 C318 158 402 186 402 262" fill="none" stroke="{RED}" stroke-width="2.2"/>', line(395, 262, 409, 262, RED, 2.2), line(326, 314, 386, 314, RED, 2.2), line(326, 308, 326, 320, RED, 2.2), line(386, 308, 386, 320, RED, 2.2)]
b += [f'<rect x="470" y="70" width="248" height="220" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>']+[line(486, y, 702, y, '#d8d2c2', 1.2) for y in range(118, 280, 40)]
for k, (v, c) in enumerate(((5.1, RED), (3.5, RED), (1.4, BLUE), (.2, BLUE))):
    y = 108+40*k
    b += [text(684, y, f'{v}', 24, c, 'end'), line(502, y-7, 502+(64 if k % 2 == 0 else 28), y-7, c, 3)] + ([line(502, y-13, 502, y-1, c, 2.4), line(502+(64 if k % 2 == 0 else 28), y-13, 502+(64 if k % 2 == 0 else 28), y-1, c, 2.4)])
    b += [f'<path d="M600 {y-15} q16 0 18 18" fill="none" stroke="{VIOLET}" stroke-width="8" stroke-linecap="round"/>' if k < 2 else f'<path d="M608 {y+4} q-10 -10 0 -24 q10 14 0 24" fill="#8f88d6" stroke="{INK}" stroke-width="1"/>']
save('2-flower.svg', 760, 360, b, 'An iris with one standing leaf and two hanging ones. Marks show the length and the width of a hanging leaf in red and of the standing one in blue. Beside it a page with four numbers: 5.1, 3.5, 1.4 and 0.2')

# ---- 3: one step for a centimetre
U, X, Y = 62, 70, 330
b = [f'<rect width="760" height="380" fill="{LAWN}"/>']+[f'<rect x="{x}" width="38" height="380" fill="{LAWN2}"/>' for x in range(0, 700, 76)]
b += [line(X+U*k, Y-7, X+U*k, Y+7, INK, 1.6) for k in range(1, 10)]+[line(X-7, Y-U*k, X+7, Y-U*k, INK, 1.6) for k in range(1, 5)]
b += [arrow(X, Y, X+U*9.9, Y, INK, 2, 11), arrow(X, Y, X, Y-U*4.9, INK, 2, 11), pump_top(X, Y, 12)]
b += [text(X+U*k, Y+26, f'{k}', 14) for k in range(1, 10)]+[text(X-20, Y-U*k+5, f'{k}', 14) for k in range(1, 5)]
mx, my = X+U*5.74, Y-U*3.16
b += [line(X, Y, mx, my, RED, 2, 'stroke-dasharray="7 6"'), f'<ellipse cx="{mx}" cy="{my+3}" rx="82" ry="46" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="5 5"/>']
b += [pebble(X+U*r[0], Y-U*r[1], 9) for r in FIVE]+[f'<g opacity=".82">{cat(mx+4, my+30, 1.25)}</g>']
b += [person('alice', 640, 236, 1.05, -1, 10)]
save('3-heap.svg', 760, 380, b, 'A lawn from above with a pump in one corner. Far from it five pebbles lie so close together that the cat sits on all of them. Alice stands beside it')

# ---- 4: from the pump
U, X, Y = 36, 390, 180
b = [f'<rect width="760" height="380" fill="{LAWN}"/>']+[f'<rect x="{x}" width="38" height="380" fill="{LAWN2}"/>' for x in range(0, 700, 76)]
b += [f'<rect x="716" y="0" width="20" height="380" fill="{BRICK}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="736" y="0" width="24" height="380" fill="{WATER}"/>']
b += [line(716, y, 736, y, '#a96f50', 1.2) for y in range(14, 380, 14)]
b += [line(20, Y, 704, Y, '#8fa676', 1.4), line(X, 16, X, 364, '#8fa676', 1.4)]
for k, r in zip((1, 2, 57, 105, 150), FIVE, strict=True):
    x, y = X+U*10*(r[0]-5.74), Y-U*10*(r[1]-3.16)
    L = hypot(x-X, y-Y); b += [arrow(X, Y, x-(x-X)*13/L, y-(y-Y)*13/L, BLUE, 2.6, 11), pebble(x, y, 10), text(x+(0 if k != 57 else 6), y+(-16 if y < Y else 27), f'{k}', 16)]
b += [pump_top(X, Y, 13), person('oliver', 348, 364, .95, 1, 20), person('alice', 436, 366, .95, -1, 24)]
b += [cat(210, 352, .85)]
save('4-pump.svg', 760, 380, b, 'The same lawn with the pump in the middle and a wall and the river at the right edge. Five arrows go from the pump to five pebbles: 1 and 2 to the left, 57 and 105 to the right, and 150 near the pump')

# ---- 5: four questions, a hundred and fifty answers
b = [f'<rect width="760" height="380" fill="{PAPER}"/>']
MEAN, NEAR = S['mean'](IRIS), (5.6, 2.9, 3.6, 1.3)
for j in range(4):
    y0, count = 84+88*j, {}
    b += [line(70, y0, 730, y0, INK, 1.6)]+[line(70+80*k, y0, 70+80*k, y0+7, INK, 1.4) for k in range(9)]
    for r in IRIS:
        k = count[r[j]] = count.get(r[j], 0)+1
        near = r == NEAR and k
        b.append(f'<circle cx="{70+80*r[j]:.0f}" cy="{y0-4-2.05*k:.1f}" r="2.6" fill="{VIOLET if j < 2 else "#8f88d6"}"/>')
        if near: b.append(f'<circle cx="{70+80*r[j]:.0f}" cy="{y0-4-2.05*k:.1f}" r="6.5" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    b += [line(70+80*MEAN[j], y0-66, 70+80*MEAN[j], y0+10, GOLD, 4)]
    b += [f'<path d="M26 {y0-34} q20 0 22 24" fill="none" stroke="{VIOLET}" stroke-width="10" stroke-linecap="round"/>' if j < 2 else f'<path d="M37 {y0-4} q-13 -14 0 -34 q13 20 0 34" fill="#8f88d6" stroke="{INK}" stroke-width="1"/>']
b += [text(70+80*k, 372, f'{k}', 13) for k in range(9)]
save('5-strips.svg', 760, 384, b, 'Four rulers from 0 to 8 centimetres, one for each question, with a dot for each of the 150 flowers. A gold mark shows the average on each ruler, and a red ring shows one flower that is near all four marks')

# ---- the play
b = [f'<rect width="460" height="270" fill="{LAWN}"/>']
P, sx, sy = (172, 170), 0, 0
for r in FIVE:
    x, y = 255+150*(r[0]-5.74), 128-150*(r[1]-3.16)
    sx += x-P[0]; sy += y-P[1]
    b += [arrow(*P, x, y, BLUE, 1.8, 8), pebble(x, y, 8)]
b += [arrow(*P, P[0]+sx/3, P[1]+sy/3, RED, 5, 15), pump_top(*P, 12)]
save('play-still.svg', 460, 270, b, 'A lawn with five pebbles and a pump that does not stand in the middle. Thin arrows go to the pebbles, and a thick red arrow shows all the pulls together')
