"""The pictures of F1 1.1: the first gate, the box from the inside, the line of chalk and the turning signs."""
from math import cos, pi, sin

from kit import GOLD, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text

FOG, FAR, OAK, DARK, BRASS, IRON = '#e7e8e3', '#d3d7d2', '#6b4a32', '#4a3323', '#c9a13b', '#4b5058'
VERNAXA = ('officer', dict(h=112, coat='#3c7048', hair='#9a5a2e'))


def dovenn(x, y, s=1.0, look=1, arm=-62):
    """The toll keeper: tall and thin, a long grey coat, ink on the cuffs."""
    a = arm*pi/180; ax, ay = 6+44*cos(a), -114-44*sin(a); cx, cy = 6+34*cos(a), -114-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{d} -22 V-3 H{d+11}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 5))
    g += '<path d="M-8 -118 L8 -118 L12 -20 L-13 -20 Z" fill="#85868d" stroke="#85868d" stroke-width="6" stroke-linejoin="round"/><path d="M3 -118 L4 -20" stroke="#5f6068" stroke-width="1.5"/>'
    g += ''.join(f'<circle cx="8" cy="{y0}" r="1.8" fill="{INK}"/>' for y0 in (-100, -84, -68))
    g += f'<path d="M6 -114 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -114 L{cx:.1f} {cy:.1f}" stroke="#74757d" stroke-width="8" stroke-linecap="round"/><path d="M{cx:.1f} {cy:.1f} L{ax:.1f} {ay:.1f}" stroke="#2b3a67" stroke-width="8"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-139" rx="13" ry="17" fill="{SKIN}"/><path d="M12 -141 L20 -134 L12 -132 Z" fill="{SKIN}"/><path d="M-13 -136 C-18 -156 0 -162 13 -152 C4 -152 -6 -150 -8 -138 Z" fill="#4d4540"/>'
    return g+f'<circle cx="5" cy="-142" r="1.7" fill="{INK}"/><circle cx="11" cy="-142" r="1.7" fill="{INK}"/><path d="M5 -128 h8" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def scribble(x, y, w, c=INK, k=1.6):
    """A line of writing that cannot be read."""
    n = max(2, int(w/7)); return f'<path d="M{x:.1f} {y:.1f} '+' '.join(f'q{w/n/2:.1f} {-5 if i % 3 else -8} {w/n:.1f} 0' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>'


def paper(x, y, s='', turn=0, w=62, h=34, c=PAPER):
    inner = text(0, 6, s, 17) if s else scribble(-w/2+8, -3, w-16)+scribble(-w/2+8, 9, w-24)
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>{inner}</g>'


def fog(*bands): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f6f6f2" opacity="{o}"/>' for x, y, rx, ry, o in bands)


# ---- 1: the gate lifts for the train
b = [f'<rect width="760" height="400" fill="{FOG}"/>', f'<path d="M0 250 C120 190 230 226 330 196 C470 160 600 206 760 178 V400 H0 Z" fill="{FAR}"/>', '<rect y="318" width="760" height="82" fill="#b9bfae"/>']
b += [line(0, 312, 760, 312, '#8a7a68', 9)]+[line(x, 322, x, 312, '#6d5d4c', 5) for x in range(8, 760, 22)]+[line(0, 305, 760, 305, '#55595f', 3)]
b += ['<rect x="596" y="244" width="120" height="50" rx="4" fill="#8d9aa0"/><rect x="690" y="222" width="34" height="72" rx="3" fill="#7f8c92"/><rect x="622" y="222" width="12" height="24" fill="#7f8c92"/>', '<rect x="612" y="236" width="18" height="10" fill="#7f8c92"/>']
b += [f'<circle cx="{x}" cy="294" r="11" fill="#77838a"/>' for x in (618, 650, 704)]
b += [fog((600, 200, 50, 22, .9), (560, 176, 60, 26, .8), (690, 270, 110, 60, .5))]
b += ['<rect x="250" y="226" width="196" height="66" rx="5" fill="#8f3b34" stroke="#5b2a26" stroke-width="2"/><rect x="242" y="216" width="212" height="13" rx="5" fill="#4b4f55"/>', line(446, 288, 600, 288, '#55595f', 5)]
b += [f'<rect x="{x}" y="242" width="28" height="26" rx="3" fill="#ffe9a8" stroke="#5b2a26" stroke-width="1.5"/>' for x in (266, 310, 354, 402)]+[f'<circle cx="{x}" cy="295" r="11" fill="{INK}"/><circle cx="{x}" cy="295" r="4" fill="#9a9a94"/>' for x in (276, 306, 396, 426)]
b += [f'<path d="M462 58 H566 V196 H462 Z" fill="none" stroke="{IRON}" stroke-width="6"/>']+[line(x, 40, x, 206, IRON, 6) for x in (479, 496, 513, 530, 547)]+[line(462, y, 566, y, IRON, 5) for y in (96, 146)]
b += [f'<path d="M{x-5} 204 h10 l-5 14 Z" fill="{IRON}"/>' for x in (479, 496, 513, 530, 547)]
for x in (430, 566): b += [f'<rect x="{x}" y="20" width="34" height="304" fill="#8b8f8a" stroke="#6a6d69" stroke-width="1.5"/>']+[line(x, y, x+34, y, '#767a75', 1.4) for y in range(50, 320, 30)]
b += [fog((500, 10, 220, 52, .95), (330, 26, 200, 44, .8), (690, 30, 160, 50, .8), (60, 300, 130, 26, .55))]
b += [person(VERNAXA, 66, 384, 1.1, 1, 40), f'<circle cx="112" cy="272" r="4" fill="{BRASS}"/>', person('oliver', 142, 386, 1.0, 1, 24), person('alice', 208, 388, 1.0, 1, -50), person('abel', 296, 388, .98, 1, -20), cat(362, 390, .8)]
b += [f'<path d="M{x} 382 q3 -5 12 -1 l2 6 h-15 Z" fill="#c2563a"/>' for x in (286, 300)]
b += ['<rect x="238" y="340" width="13" height="25" fill="#7fae7c" stroke="#3b3a36" transform="rotate(-20 244 352)"/>']
save('1-gate.svg', 760, 400, b, 'A small train rolls through a high iron gate that is lifted just far enough. The guard in the long green coat, Oliver, Alice, the professor in red socks and the cat stand in the fog and look after it')

# ---- 2: the box from the inside
b = ['<rect width="760" height="430" fill="#efe9dc"/><rect y="372" width="760" height="58" fill="#cbbfa6"/>', line(0, 372, 760, 372, '#a99c82', 2)]
b += [f'<rect x="196" y="70" width="368" height="316" rx="8" fill="{DARK}" stroke="{INK}" stroke-width="2"/><rect x="212" y="86" width="336" height="284" fill="#caa57c"/>', *(line(212, y, 548, y, '#b98f63', 1.4) for y in range(116, 370, 32))]
b += [f'<path d="M322 22 H438 L398 74 H362 Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="380" cy="22" rx="58" ry="9" fill="#8f7024" stroke="{INK}" stroke-width="1.6"/><rect x="362" y="74" width="36" height="34" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>']
for x, k in ((226, '#ffffff'), (396, '#1f1d1b')):
    b += [f'<rect x="{x}" y="270" width="138" height="84" fill="#8a6242" stroke="{INK}" stroke-width="1.8"/><rect x="{x+8}" y="262" width="122" height="22" fill="#5a3f2b"/>']
    if x == 226: b += [paper(284, 262, '', -6, 78)]
    else: b += [paper(482, 260, '2+2=5', 5, 84)]
    b += [f'<rect x="{x}" y="280" width="138" height="74" fill="#96704e" stroke="{INK}" stroke-width="1.8"/><circle cx="{x+69}" cy="316" r="13" fill="{k}" stroke="{INK}" stroke-width="2"/>']
b += [f'<g stroke-dasharray="5 6" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"><path d="M296 236 C300 130 456 130 462 226"/><path d="M462 236 C440 176 320 176 300 236"/></g>', arrow(461, 214, 463, 234, RED, 3, 15), arrow(303, 222, 297, 238, RED, 3, 15), paper(380, 150, '?', -14, 60, 38)]
b += [f'<path d="M{x} {y} q10 -10 2 -20 q-8 -10 2 -20" fill="none" stroke="#a9a08d" stroke-width="3" stroke-linecap="round"/>' for x, y in ((182, 74), (578, 70), (166, 104), (590, 106))]
b += [cat(380, 386, 1.0), person('oliver', 74, 414, 1.25, 1, 30), person('alice', 148, 416, 1.2, 1, -40), dovenn(668, 414, 1.3, -1, 55)]
save('2-inside.svg', 760, 430, b, 'The oak box cut open. In the drawer with the white knob lies one paper, in the drawer with the black knob lies the paper 2+2=5, the cat sits in front of the place between them, and one more paper jumps in a circle from drawer to drawer. Oliver and Alice look on, and the toll keeper raises his hand')

# ---- 3: under the box
b = ['<rect width="760" height="400" fill="#2c2622"/><rect y="150" width="760" height="120" fill="#d9d2c0"/>', '<rect y="262" width="760" height="138" fill="#5a4b3d"/>', *(line(380+(x-380)*.55, 262, x, 400, '#4a3d32', 2) for x in range(-300, 1100, 90))]
b += [f'<g transform="translate({x} 268)"><path d="M-9 -130 V-6 M13 -130 V-6" stroke="{k}" stroke-width="{w}"/>{f}</g>' for x, k, w, f in ((612, '#5d5e66', 17, f'<path d="M-2 6 V-14 C-20 -20 -30 -14 -62 -8 Q-72 6 -62 6 Z M22 6 V-14 C40 -20 50 -14 82 -8 Q92 6 82 6 Z" fill="{INK}" stroke="#8d8577" stroke-width="1.5"/>'), (470, '#5b4d78', 15, '<path d="M-18 0 q0 -14 14 -14 l12 14 Z M4 0 q0 -14 14 -14 l12 14 Z" fill="#c2563a"/>'), (330, '#4a4a55', 11, '<path d="M-16 0 q0 -12 12 -12 l9 12 Z M7 0 q0 -12 12 -12 l9 12 Z" fill="#6b4a32"/>'))]
b += [cat(210, 268, .9), f'<path d="M0 0 H760 L650 182 H110 Z" fill="{OAK}"/>', '<circle cx="400" cy="120" r="150" fill="#ffd97a" opacity=".16"/><circle cx="400" cy="110" r="90" fill="#ffe08a" opacity=".16"/>']
b += [line(380+(x-380)*1.41, 0, x, 182, DARK, 2) for x in range(150, 640, 60)]+[f'<path d="M0 0 H760 L650 182 H110 Z" fill="none" stroke="{INK}" stroke-width="2"/>', f'<rect x="104" y="180" width="552" height="12" fill="{DARK}"/>']
b += [f'<g transform="rotate(-3 380 90)">{scribble(206, 82, 92, "#f3efe4", 3)}{scribble(312, 80, 66, "#f3efe4", 3)}{scribble(394, 80, 80, "#f3efe4", 3)}{scribble(236, 128, 60, "#f3efe4", 3)}{scribble(312, 126, 96, "#f3efe4", 3)}{text(436, 132, "2", 38, "#f3efe4")}</g>']
b += ['<circle cx="438" cy="318" r="86" fill="#ffd97a" opacity=".18"/>', f'<g transform="translate(150 350) rotate(90)">{person("alice", 0, 0, 1.55, -1, 20)}</g>']
b += [f'<path d="M424 326 C424 298 456 298 456 326" fill="none" stroke="{BRASS}" stroke-width="3"/><rect x="422" y="326" width="36" height="42" rx="4" fill="#ffe08a" stroke="{BRASS}" stroke-width="4"/><path d="M440 360 q-9 -10 0 -24 q9 14 0 24" fill="#e58a2b"/><rect x="418" y="366" width="44" height="8" rx="2" fill="{BRASS}"/>']
save('3-chalk.svg', 760, 400, b, 'Alice lies on the floor under the box with a lantern and looks up at a line of chalk writing that ends with a 2. Outside one sees the feet of Oliver, of the professor in red socks and of the toll keeper, whose shoes are very large, and the cat looks in')

# ---- 4: the signs turn
b = ['<defs><radialGradient id="m"><stop offset="0" stop-color="#fffbe6" stop-opacity=".55"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient></defs>', '<rect width="760" height="420" fill="#2a3450"/>']
b += [f'<circle cx="{x}" cy="{y}" r="1.4" fill="#fff" opacity=".8"/>' for x, y in ((60, 40), (130, 90), (220, 34), (300, 66), (480, 30), (560, 84), (720, 60), (690, 130))]
b += ['<circle cx="612" cy="70" r="120" fill="url(#m)"/><circle cx="612" cy="70" r="26" fill="#fff6d6"/>', '<path d="M0 250 C110 170 210 214 290 180 C390 140 470 206 560 176 C640 150 700 180 760 166 V420 H0 Z" fill="#3b4763"/><path d="M0 306 C180 264 300 296 400 284 C540 268 660 290 760 276 V420 H0 Z" fill="#4b5a63"/>']
b += [f'<path d="{d}" fill="#b7ab8f"/>' for d in ('M330 420 C330 340 250 320 150 262 C120 244 110 226 104 212 L112 210 C126 236 160 252 200 268 C330 316 400 340 420 420 Z', 'M340 420 C380 330 520 270 548 190 H558 C540 280 440 340 430 420 Z', 'M350 420 C400 350 540 326 630 278 C672 254 688 236 696 212 L705 214 C700 246 680 272 646 292 C540 342 450 350 440 420 Z')]
b += [f'<rect x="{x-9}" y="{y-5}" width="18" height="8" fill="#d8d2c2"/><rect x="{x+4}" y="{y-13}" width="3" height="9" fill="{GOLD}"/>' for x, y in ((108, 212), (553, 188), (701, 212))]
b += [fog((160, 330, 210, 24, .16), (600, 344, 230, 28, .16), (420, 226, 200, 18, .10))]
b += ['<g transform="translate(77 78.4) scale(.8)">', f'<rect x="378" y="96" width="14" height="296" fill="#8a6242" stroke="{INK}" stroke-width="1.5"/><circle cx="385" cy="92" r="10" fill="{BRASS}" stroke="{INK}"/>']
for i, (y, turn, side, wide) in enumerate(((124, -13, 1, 150), (152, 9, -1, 138), (184, 15, 1, 122), (214, -10, -1, 152), (248, 6, 1, 140), (280, 14, -1, 112))):
    b += [f'<g transform="translate(385 {y}) rotate({turn}) scale({side} 1)"><path d="M-14 -12 H{wide} L{wide+18} 0 L{wide} 12 H-14 Z" fill="{("#e8dcc0", "#dccba6")[i % 2]}" stroke="{INK}" stroke-width="1.6"/>{scribble(14, 3, wide-26, "#5a4632", 2)}</g>']
for y, turn, side, wide in ((124, -13, 1, 150), (152, 9, -1, 138), (184, 15, 1, 122), (214, -10, -1, 152), (248, 6, 1, 140), (280, 14, -1, 112)):
    b += [f'<g transform="translate(385 {y}) rotate({turn}) scale({side} 1)" fill="none" stroke="#dfe6f5" stroke-width="2.6" stroke-linecap="round" opacity=".8"><path d="M{wide+26} 10 q3 -10 0 -20 M{wide+36} 7 q2 -7 0 -14"/></g>']
b += ['</g>']
b += [f'<path d="{d}" fill="none" stroke="#dfe6f5" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>' for d in ('M40 140 H190 q22 0 18 -18 q-6 -14 -18 -4', 'M20 164 H120', 'M560 130 H716 q20 0 16 -16 q-6 -12 -16 -4', 'M590 152 H680')]
save('4-signs.svg', 760, 420, b, 'A crossroads in the moonlight. A post with six arms stands in front of three roads that go up to three small platforms, and the wind turns all the arms')

# ---- the still of the play
b = [f'<rect width="620" height="300" fill="#efe9dc"/><rect y="262" width="620" height="38" fill="#cbbfa6"/><rect x="150" y="66" width="320" height="206" rx="8" fill="{OAK}" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M256 20 H364 L328 68 H292 Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="310" cy="20" rx="54" ry="8" fill="#8f7024" stroke="{INK}" stroke-width="1.6"/>', paper(310, 116, '?', -8, 84, 46)]
b += [f'<rect x="{x}" y="168" width="126" height="62" rx="3" fill="#96704e" stroke="{INK}" stroke-width="1.8"/><circle cx="{x+63}" cy="199" r="13" fill="{k}" stroke="{INK}" stroke-width="2"/>' for x, k in ((172, '#ffffff'), (322, '#1f1d1b'))]
b += [arrow(276, 130, 240, 160, RED, 3, 14), arrow(344, 130, 380, 160, RED, 3, 14), f'<rect x="262" y="244" width="96" height="20" fill="{SOFT}" stroke="{INK}" stroke-width="1.6"/>', arrow(310, 238, 310, 288, '#5a4632', 3, 13), person('oliver', 84, 288, 1.2, 1, 34), dovenn(540, 290, 1.12, -1, -50)]
save('play-still.svg', 620, 300, b, 'The oak box with a white knob, a black knob and a flap at the bottom, and in front of it a paper with a question mark. Oliver and the toll keeper stand beside it')
