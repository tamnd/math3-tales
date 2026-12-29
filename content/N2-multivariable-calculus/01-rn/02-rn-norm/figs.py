"""The pictures of N2 1.2. All places and lengths are the numbers of sums.py."""
from math import cos, hypot, pi, radians, sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

FUR, FROST = '#8a7768', '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)


def barsev(x, y, s=1.0, look=1, arm=(32, -70)):
    """The mule driver: broad, with a felt hat and a short beard."""
    hair = '<path d="M-14 1 C-14 14 -4 20 5 18 C14 17 16 8 14 3 C8 7 0 7 -6 3 Z" fill="#7b5a3a"/><path d="M-14 -5 C-13 -24 12 -26 14 -6 Z" fill="#4d5a3a"/><path d="M-22 -5 H22" stroke="#4d5a3a" stroke-width="5" stroke-linecap="round"/>'
    front = f'<path d="M0 -100 V-20" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -56 H17" stroke="#c9a66b" stroke-width="5"/>'
    return folk(x, y, s, look, 140, 19, '#8a5a3b', arm, hair, '', front)




SNOW, ICE = '#f7fafb', '#b9c6cf'
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'
def hut(x, y, c=INK, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-20 9 L0 -9 L20 9 Z" fill="#fff" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/><rect x="-5" y="-17" width="10" height="16" fill="#a5533a" stroke="{INK}"/></g>'


# ---- 1: inside the First Hut
b = ['<rect width="800" height="430" fill="#e6d3b3"/>']+[line(0, y, 800, y, '#cdb68f', 2) for y in range(40, 340, 40)]
b += ['<rect y="340" width="800" height="90" fill="#b98f62"/><path d="M0 340 H800" stroke="#8d6a45" stroke-width="3"/>']
b += [f'<path d="M58 0 H146 V34 H58 Z" fill="#fff" stroke="{WOOD}" stroke-width="5"/>', line(76, 34, 76, 340, WOOD, 7), line(128, 34, 128, 340, WOOD, 7)]+[line(76, y, 128, y, WOOD, 5) for y in range(66, 340, 36)]
b += [f'<path d="M232 0 V232" stroke="#4b5563" stroke-width="17"/><rect x="186" y="230" width="92" height="110" rx="8" fill="#4b5563" stroke="{INK}" stroke-width="2"/><rect x="206" y="256" width="52" height="36" rx="4" fill="#ffd27a" stroke="{INK}"/><path d="M216 290 Q222 266 232 278 Q242 258 248 290 Z" fill="#ea580c"/>']
b += [line(296+5*i, 344+(i % 3)*3, 330+3.4*i+(i % 4)*2, 92+(i % 5)*5, '#8d5a2b' if i % 2 else '#a56a35', 4.4) for i in range(16)]
b += [f'<path d="M310 252 Q350 262 389 252" fill="none" stroke="{PAPER}" stroke-width="6"/>', f'<rect x="446" y="30" width="324" height="142" fill="{PAPER}" stroke="{GOLD}" stroke-width="8"/>', text(608, 60, 'Edmund & Sons'.replace('&', '&amp;'), 17, '#9a6b12', extra='font-weight="bold"')]
for i, (n, v, c) in enumerate((('First to Second', 7, INK), ('Second to Third', 9, INK), ('First to Third', 17, RED))): b += [text(468, 92+30*i, n, 18, c, 'start'), text(748, 92+30*i, v, 21, c, 'end', 'font-weight="bold"')]
b += [barsev(424, 392, 1.12, 1, (30, -74)), person('oliver', 508, 392, 1.1, 1, 30), person('alice', 580, 392, 1.1, 1, 60), sevlumma(716, 392, 1.15, -1, (28, -50)), cat(238, 396, .85)]
save('2-table.svg', 800, 430, b, 'Barsev, Oliver, Alice and Sevlumma under a printed table with the numbers 7, 9 and 17, and a bundle of poles')

# ---- 2: the string of nine goes round the Second Hut
u, X, Y = 19, 236, 196
b = [f'<circle cx="{X}" cy="{Y}" r="{9*u}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>']
F = X-7*u
for w, c in ((-56, .5), (62, 1), (124, .5)): b += [f'<g opacity="{c}">'+line(X, Y, X+9*u*cos(radians(w)), Y-9*u*sin(radians(w)), GOLD, 5)+dot(X+9*u*cos(radians(w)), Y-9*u*sin(radians(w)), GOLD, 8)+'</g>']
b += [line(F, Y, X, Y, GREEN, 6), hut(F, Y, GREEN), hut(X, Y, INK), text((F+X)/2, Y-12, '7', 21, GREEN, extra='font-weight="bold"'), text(X+68, Y-60, '9', 21, '#9a6b12', extra='font-weight="bold"')]
b += [dot(X-9*u, Y, RED, 8), dot(X+9*u, Y, RED, 8), text(F+12, Y+30, 'First', 16), text(X, Y+30, 'Second', 16)]
b += [text(X+9*u+16, Y+6, 'farthest: 7 + 9 = 16', 18, RED, 'start', 'font-weight="bold"'), text(X-9*u+22, Y+62, 'nearest: 9 − 7 = 2', 18, RED, 'start', 'font-weight="bold"'), line(X-9*u, Y+10, X-9*u+20, Y+50, RED, 1.6)]
b += [text(X+9*u+16, 70, 'The Third Hut is', 17, INK, 'start'), text(X+9*u+16, 93, 'on this circle.', 17, INK, 'start')]
save('2-reach.svg', 620, 392, b, 'A circle with radius 9 around the Second Hut. The nearest point is 2 from the First Hut, the farthest one is 16')

# ---- 3: the shadows
u, X, Y = 44, 62, 300
s1, s2 = 82/14, 114/14
h = sqrt(49-s1**2)
S = (X+s1*u, Y-h*u)
T = X+14*u
b = [f'<path d="M{X} {Y} L{S[0]:.1f} {S[1]:.1f} L{T} {Y} Z" fill="#fff6d8"/>']+[arrow(x, 24, x, 58, GOLD, 3, 9) for x in range(X+18, T, 66)]
b += [line(S[0], S[1], S[0], Y, INK, 1.8, 'stroke-dasharray="5 6"'), line(X, Y, *S, GREEN, 6), line(*S, T, Y, BLUE, 6, 'stroke-dasharray="16 9"')]
b += [f'<rect x="{X}" y="{Y+5}" width="{s1*u:.1f}" height="17" fill="{GREEN}" opacity=".55"/><rect x="{S[0]:.1f}" y="{Y+5}" width="{s2*u:.1f}" height="17" fill="{BLUE}" opacity=".45"/>', line(S[0], Y+1, S[0], Y+26, INK, 2)]
b += [hut(X, Y-2, GREEN), hut(*S, INK), hut(T, Y-2, RED), text(X+s1*u/2-18, Y-h*u/2-14, '7', 24, GREEN, 'end', 'font-weight="bold"'), text(S[0]+s2*u/2+14, Y-h*u/2-14, '9', 24, BLUE, 'start', 'font-weight="bold"')]
b += [text(X+s1*u/2, Y+46, 'shadow 5.9', 19, GREEN, extra='font-weight="bold"'), text(S[0]+s2*u/2, Y+46, 'shadow 8.1', 19, BLUE, extra='font-weight="bold"'), text(X+7*u, Y+76, '5.9 + 8.1 = 14, the straight way', 19, RED, extra='font-weight="bold"')]
b += [text(X-4, Y-28, 'First', 16), text(S[0], S[1]-26, 'Second', 16), text(T, Y-28, 'Third', 16)]
save('2-shadows.svg', 740, 392, b, 'The strings 7 and 9 throw the shadows 5.9 and 8.1, and together they cover the straight way of 14')

# ---- 4: the lake on the map of Edmund
u = 40
def M(p): return (40+(p[0]-3)*u, 420-p[1]*u)
def path(t): return tuple(a+t*(e-a)+4.45*sin(pi*t)*m/sqrt(160) for a, e, m in ((5, 17, -4), (3, 7, 12)))
b = ['<rect width="680" height="452" fill="#f1ead6"/>']+[line(40+i*u, 0, 40+i*u, 452, SOFT, 1) for i in range(17)]+[line(0, 420-j*u, 680, 420-j*u, SOFT, 1) for j in range(11)]
b += [f'<path d="M{x} {y} l13 -14 l13 14" fill="none" stroke="#9a8f78" stroke-width="2"/>' for x, y in ((60, 80), (96, 104), (70, 140), (560, 300), (600, 324), (520, 340), (320, 410), (130, 420))]
x, y = M((11, 5.2))
b += [f'<path d="M{x-104:.0f} {y+6:.0f} C{x-100:.0f} {y-60:.0f} {x-30:.0f} {y-62:.0f} {x-6:.0f} {y-42:.0f} C{x+20:.0f} {y-76:.0f} {x+104:.0f} {y-52:.0f} {x+98:.0f} {y+4:.0f} C{x+92:.0f} {y+56:.0f} {x-90:.0f} {y+62:.0f} {x-104:.0f} {y+6:.0f} Z" fill="#a9cdf5" stroke="{BLUE}" stroke-width="2.5"/>']
b += [f'<path d="M{x+a:.0f} {y+c:.0f} q8 -7 16 0 q8 7 16 0" fill="none" stroke="{BLUE}" stroke-width="2"/>' for a, c in ((-66, -14), (30, -20), (-20, -2))]
A, T = M((5, 3)), M((17, 7))
pts = [M(path(i/40)) for i in range(41)]
b += ['<path d="M'+' L'.join(f'{a:.1f} {c:.1f}' for a, c in pts)+f'" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="1 11" stroke-linecap="round"/>', line(*A, *T, RED, 4)]
b += [hut(*A, GREEN), hut(*T, RED), hut(*M((11, 1)), INK), text(A[0], A[1]+32, 'First Hut', 17), text(T[0], T[1]+32, 'Third Hut', 17), text(M((11, 1))[0]+30, M((11, 1))[1]+6, 'Second Hut', 17, INK, 'start')]
b += [f'<rect x="306" y="72" width="118" height="30" rx="4" fill="{PAPER}"/>', text(365, 93, 'path: 17', 19, extra='font-weight="bold"'), f'<rect x="428" y="250" width="150" height="30" rx="4" fill="{PAPER}"/>', text(503, 271, 'straight: 14', 19, RED, extra='font-weight="bold"')]
save('2-lake.svg', 680, 452, b, 'A printed map with a blue lake. A dotted path goes around it, and the straight way goes through it')

# ---- the still picture of the play
u, X, Y = 17, 140, 162
d = hypot(9*cos(radians(80))-7, 9*sin(radians(80)))
s1 = (49+d*d-81)/(2*d)
h = sqrt(49-s1**2)
S = (X+s1*u, Y-h*u)
b = [line(X, Y, *S, GREEN, 6), line(*S, X+d*u, Y, BLUE, 6, 'stroke-dasharray="14 8"'), line(X, Y, X+d*u, Y, RED, 4), line(S[0], S[1], S[0], Y, INK, 1.4, 'stroke-dasharray="4 5"'), dot(*S, INK, 7), dot(X, Y, INK, 7), dot(X+d*u, Y, INK, 7)]
b += [text(X-14, Y+6, 'First', 16, INK, 'end'), text(X+d*u+14, Y+6, 'Third', 16, INK, 'start'), text(S[0], S[1]-14, 'Second', 16), text((X+S[0])/2-12, (Y+S[1])/2, '7', 20, GREEN, 'end', 'font-weight="bold"'), text((X+d*u+S[0])/2+14, (Y+S[1])/2-4, '9', 20, BLUE, 'start', 'font-weight="bold"'), text(X+d*u/2, Y+28, '?', 24, RED, extra='font-weight="bold"')]
save('play-still.svg', 418, 200, b, 'Two rods with the lengths 7 and 9 and a hinge at the Second Hut. How long is the red line?')
