"""The pictures of T1 1.3. A pull turns the drum by 14 notches of 35, as in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WALL, STONE, BREAD = '#efe6d2', '#c9c0b0', '#9a7147'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
N, PULL, SHIFT = 35, 14, 6


def belt(x, y, s=1.0):
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def window(x, y, r, notch, c=INK):
    """A round window in the wall; behind it one notch of the drum."""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BREAD}" stroke="#7d766a" stroke-width="{r*.24:.1f}"/><rect x="{x-r*.62:.1f}" y="{y+r*.42:.1f}" width="{r*1.24:.1f}" height="{r*.2:.1f}" rx="2" fill="#4a3018"/>'
    return g+text(x, y+r*.26, notch, r*.86, c, 'middle', 'font-weight="700"')


def broom(x, y, a):
    return f'<g transform="rotate({a} {x} {y})">{line(x, y, x, y-118, WOOD, 5)}<path d="M{x-6} {y-18} h12 l7 34 h-26 Z" fill="#d9b25a" stroke="{INK}" stroke-width="1.3"/></g>'


# ---- 1: the passage, the window, the rope and the card
b = [f'<rect width="760" height="400" fill="{WALL}"/>', *(line(0, y, 760, y, '#dfd3ba', 1.4) for y in range(60, 350, 54)), *(line(x+(27 if j % 2 else 0), 6+j*54, x+(27 if j % 2 else 0), 60+j*54, '#dfd3ba', 1.4) for j in range(6) for x in range(40, 760, 108))]
b += ['<rect y="360" width="760" height="40" fill="#b9a88a"/>', line(0, 360, 760, 360, '#8d7f66', 2)]
b += [f'<ellipse cx="462" cy="6" rx="15" ry="7" fill="{INK}"/>', '<path d="M462 4 C464 90 458 150 462 236" fill="none" stroke="#7a5a3a" stroke-width="5"/>', line(462, 206, 462, 252, RED, 10)]
b += [window(322, 304, 38, 0)]
b += [f'<g transform="rotate(-1 640 130)"><rect x="560" y="40" width="172" height="168" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']
for i in range(N):
    x, y = 570+(i % 7)*22, 54+(i//7)*29
    b += [f'<rect x="{x}" y="{y}" width="20" height="24" fill="none" stroke="#a49c8a" stroke-width="1.1"/>', text(x+10, y+16, i, 11, '#8b8472')]
b += ['</g>', f'<circle cx="646" cy="38" r="4" fill="{RED}"/>']
b += [person(KARR, 212, 392, 1.06, 1, 2), belt(212, 392, 1.06)]
b += [person('oliver', 520, 394, 1.08, -1, 60), person('alice', 412, 394, 1.08, -1, 40), cat(70, 392, .9)]
b += [f'<rect x="126" y="368" width="40" height="24" rx="3" fill="#a9b3b8" stroke="{INK}" stroke-width="1.5"/><ellipse cx="146" cy="368" rx="20" ry="6" fill="#f3e6b8" stroke="{INK}" stroke-width="1.5"/>']
save('1-window.svg', 760, 400, b, 'A stone passage; Karrdom points to a small round window in the wall with the number 0; a rope hangs down from the ceiling, and Oliver and Alice stand beside it; on the wall a card has 35 empty boxes, 0 to 34; a tin of grease and the cat are on the floor')

# ---- 2: the drum from the side
CX, CY, R = 330, 236, 176
P = [(CX+R*sin(2*pi*i/N), CY-R*cos(2*pi*i/N)) for i in range(N)]
seen = [PULL*k % N for k in range(5)]
b = [f'<circle cx="{CX}" cy="{CY}" r="{R+30}" fill="{BREAD}" stroke="{INK}" stroke-width="2.4"/>', f'<circle cx="{CX}" cy="{CY}" r="{R-24}" fill="#ecd9b8" stroke="#6d4f30" stroke-width="1.6"/>']
for i, (x, y) in enumerate(P):
    c = '#f6d97a' if i in seen else '#f2b8a0' if i == 20 else '#d9bf97'
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{15 if i in seen or i == 20 else 12}" fill="{c}" stroke="{RED if i == 20 else INK}" stroke-width="{2.6 if i == 20 else 1.4}"/>', text(x, y+5, i, 14.5, RED if i == 20 else INK, 'middle', 'font-weight="700"' if i in seen or i == 20 else '')]
for k in range(5):
    (x1, y1), (x2, y2) = P[seen[k]], P[seen[(k+1) % 5]]
    L = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy = (x2-x1)/L, (y2-y1)/L
    b.append(arrow(x1+ux*18, y1+uy*18, x2-ux*18, y2-uy*18, BLUE, 3, 14))
    b.append(f'<circle cx="{x1+ux*L*.32:.1f}" cy="{y1+uy*L*.32:.1f}" r="11" fill="{PAPER}" stroke="{BLUE}" stroke-width="1.4"/>'+text(x1+ux*L*.32, y1+uy*L*.32+5, k+1, 14, BLUE))
x, y = P[20]
b += [f'<path d="M{x-10:.0f} {y+26:.0f} q-6 14 -22 14" fill="none" stroke="{RED}" stroke-width="1.6"/>']
b += [f'<path d="M{x-36+(j % 2)*3:.0f} {y+34+j*8:.0f} q7 -5 12 0 t12 0 t12 0 t{8-j*2} 0" transform="translate(-44 -2)" fill="none" stroke="{RED}" stroke-width="1.8"/>' for j in range(3)]
save('2-drum.svg', 660, 460, b, 'A wooden drum from the side with 35 notches, 0 to 34; five blue arrows of 14 notches lead from 0 to 14, 28, 7, 21 and back to 0; notch 20 is red, has some writing, and no arrow comes to it')


# ---- 3: one drum, two windows
def slab(y, x0, x1):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>'


b = ['<rect width="700" height="470" fill="#dcebf1"/>', '<path d="M0 440 C160 400 520 400 700 440 V470 H0 Z" fill="#a9c48a"/>']
b += [f'<path d="M86 452 L104 26 H596 L614 452 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', f'<rect x="126" y="40" width="448" height="400" fill="{WALL}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<circle cx="168" cy="240" r="174" fill="{BREAD}" stroke="{INK}" stroke-width="2.4" clip-path="url(#c)"/>', '<clipPath id="c"><rect x="126" y="40" width="224" height="400"/></clipPath>', f'<rect x="350" y="40" width="16" height="400" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>']
DX, DY, DR, LOW = 168, 240, 154, 14
b += [f'<circle cx="{DX}" cy="{DY}" r="6" fill="{INK}"/>']
step = 2*pi/N
low, up = 45*pi/180, 45*pi/180-SHIFT*step
for i in range(N):
    a = low-(i-LOW)*step
    x, y = DX+DR*cos(a), DY+DR*sin(a)
    if not 136 < x: continue
    hot = i == 20
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 if hot or i == LOW else 10.5}" fill="{"#f2b8a0" if hot else "#f6d97a" if i == LOW else "#d9bf97"}" stroke="{RED if hot else INK}" stroke-width="{2.4 if hot else 1.1}"/>', text(x, y+4.5, i, 13, RED if hot else INK, 'middle', 'font-weight="700"' if hot or i == LOW else '')]
b += [slab(236, 366, 574)]
YU, YL = DY+DR*sin(up), DY+DR*sin(low)
b += [line(DX+DR*cos(up)+14, YU, 350, YU, RED, 1.6, 'stroke-dasharray="4 5"'), line(DX+DR*cos(low)+14, YL, 350, YL, INK, 1.6, 'stroke-dasharray="4 5"')]
b += [window(394, round(YU-6), 24, 20, RED), window(394, round(YL-6), 24, 14)]
b += [person('alice', 462, 236, .92, -1, 32), cat(516, 235, .66, look=-1), broom(552, 214, 7), broom(560, 214, 14)]
b += [person('oliver', 470, 438, .98, -1, 58), line(434, 248, 434, 350, '#7a5a3a', 4), line(434, 346, 434, 372, RED, 8)]
save('3-two-windows.svg', 700, 470, b, 'A tower cut open; on the left the drum, as high as two rooms; Oliver stands below at the rope and his window shows 14; Alice sits above with the cat and the brooms, and her window shows the red notch 20')

# ---- the still picture of the play
b = []
for i in range(N):
    a = 2*pi*i/N
    x, y, on = 180+92*sin(a), 116-92*cos(a), i in seen
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8.4 if on or i == 20 else 6.6}" fill="{"#f6d97a" if on else "#f2b8a0" if i == 20 else "#e4d3b4"}" stroke="{RED if i == 20 else INK}" stroke-width="{2 if i == 20 else .9}"/>', text(x, y+3.2, i, 9, INK)]
for k in range(4):
    a, c = 2*pi*seen[k]/N, 2*pi*seen[k+1]/N
    b.append(arrow(180+78*sin(a), 116-78*cos(a), 180+80*sin(c), 116-80*cos(c), BLUE, 2.2, 10))
for i in range(N):
    x, y = 12+(i % 18)*18.8, 224+(i//18)*24
    b += [f'<rect x="{x:.1f}" y="{y}" width="16.4" height="20" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.4"/>', text(x+8.2, y+13.5, i, 8.5, '#8b8472')]
b += [text(180, 121, '+14', 17, GREEN, 'middle', 'font-weight="700"')]
save('play-still.svg', 360, 278, b, 'A ring of 35 notches with arrows of 14 notches from 0 to 14, 28, 7 and 21; notch 20 is red; below, a card with 35 empty boxes')
