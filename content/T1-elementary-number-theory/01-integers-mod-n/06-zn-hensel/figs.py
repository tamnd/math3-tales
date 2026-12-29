"""The pictures of T1 1.6. The live places of the search and the wheels are computed as in sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WALL, FLOOR, IRON = '#efe6d2', '#b9a88a', '#6d6a62'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
P = 7


def right(x, k):
    """Is x, counted by sevens with k wheels, a number whose square leaves 2?"""
    return (x*x-2) % P**k == 0


def belt(x, y, s=1.0):
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def wheel(x, y, w, h, n, c=INK, near=True):
    """A brass wheel from the front; the numbers above and below are half hidden."""
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.16:.1f}" fill="{GOLD}" stroke="{INK}" stroke-width="{max(1.6, w*.04):.1f}"/>'
    if near:
        b += text(x+w/2, y+h*.2, (n+1) % P, w*.3, '#9a7a2a')+text(x+w/2, y+h*.93, (n-1) % P, w*.3, '#9a7a2a')
        b += line(x+3, y+h*.26, x+w-3, y+h*.26, '#8a6a20', 1.4)+line(x+3, y+h*.76, x+w-3, y+h*.76, '#8a6a20', 1.4)
    return b+text(x+w/2, y+h*.51+w*.22, n, w*.64, c, 'middle', 'font-weight="700"')


# ---- 1: the search as a tree
COL = [BLUE, RED]
b, step, r = [], 34, 13.5
rows = [54, 146, 238, 330]
paths = [[3, 1, 2, 6], [4, 5, 4, 0]]
for k, path in enumerate(paths):
    x0 = 188+k*344
    for lv in range(4):
        px = 360 if lv == 0 else x0+(path[lv-1]-3)*step if lv > 1 else None
        low = sum(path[i]*7**i for i in range(lv))
        if lv == 0: continue
        px = 360+(path[0]-3)*46 if lv == 1 else px
        for t in range(7):
            ok, x = right(low+t*7**lv, lv+1), x0+(t-3)*step
            assert ok == (t == path[lv])
            b.append(line(px, rows[lv-1]+15, x, rows[lv]-r, COL[k] if ok else '#d5cfbf', 3.4 if ok else 1.2))
for t in range(7):
    ok, x = right(t, 1), 360+(t-3)*46
    b += [f'<circle cx="{x}" cy="{rows[0]}" r="16" fill="{"#d5e6d3" if ok else PAPER}" stroke="{COL[t-3] if ok else SOFT}" stroke-width="{3 if ok else 1.4}"/>', text(x, rows[0]+7, t, 20, INK if ok else '#a49c8a', 'middle', 'font-weight="700"' if ok else '')]
for k, path in enumerate(paths):
    for lv in range(1, 4):
        for t in range(7):
            ok, x = t == path[lv], 188+k*344+(t-3)*step
            b += [f'<circle cx="{x}" cy="{rows[lv]}" r="{r}" fill="{"#d5e6d3" if ok else PAPER}" stroke="{COL[k] if ok else SOFT}" stroke-width="{3 if ok else 1.4}"/>', text(x, rows[lv]+6, t, 17, INK if ok else '#a49c8a', 'middle', 'font-weight="700"' if ok else '')]
b += [text(26, y+7, n, 19, '#6b675e') for y, n in zip(rows, (7, 49, 343, 2401), strict=True)]
save('1-tree.svg', 720, 366, b, 'Four rows of small circles, for 7, 49, 343 and 2401 chairs; in the first row 3 and 4 are right; below each of them hang seven places in each row, and only one of them is right: 1, 2, 6 below the 3, and 5, 4, 0 below the 4')

# ---- 2: the four wheels and what they are worth
b = [f'<rect x="14" y="14" width="652" height="176" rx="12" fill="{IRON}" stroke="{INK}" stroke-width="2.4"/>']
for i, (n, m) in enumerate(((6, 343), (2, 49), (1, 7), (3, 1))):
    x = 48+i*160
    b += [wheel(x, 30, 104, 144, n), text(x+52, 232, f'{n} × {m}', 24, BLUE, 'middle', 'font-weight="700"'), text(x+52, 266, n*m, 24)]
    if i: b.append(text(x-28, 266, '+', 24, '#6b675e'))
b += [line(48, 282, 632, 282, INK, 1.8), text(340, 318, 2166, 32, RED, 'middle', 'font-weight="700"')]
save('2-wheels.svg', 680, 334, b, 'Four brass wheels with 6, 2, 1 and 3; below them 6 times 343, 2 times 49, 1 times 7 and 3 times 1, which make 2058, 98, 7 and 3, and together 2166')


# ---- the chest open: the seal in the drawer
def seal(x, y, s=1.0):
    from math import cos, pi, sin
    g = f'<circle cx="{x}" cy="{y}" r="{54*s}" fill="#8f959a" stroke="{INK}" stroke-width="{2.6*s}"/><circle cx="{x}" cy="{y}" r="{48*s}" fill="#b9c0c4" stroke="{INK}" stroke-width="{1.2*s}"/>'
    g += ''.join(f'<circle cx="{x+40*s*sin(i*pi/6):.1f}" cy="{y-40*s*cos(i*pi/6):.1f}" r="{3.6*s}" fill="{INK}"/>' for i in range(12))
    g += f'<path d="M{x-19*s} {y+7*s} C{x-14*s} {y-2*s} {x-15*s} {y-26*s} {x} {y-26*s} S{x+14*s} {y-2*s} {x+19*s} {y+7*s} Z" fill="{GOLD}" stroke="{INK}" stroke-width="{1.8*s}"/><circle cx="{x}" cy="{y+11*s}" r="{4.4*s}" fill="{INK}"/>'
    return g+f'<rect x="{x-22*s}" y="{y+18*s}" width="{44*s}" height="{12*s}" fill="{PAPER}" stroke="{INK}" stroke-width="{1.2*s}"/>'


b = [f'<rect width="760" height="430" fill="{WALL}"/>', f'<rect y="364" width="760" height="66" fill="{FLOOR}"/>', line(0, 364, 760, 364, '#8d7f66', 2)]
b += [f'<rect x="30" y="36" width="126" height="112" rx="4" fill="#cfe4ee" stroke="{WOOD}" stroke-width="8"/>', line(93, 36, 93, 148, WOOD, 5), '<path d="M36 144 C60 110 96 122 118 106 S146 104 152 100 V144 Z" fill="#a9c48a"/>']
b += [person(KARR, 330, 398, 1.62, 1, 34), belt(330, 398, 1.62)]
b += [f'<rect x="190" y="314" width="280" height="92" rx="6" fill="#7a5636" stroke="{INK}" stroke-width="2.6"/>', f'<rect x="182" y="302" width="296" height="22" rx="6" fill="#8f6642" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<rect x="252" y="334" width="156" height="60" rx="6" fill="{IRON}" stroke="{INK}" stroke-width="1.8"/>', *(wheel(259+i*36.5, 340, 32, 48, n, RED if n == 0 else INK, False) for i, n in enumerate((0, 4, 5, 4)))]
b += [f'<path d="M470 360 h76 v34 h-76 Z" fill="#8f6642" stroke="{INK}" stroke-width="2.2"/><path d="M470 360 l10 -12 h76 l-10 12 Z" fill="#5b4028" stroke="{INK}" stroke-width="1.8"/><path d="M546 360 l10 -12 v34 l-10 12 Z" fill="#7a5636" stroke="{INK}" stroke-width="1.8"/>', f'<ellipse cx="512" cy="352" rx="24" ry="8" fill="#8f959a" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M190 366 h-60 v28 h60 Z" fill="#8f6642" stroke="{INK}" stroke-width="2.2"/>', f'<rect x="140" y="356" width="42" height="11" rx="4" fill="#b83a2e" stroke="{INK}" stroke-width="1.6"/>']
b += [seal(650, 104, 1.6)]
b += [person('oliver', 678, 420, 1.12, -1, 6), person('alice', 604, 420, 1.1, -1, -24), cat(74, 412, .95)]
save('3-seal.svg', 760, 430, b, 'Karrdom has stood up behind the chest; the wheels show 0, 4, 5 and 4; on the left a drawer with red wax is open, on the right a drawer with the iron seal; Alice and Oliver stand beside it; above, the seal is drawn large, with a bell, twelve dots and an empty line')

# ---- the still picture of the play
b = [f'<rect x="6" y="6" width="348" height="222" rx="10" fill="#7a5636" stroke="{INK}" stroke-width="2"/>', f'<rect x="22" y="20" width="316" height="112" rx="8" fill="{IRON}" stroke="{INK}"/>']
b += [wheel(34+i*75, 28, 66, 96, n) for i, n in enumerate((0, 0, 1, 3))]
b += [f'<rect x="{34+i*75}" y="150" width="66" height="44" rx="6" fill="{"#d5e6d3" if i > 1 else PAPER}" stroke="{GREEN if i > 1 else INK}" stroke-width="{3 if i > 1 else 1.6}"/>'+text(67+i*75, 182, n, 28, INK, 'middle', 'font-weight="700"') for i, n in enumerate((0, 2, 0, 2))]
b += [arrow(67+i*75, 132, 67+i*75, 146, PAPER, 2, 7) for i in range(4)]
save('play-still.svg', 360, 234, b, 'Four brass wheels that show 0, 0, 1 and 3; below them four boxes with 0, 2, 0 and 2, of which the last two are green')
assert ''.join(str(100//7**i % 7) for i in (3, 2, 1, 0)) == '0202'
