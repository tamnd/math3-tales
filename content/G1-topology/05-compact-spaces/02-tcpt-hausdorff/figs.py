"""The pictures of G1 5.2: the lid that opens, the road through the two Noughts, the king and three pawns, the baker in the lid."""
from kit import *

CASE = '#7a4a2b'

def case(x, y, w, h, gap=0.0):
    """A closed suitcase from the front; (x, y) is the middle of its base. gap lifts the lid."""
    lid = h*.36; g = f'<rect x="{x-w/2}" y="{y-h+lid}" width="{w}" height="{h-lid}" rx="7" fill="{CASE}"/>'
    if gap: g += f'<rect x="{x-w/2+7}" y="{y-h+lid-gap-3}" width="{w-14}" height="{gap+6}" fill="#e9d9bd"/>'
    g += f'<rect x="{x-w/2}" y="{y-h-gap}" width="{w}" height="{lid-2}" rx="7" fill="{CASE}"/>'
    g += f'<path d="M{x-24} {y-h-gap} C{x-24} {y-h-gap-18} {x+24} {y-h-gap-18} {x+24} {y-h-gap}" fill="none" stroke="{CASE}" stroke-width="7"/>'
    for s in (-1, 1): g += f'<rect x="{x+s*w*.3-8}" y="{y-h+lid-gap-9}" width="16" height="15" rx="2" fill="{GOLD}"/>'
    return g

def chess(kind, x, y, s=1.0):
    """A black king or a white pawn; (x, y) is the middle of its base."""
    f, e = (INK, INK) if kind == 'king' else ('#fff', INK)
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" fill="{f}" stroke="{e}" stroke-width="1.8" stroke-linejoin="round">'
    if kind == 'king': return g+'<path d="M-11 0 L11 0 L8 -8 L6 -26 L10 -36 L-10 -36 L-6 -26 L-8 -8 Z"/><path d="M0 -36 L0 -50 M-6 -44 L6 -44" stroke-width="3.6" fill="none"/></g>'
    return g+'<path d="M-9 0 L9 0 L7 -6 L4 -18 L-4 -18 L-7 -6 Z"/><circle cx="0" cy="-22" r="6.5"/></g>'

def house(x, y, c, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-13" y="-20" width="26" height="20" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M-17 -19 L0 -35 L17 -19 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><rect x="-4" y="-12" width="8" height="12" fill="{WOOD}"/>'
            f'<rect x="6" y="-36" width="5" height="10" fill="{INK}"/></g>')

# 1. the lid does not care who stands on it
b = ['<rect y="262" width="760" height="58" fill="#efe6d0"/>']
for i in range(34):
    hh = 34+(i*37) % 17; b.append(f'<rect x="{8+22*i}" y="{58-hh}" width="17" height="{hh}" fill="{[BLUE, RED, GREEN, GOLD, "#7c3aed", WOOD][(i*5) % 6]}" opacity=".5"/>')
b.append(f'<rect y="58" width="760" height="6" fill="{WOOD}"/>')
b += [case(350, 300, 210, 92, 14), person('oliver', 388, 192, 1.02, -1, 35), person('alice', 312, 192, 1.02, 1, 30)]
for dx in (-128, 128):
    b += [arrow(350+dx, 262, 350+dx, 214, RED, 3, 12)]
b += [person('bernard', 600, 304, 1.15, -1, 6), person('abel', 116, 304, 1.12, 1), cat(690, 302, .8, INK, -1)]
save('1-lid.svg', 760, 320, b, 'Oliver and Alice stand on a suitcase whose lid lifts them up, while Professor Abel, Bernard and a black cat look on')

# 2. the road through the two Noughts
X = lambda t: 380+165*t
def road(y, lift, c=INK, w=4):
    e = 20
    return (f'<path d="M{X(-2.2)} {y} L{X(0)-e} {y} C{X(0)-8} {y} {X(0)-8} {y-lift} {X(0)} {y-lift} C{X(0)+8} {y-lift} {X(0)+8} {y} {X(0)+e} {y} L{X(2.2)} {y} '
            f'M{X(0)-e} {y} C{X(0)-8} {y} {X(0)-8} {y+lift} {X(0)} {y+lift} C{X(0)+8} {y+lift} {X(0)+8} {y} {X(0)+e} {y}" fill="none" stroke="{c}" stroke-width="{w}"/>')
y = 128; b = [f'<rect x="{X(-.5)}" y="{y-11}" width="{X(.5)-X(-.5)}" height="22" rx="11" fill="{RED}" opacity=".26"/>', f'<rect x="{X(-.28)}" y="{y-11}" width="{X(.28)-X(-.28)}" height="22" rx="11" fill="{BLUE}" opacity=".34"/>',
              f'<rect x="{X(1)-66}" y="{y-11}" width="132" height="22" rx="11" fill="{GREEN}" opacity=".34"/>', f'<rect x="{X(2)-66}" y="{y-11}" width="106" height="22" rx="11" fill="{GOLD}" opacity=".4"/>', road(y, 15)]
for n in (-2, -1, 1, 2): b += [f'<circle cx="{X(n)}" cy="{y}" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>', house(X(n), y-16, {1: GREEN, 2: GOLD}.get(n, SOFT), .95), text(X(n), y+30, str(n).replace('-', '−'), 15)]
b += [f'<circle cx="{X(0)}" cy="{y-15}" r="5.5" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>', f'<circle cx="{X(0)}" cy="{y+15}" r="5.5" fill="{BLUE}" stroke="{INK}" stroke-width="1.6"/>',
      house(X(0), y-26, RED, 1.15), house(X(0), y+66, BLUE, 1.15), text(X(0)-26, y-36, '0', 17, RED), text(X(0)-28, y+58, '0', 17, BLUE)]
save('2-noughts.svg', 760, 212, b, 'A road with one house at each of the milestones -2, -1, 1 and 2 and two houses at milestone 0; two gardens at 0 share the road, the gardens at 1 and 2 do not meet')

# 3. the king one tenth of the string away, and three pawns
K = lambda t: 134+54*t                                       # one step is the distance of the king from the knob
pawns = [(.9, GREEN), (4.5, GOLD), (10, BLUE)]; y = 150
b = [line(K(0), y, K(10), y, INK, 4)]
for i, (p, c) in enumerate(pawns):
    r = (p+1)/2; l, q = K(p-r), min(K(p+r), 740); yy = y+16+i*17
    b += [f'<rect x="{l:.1f}" y="{yy}" width="{q-l:.1f}" height="13" fill="{c}" opacity=".45"/>', line(l, y, l, yy+13, c, 1, 'stroke-dasharray="2 4"')]
    if q < 740: b.append(line(q, y, q, yy+13, c, 1, 'stroke-dasharray="2 4"'))
r = 1.9/2
b += [f'<rect x="{K(-1-r):.1f}" y="{y+16}" width="{2*r*54:.1f}" height="13" fill="{RED}" opacity=".45"/>', line(K(-1-r), y, K(-1+r), y, RED, 2, 'stroke-dasharray="1 6"')]
b += [f'<circle cx="{K(t)}" cy="{y}" r="6.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for t in (0, 10)]
b += [chess('king', K(-1), y-6, 1.25)] + [chess('pawn', K(p), y-(8 if p == 10 else 4), 1.25) for p, _ in pawns]
b += [text(K(0), y-14, '0', 15), text(K(10)+20, y-8, '1', 15)]
for i in range(5): b.append(chess('pawn', 560+24*i, 48, .75))
b.append(f'<rect x="544" y="49" width="128" height="8" fill="{WOOD}"/>')
save('3-king.svg', 760, 232, b, 'A black king stands left of a string with two knobs; three white pawns stand on the string, and their gardens cover it without touching the garden of the king; five pawns are left over')

# 4. the baker in the lid
def packed(x0, both):
    M = lambda t: x0+118*t
    top, y = 104, 146; g = [f'<rect x="{x0-160}" y="{top}" width="320" height="104" rx="9" fill="{CASE}"/>', f'<rect x="{x0-150}" y="{top+9}" width="300" height="86" rx="5" fill="#f4e8d0"/>']
    lift = 0 if both else 26
    g += [f'<rect x="{x0-160}" y="{top-30-lift}" width="320" height="28" rx="8" fill="{CASE}"/>']
    for s in (-1, 1): g.append(f'<rect x="{x0+s*104-9}" y="{top-14-lift}" width="18" height="{18 if both else 14}" rx="2" fill="{GOLD}"/>')
    up = 14 if both else 48; e = 26
    g += [line(M(-1), y, M(0)-e, y, INK, 4), line(M(0)+e, y, M(1), y, INK, 4), f'<path d="M{M(0)-e} {y} C{M(0)-10} {y} {M(0)-12} {y+16} {M(0)} {y+16} C{M(0)+12} {y+16} {M(0)+10} {y} {M(0)+e} {y}" fill="none" stroke="{INK}" stroke-width="4"/>',
          f'<path d="M{M(0)-e} {y} C{M(0)-10} {y} {M(0)-12} {y-up} {M(0)} {y-up} C{M(0)+12} {y-up} {M(0)+10} {y} {M(0)+e} {y}" fill="none" stroke="{INK if both else RED}" stroke-width="{4 if both else 2.5}" {"" if both else "stroke-dasharray=" + chr(34) + "3 5" + chr(34)}/>']
    if not both: g.append(f'<path d="M{M(-.42):.0f} {y} L{M(0)-e} {y} M{M(0)+e} {y} L{M(.42):.0f} {y}" stroke="{RED}" stroke-width="13" opacity=".35" fill="none"/>')
    g += [f'<circle cx="{M(t)}" cy="{y}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for t in (-1, 1)]
    g += [f'<circle cx="{M(0)}" cy="{y+16}" r="7" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>', f'<circle cx="{M(0)}" cy="{y-up}" r="7" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>',
          text(M(0), y+42, '0', 16, BLUE), text(M(0)+(17 if both else 20), y-up+(-2 if both else 5), '0', 16, RED), text(M(-1), y+26, '−1', 14), text(M(1), y+26, '1', 14)]
    return g
b = packed(190, False)+packed(570, True)+[arrow(360, 150, 398, 150, INK, 2.5, 11)]
save('4-caught.svg', 760, 232, b, 'Left: a suitcase with the road from -1 to 1 and one zero inside, while the other zero sits between lid and case. Right: both zeros are inside and the lid is shut')

# the still picture of the play: two pawns, and the piece on the right is bare
b = [line(K(0), 96, K(10), 96, INK, 4), line(K(7.25), 96, K(10), 96, RED, 9)]
for i, (p, _) in enumerate(pawns[:2]):
    r = (p+1)/2; b.append(f'<rect x="{K(p-r):.1f}" y="{112+i*16}" width="{2*r*54:.1f}" height="12" fill="{GREEN}" opacity=".45"/>')
b += [f'<rect x="{K(-1-.95):.1f}" y="112" width="{1.9*54:.1f}" height="12" fill="{RED}" opacity=".4"/>']
b += [f'<circle cx="{K(t)}" cy="96" r="6.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for t in (0, 10)]
b += [chess('king', K(-1), 91, 1.2)] + [chess('pawn', K(p), 92, 1.2) for p, _ in pawns[:2]] + [text(K(0), 84, '0', 15), text(K(10), 80, '1', 15)]
save('play-still.svg', 760, 156, b, 'A king beside a string and two pawns on it; the right end of the string is still bare')
