"""The pictures of A1 2.3: the poured scales, a step with a way back and one without, and the film of the form."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

WALL, FLOOR, DONE = '#efe2c8', '#a98a63', '#cfe0c0'


def scales(x, y, L=70, tilt=0, drop=150, c='#7d6a3a'):
    """A pair of hanging scales with its hook at (x, y). Returns the drawing and the middles of the two pans."""
    t = tilt*pi/180; ends = [(x-L*cos(t), y+30+L*sin(t)), (x+L*cos(t), y+30-L*sin(t))]
    b = [line(x, y-14, x, y+30, INK, 2.5), line(*ends[0], *ends[1], c, 7), f'<circle cx="{x}" cy="{y+30}" r="6" fill="{GOLD}" stroke="{INK}"/>']
    for ex, ey in ends:
        b += [line(ex, ey, ex-38, ey+drop, INK, 1.3), line(ex, ey, ex+38, ey+drop, INK, 1.3), f'<path d="M{ex-44:.1f} {ey+drop:.1f} H{ex+44:.1f} C{ex+34:.1f} {ey+drop+15:.1f} {ex-34:.1f} {ey+drop+15:.1f} {ex-44:.1f} {ey+drop:.1f} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>']
    return ''.join(b), [(ex, ey+drop) for ex, ey in ends]


def apple(x, y):
    return f'<path d="M{x-11} {y-10} C{x-13} {y-22} {x-3} {y-22} {x} {y-18} C{x+3} {y-22} {x+13} {y-22} {x+11} {y-10} C{x+9} {y+1} {x-9} {y+1} {x-11} {y-10} Z" fill="{RED}" stroke="{INK}"/>'+line(x, y-18, x+3, y-26, INK, 2)


def pear(x, y):
    return f'<path d="M{x-10} {y-9} C{x-10} {y-18} {x-4} {y-18} {x-4} {y-25} C{x-3} {y-31} {x+3} {y-31} {x+4} {y-25} C{x+4} {y-18} {x+10} {y-18} {x+10} {y-9} C{x+9} {y+1} {x-9} {y+1} {x-10} {y-9} Z" fill="#b7c36a" stroke="{INK}"/>'+line(x, y-29, x+3, y-36, INK, 2)


def stone(x, y):
    return f'<path d="M{x-18} {y} L{x-20} {y-16} L{x-10} {y-24} L{x+14} {y-22} L{x+20} {y-8} L{x+17} {y} Z" fill="#9aa3ad" stroke="{INK}" stroke-width="1.3"/>'


def brick(x, y):
    return f'<rect x="{x-17}" y="{y-26}" width="34" height="26" fill="#b5533a" stroke="{INK}" stroke-width="1.3"/>'+line(x-17, y-13, x+17, y-13, '#8d3d2a', 2)


# ---- 1: one pair of scales is poured into the other
b = [f'<rect width="760" height="400" fill="{WALL}"/>', *(line(0, y, 760, y, '#e4d4b4', 2) for y in range(80, 330, 50)), f'<rect y="330" width="760" height="70" fill="{FLOOR}"/>', *(line(0, y, 760, y, '#94764f', 1.5) for y in (352, 376)), f'<rect width="760" height="26" y="22" fill="{WOOD}" stroke="{INK}"/>']
for x, left, right in ((118, [apple, pear], [stone]), (342, [pear]*3, [brick]), (640, [apple, *[pear]*4], [stone, brick])):
    s, pans = scales(x, 60, 56, 0, 180); b.append(s)
    for (px, py), things in zip(pans, (left, right), strict=True):
        n = len(things); gap = 23 if n < 4 else 17.5
        if right == [stone, brick] and n == 2: gap = 38
        b += [f(px+(i-(n-1)/2)*gap, py) for i, f in enumerate(things)]
b += [text(230, 200, '+', 44), arrow(462, 180, 520, 180, GREEN, 6, 16)]
b += [person('abel', 494, 392, 1.02, 1, 60), person('alice', 238, 392, 1.0, 1, -40)]
save('1-scales.svg', 760, 400, b, 'Two level pairs of scales, one with an apple and a pear against a stone, one with three pears against a brick; on the right the same things together on one pair of scales, which is level too; the professor and Alice stand below')


# ---- 2: with a way back and without one
def note(x, y, nums, c, mark=()):
    g = f'<rect x="{x-6}" y="{y-6}" width="180" height="48" rx="6" fill="#fffdf4" stroke="{c}" stroke-width="3"/>'
    for i, v in enumerate(nums): g += (f'<rect x="{x+i*42}" y="{y}" width="40" height="36" fill="{DONE}"/>' if i in mark else '')+text(x+20+i*42+(2 if i == 3 else 0), y+25, str(v).replace('-', '−'), 20)
    return g+line(x+125, y-2, x+125, y+38, INK, 2)


b = [f'<rect width="640" height="430" fill="{PAPER}"/>', '<rect x="8" y="8" width="624" height="198" rx="14" fill="#eef3e6"/>', '<rect x="8" y="222" width="624" height="200" rx="14" fill="#f6e4dc"/>']
b += [note(40, 40, (1, 1, 1, 12), BLUE), note(40, 130, (2, 1, 1, 17), RED), note(430, 40, (1, 1, 1, 12), BLUE), note(430, 130, (1, 0, 0, 5), RED)]
b += [arrow(238, 92, 396, 92, GREEN, 6, 17), arrow(396, 138, 238, 138, GREEN, 6, 17), text(317, 78, '− 1 ×', 20, GREEN), text(317, 166, '+ 1 ×', 20, GREEN)]
b += [note(40, 254, (1, 1, 1, 12), BLUE), note(40, 346, (2, 1, 1, 17), RED), note(430, 254, (-1, 0, 0, -5), BLUE), note(430, 346, (1, 0, 0, 5), RED)]
b += [arrow(238, 296, 396, 296, RED, 6, 17), line(396, 356, 238, 356, SOFT, 6, 'stroke-dasharray="10 10"'), line(300, 339, 334, 373, RED, 6), line(334, 339, 300, 373, RED, 6)]
save('2-back.svg', 640, 430, b, 'Above: two rows of numbers become two others, the first row stays, and arrows go there and back. Below: both rows are changed at once, an arrow goes there, and the way back is crossed out')

# ---- 3: the film of the form
FRAMES = [([(1, 1, 1, 12), (2, 1, 1, 17), (1, 2, 3, 23)], set()), ([(1, 1, 1, 12), (0, 1, 1, 7), (0, 0, 1, 4)], {(1, 0), (2, 0), (2, 1), (0, 0), (1, 1), (2, 2)}),
          ([(1, 1, 1, 12), (0, 1, 0, 3), (0, 0, 1, 4)], {(1, 0), (2, 0), (2, 1), (0, 0), (1, 1), (2, 2), (1, 2)}), ([(1, 0, 0, 5), (0, 1, 0, 3), (0, 0, 1, 4)], {(i, j) for i in range(3) for j in range(3)})]
b = [f'<rect width="760" height="230" fill="{INK}"/>', *(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{PAPER}"/>' for x in range(14, 750, 30) for y in (12, 204))]
for f, (m, done) in enumerate(FRAMES):
    x0 = 14+f*186
    b.append(f'<rect x="{x0}" y="38" width="174" height="154" rx="4" fill="#fffdf4"/>')
    for i, r in enumerate(m):
        for j, v in enumerate(r):
            x, y = x0+8+j*39+(4 if j == 3 else 0), 50+i*44
            b += [f'<rect x="{x}" y="{y}" width="36" height="40" fill="{DONE if (i, j) in done else "#f1ead8"}" stroke="#b9b09c"/>', text(x+18, y+27, v, 20, GREEN if f == 3 and j == 3 else INK)]
    b.append(line(x0+126.5, 46, x0+126.5, 182, INK, 2))
save('3-film.svg', 760, 230, b, 'A strip of film with four frames; in each a table of three rows and four columns; more and more squares are green, until in the last frame there are ones on the diagonal and 5, 3, 4 on the right')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{PAPER}"/>']
for i, r in enumerate(((1, 1, 1, 12), (0, 1, 1, 7), (1, 2, 3, 23))):
    for j, v in enumerate(r):
        x, y = 90+j*58+(6 if j == 3 else 0), 18+i*52
        b += [f'<rect x="{x}" y="{y}" width="54" height="46" fill="{DONE if v == 0 else "#f1ead8"}" stroke="#b9b09c"/>', text(x+27, y+31, v, 23)]
b += [line(265, 12, 265, 174, INK, 2.5), f'<rect x="84" y="118" width="246" height="54" rx="6" fill="none" stroke="{RED}" stroke-width="4"/><rect x="84" y="14" width="246" height="54" rx="6" fill="none" stroke="{BLUE}" stroke-width="4"/>']
b += [f'<path d="M340 42 C376 60 376 120 344 142" fill="none" stroke="{GREEN}" stroke-width="4"/>', arrow(352, 137, 338, 146, GREEN, 4, 13)]
b += [f'<rect x="{x}" y="196" width="52" height="36" rx="8" fill="{c}" stroke="{INK}"/>'+text(x+26, 221, s, 19, k) for x, s, c, k in ((58, '−2', PAPER, INK), (122, '−1', INK, PAPER), (186, '½', PAPER, INK), (250, '2', PAPER, INK), (314, '0', PAPER, INK))]
b += [f'<path d="M190 274 C190 252 230 252 230 270" fill="none" stroke="{INK}" stroke-width="4"/>', arrow(193, 266, 189, 280, INK, 4, 13)]
save('play-still.svg', 420, 300, b, 'A table of three rows and four columns, one row framed in blue and one in red, an arrow from the blue row to the red one; below are buttons with numbers and an arrow that turns back')
