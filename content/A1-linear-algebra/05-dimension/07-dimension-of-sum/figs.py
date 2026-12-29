"""The pictures of A1 5.7. The tune, the box and the planes are drawn from the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, paw, person, save, text
from sums import CROSSING, ELEANOR, FIELD, HARBOUR, HENRY, HILL, NELL, SHED, SORREL, STAR, THOMAS, WILLIAM

BRASS, VELVET, SILVER = '#d3a63c', '#a3243b', '#c4ccd2'
OLD = ('clara', {'coat': '#6d4a8c', 'hair': '#dcd7cc'})
BAKER = ('edmund', {'coat': '#d9d3c3', 'hair': '#c98b3a'})


def key(x, y, teeth, c, u=5, w=9, edge=INK, turn=0):
    """A short key with its bow on the left; (x, y) is the middle of the bow. A cut is a tooth that goes back."""
    n = len(teeth); x1 = x+20+n*w+5
    p = [(x+9, y-4), (x1, y-4), (x1, y+4)]
    for i in reversed(range(n)):
        a, b, d = x+20+(i+1)*w, x+20+i*w, y+4+(u if teeth[i] > 0 else 2)*teeth[i]
        if teeth[i]: p += [(a-1, y+4), (a-1, d), (b+1, d), (b+1, y+4)]
    p.append((x+9, y+4))
    return (f'<g transform="rotate({turn} {x} {y})"><circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{edge}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{c}" stroke-width="4.6"/>'
            f'<polygon points="{" ".join(f"{q:.1f},{r:.1f}" for q, r in p)}" fill="{c}" stroke="{edge}" stroke-width="1.1" stroke-linejoin="round"/></g>')


def star(x, y, r, c=GOLD, edge=INK):
    from math import cos, pi, sin
    p = [(x+(r if i % 2 == 0 else r*.42)*sin(pi*i/5), y-(r if i % 2 == 0 else r*.42)*cos(pi*i/5)) for i in range(10)]
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{c}" stroke="{edge}" stroke-width="1.4" stroke-linejoin="round"/>'


def sack(x, y, w=92, h=62):
    return (f'<path d="M{x} {y} C{x-8} {y-h*.5:.0f} {x+4} {y-h} {x+w*.3:.0f} {y-h} H{x+w*.7:.0f} C{x+w-4} {y-h} {x+w+8} {y-h*.5:.0f} {x+w} {y} Z" fill="#efe6d0" stroke="#8f8466" stroke-width="2"/>'
            f'<path d="M{x+w*.36:.0f} {y-h} l-7 -13 h{w*.28+14:.0f} l-7 13 Z" fill="#e2d6b8" stroke="#8f8466" stroke-width="2"/>')


def clock(x, y, r, hour, minute):
    from math import cos, pi, sin
    b = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{WOOD}" stroke-width="7"/>']
    b += [line(x+(r-9)*sin(pi*i/6), y-(r-9)*cos(pi*i/6), x+(r-5)*sin(pi*i/6), y-(r-5)*cos(pi*i/6), INK, 2) for i in range(12)]
    for a, n, w in ((pi*(hour+minute/60)/6, .5, 5), (pi*minute/30, .74, 3)): b.append(line(x, y, x+r*n*sin(a), y-r*n*cos(a), INK, w))
    return ''.join(b)+f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>'


# ---- 1: the counter
b = ['<rect width="760" height="400" fill="#ecdfc6"/><rect y="338" width="760" height="62" fill="#b99a6e"/>', *(line(0, 354+16*j, 760, 354+16*j, '#a5875c', 1.5) for j in range(3))]
b += [f'<rect x="196" y="{y}" width="300" height="8" fill="{WOOD}"/>' for y in (86, 142)]
b += [f'<path d="M{x} {y} v-{h} h{w} v{h} Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>' for x, y, w, h, c in ((206, 86, 22, 32, '#7f9a8a'), (234, 86, 18, 24, '#c98b5a'), (258, 86, 22, 36, '#d8c48e'), (426, 86, 24, 30, '#a9b8c0'), (456, 86, 22, 38, '#c07a5a'), (210, 142, 26, 26, '#d8c48e'), (242, 142, 20, 36, '#8fa3b0'), (440, 142, 22, 30, '#7f9a8a'), (466, 142, 20, 22, '#d8c48e'))]
b.append(clock(610, 74, 40, 3, 50))
b += [person('oliver', 336, 330, 1.14, -1, 8)]
b += [f'<path d="M282 222 h38 v26 h-38 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', *(line(287, 229+6*i, 314, 229+6*i, SOFT, 2) for i in range(3))]
b += [sack(600, 344), sack(668, 346), sack(634, 296, 88, 56)]
b += [f'<path d="M96 262 H560 L584 294 H72 Z" fill="#c79f68" stroke="{INK}" stroke-width="2"/><rect x="84" y="294" width="488" height="76" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', *(line(84+81.3*i, 296, 84+81.3*i, 368, '#8f6d43', 2) for i in range(1, 6))]
b += [f'<g transform="translate({174+(i % 5)*54+(20 if i > 4 else 0)} {270+(i//5)*14}) scale(.55)">{key(0, 0, k, BLUE if i < 5 else GREEN, 3, 6)}</g>' for i, k in enumerate(HARBOUR+HILL)]
b += [person(OLD, 66, 386, 1.2, 1, 2), person('alice', 528, 390, 1.16, 1, -14)]
# the tune goes through the air
for i, n in enumerate(STAR[:5]):
    x, y = 150+66*i, 196-14*(i % 2)
    b += [f'<circle cx="{x}" cy="{y-13*j}" r="5" fill="{RED}"/>' for j in range(n)] or [line(x-7, y, x+7, y, RED, 3)]
b += [f'<path d="M560 268 h74 l-9 34 h-56 Z" fill="#b98a4d" stroke="{INK}" stroke-width="2"/>', *(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="10" fill="#d99b4a" stroke="{INK}" stroke-width="1.3"/>' for x, y in ((578, 262), (602, 258), (622, 264), (592, 248), (612, 247)))]
b += [person('edmund', 700, 384, 1.12, -1, 58)]
b += [f'<g transform="translate(667 232) rotate(-90)">{key(0, 0, STAR, SILVER, 6, 7)}{star(0, 0, 9, SILVER)}</g>']
save('1-counter.svg', 760, 400, b, 'A shop with a clock that stands at ten to four; an old woman drums on the counter beside nine keys, Oliver reads from a list, Alice stands at a basket of rolls with her back to them, and Edmund holds a silver key; in the air are red dots in the groups 1, 3, a rest, 2, 1')

# ---- 2: the tune
b = ['<rect x="86" y="14" width="318" height="350" rx="12" fill="#fbe7a8" opacity=".55"/><rect x="424" y="14" width="188" height="350" rx="12" fill="#dce7ec"/>']
for r, (k, c) in enumerate(((CROSSING, GREEN), (FIELD, GREEN), (SHED, GREEN), (HENRY, GREEN), (STAR, '#8b969e'))):
    y = 62+68*r+(8 if r == 4 else 0)
    if r == 4: b.append(line(24, y-42, 612, y-42, INK, 1.5, 'stroke-dasharray="3 6"'))
    b += [star(48, y, 19, SILVER) if r == 4 else f'<circle cx="48" cy="{y}" r="13" fill="none" stroke="{c}" stroke-width="7"/>', line(94, y, 396, y, SOFT, 2), line(432, y, 604, y, SOFT, 2)]
    for i, n in enumerate(k):
        x = (122+61*i) if i < 5 else 456+61*(i-5)
        b += [f'<circle cx="{x}" cy="{y-(9+14*j)*(1 if n > 0 else -1)}" r="6" fill="{RED if i < 5 else BLUE}"/>' for j in range(abs(n))]
save('2-tune.svg', 626, 378, b, 'Five lines of dots; the first two lines have 1, 3, 0, 2, 1 dots above the line in the left part, the third has the same dots under the line, the fourth is empty there, and the last one, with a star, has 1, 3, 0, 2, 1 again and nothing in the right part')

# ---- 3: the full box
b = [f'<rect x="84" y="62" width="472" height="196" rx="14" fill="#7a4a2b" stroke="{INK}" stroke-width="2"/><rect x="96" y="74" width="448" height="172" rx="9" fill="{VELVET}"/>']
BOX = [WILLIAM, NELL, ELEANOR, SORREL, STAR, CROSSING, FIELD, SHED]
for i, k in enumerate(BOX):
    x = 126+55*i+(4 if i > 4 else -4 if i < 4 else 0)
    b += [f'<rect x="{x-21}" y="98" width="42" height="124" rx="9" fill="#7d1a2c"/>', key(x-(2 if any(t < 0 for t in k) else -3), 117, k, BLUE if i < 4 else SILVER if i == 4 else GREEN, 5, 9, INK, 90)]
b.append(star(346, 117, 13, SILVER))
b += ['<rect x="92" y="84" width="282" height="152" rx="20" fill="none" stroke="#7fb2ff" stroke-width="5"/><rect x="318" y="91" width="229" height="138" rx="20" fill="none" stroke="#9fdca9" stroke-width="5"/>']
b += [text(126+55*i-(4 if i < 4 else 0), 290, i+1, 24, BLUE) for i in range(5)]+[text(346+55*i+(4 if i else 0), 48, i+1, 24, GREEN) for i in range(4)]
b += [line(100, 300, 372, 300, BLUE, 3), line(322, 24, 540, 24, GREEN, 3)]
b += [key(42, 122, THOMAS, BLUE, 5, 9, INK, 90), key(600, 122, HENRY, GREEN, 5, 9, INK, 90)]
save('3-box.svg', 640, 312, b, 'An open box with red velvet and eight keys; a blue ring goes round the first five and is counted from 1 to 5, a green ring goes round the last four and is counted from 1 to 4; the silver key in the fifth hollow lies in both rings, and one key lies outside the box on each side')

# ---- 4: the floor and the wall
O, E1, E2, E3 = (214, 206), (250, 34), (-150, 84), (0, -170)


def at(a, c, d):
    return O[0]+a*E1[0]+c*E2[0]+d*E3[0], O[1]+a*E1[1]+c*E2[1]+d*E3[1]


def face(ps, c):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round" opacity=".9"/>'


b = [face([at(0, 0, 0), at(1, 0, 0), at(1, 0, 1), at(0, 0, 1)], '#cfe3d2'), face([at(0, 0, 0), at(1, 0, 0), at(1, 1, 0), at(0, 1, 0)], '#cddcf3')]
for t in (.25, .5, .75):
    b += [line(*at(t, 0, 0), *at(t, 0, 1), '#a3c6aa', 1.2), line(*at(0, 0, t), *at(1, 0, t), '#a3c6aa', 1.2), line(*at(t, 0, 0), *at(t, 1, 0), '#a5bde3', 1.2), line(*at(0, t, 0), *at(1, t, 0), '#a5bde3', 1.2)]
b += [line(*at(0, 0, 0), *at(1, 0, 0), RED, 6), arrow(*O, *at(.5, 0, 0), RED, 6, 18), arrow(*O, *at(0, .62, 0), BLUE, 4.5, 15), arrow(*O, *at(0, 0, .62), GREEN, 4.5, 15), f'<circle cx="{O[0]}" cy="{O[1]}" r="6" fill="{INK}"/>']
sub = '<tspan font-size="14" dy="5">{}</tspan>'
b += [text(at(.5, 0, 0)[0]+6, at(.5, 0, 0)[1]-14, '<tspan font-weight="bold">e</tspan>'+sub.format(1), 21, RED), text(at(0, .62, 0)[0]-20, at(0, .62, 0)[1]-8, '<tspan font-weight="bold">e</tspan>'+sub.format(2), 21, BLUE), text(at(0, 0, .62)[0]-22, at(0, 0, .62)[1]+6, '<tspan font-weight="bold">e</tspan>'+sub.format(3), 21, GREEN)]
b += [text(*at(.8, .72, 0), '<tspan font-style="italic">U</tspan>', 26, BLUE), text(*at(.82, 0, .72), '<tspan font-style="italic">W</tspan>', 26, GREEN)]
b += [text(546, 128, '2 + 2 − 1', 26), text(546, 162, '= 3', 26)]
save('4-planes.svg', 640, 340, b, 'A blue floor and a green wall that meet in a red edge; each of them has its own second arrow, and beside them stands 2 + 2 − 1 = 3')

# ---- 5: the small door
b = ['<rect width="760" height="400" fill="#8a7a66"/><rect y="300" width="760" height="100" fill="#7b5f43"/>', *(line(0, 320+22*j, 760, 320+22*j, '#6a5038', 1.5) for j in range(4))]
b += [f'<rect x="286" y="104" width="150" height="200" fill="#55483b" stroke="{INK}" stroke-width="3"/><path d="M292 304 V166 C292 92 430 92 430 166 V304 Z" fill="#fdf3cf" stroke="{WOOD}" stroke-width="8"/>']
T = ((298, 0), (268, 11), (245, 20), (228, 27), (216, 32), (208, 35))  # the front edge of each tread and how much narrower it is
b += [f'<path d="M296 304 V{T[-1][0]} L{296+T[-1][1]} {T[-1][0]} L296 298 Z M426 304 V{T[-1][0]} L{426-T[-1][1]} {T[-1][0]} L426 298 Z" fill="#d9c794"/>']
for (y, a), (z, c) in zip(T, T[1:], strict=False): b.append(f'<path d="M{296+a} {y} H{426-a} L{426-c} {z+5} H{296+c} Z" fill="#ffffff" stroke="#c9bd9c" stroke-width="1.2"/><path d="M{296+c} {z+5} H{426-c} V{z} H{296+c} Z" fill="#cbbd98"/>')
b += ['<path d="M292 304 H430 L520 396 H214 Z" fill="#fdf3cf" opacity=".5"/>', '<ellipse cx="366" cy="348" rx="196" ry="36" fill="#f7f1e2" opacity=".85"/>']
b += [f'<path d="M430 304 V166 C430 140 424 124 410 114 L506 92 C520 108 524 130 524 160 V338 Z" fill="#6f5336" stroke="{INK}" stroke-width="2.5"/>', *(line(446+20*i, 112-4.5*i, 446+20*i, 309+6.5*i, '#5a4229', 2) for i in range(4))]
b += [star(498, 270, 14, BRASS), f'<circle cx="498" cy="269" r="3" fill="{INK}"/><path d="M496.6 270 h3 l1.4 8 h-5.6 Z" fill="{INK}"/>']
b += [paw(236+17*i, 376-7.4*i+(5 if i % 2 else -2), .72, '#7d7263') for i in range(8)]
b += [sack(20, 330), sack(74, 344), sack(38, 276, 88, 56)]
b += [person('oliver', 226, 362, 1.12, 1, -40), person('alice', 606, 384, 1.18, -1, 45)]
b += [f'<g transform="translate(514 252)"><rect x="0" y="0" width="52" height="34" rx="4" fill="#7a4a2b" stroke="{INK}" stroke-width="2"/><rect x="5" y="5" width="42" height="9" rx="2" fill="{VELVET}"/><path d="M0 16 h-13 v5 h3 v5 h3 v-5 h3 v3 h4 Z" fill="{SILVER}" stroke="{INK}" stroke-width="1"/></g>']
b += [person('edmund', 688, 372, 1.14, -1, None), person(BAKER, 148, 372, 1.12, 1, None)]
save('5-door.svg', 760, 400, b, 'A small round door behind flour sacks stands open, and light comes from white stairs behind it; Alice holds a small box with a silver tip near the star on the door; the track of a cat goes through the flour to the stairs; Oliver, Edmund and the baker look on')

# ---- the play, standing still
b = [f'<rect width="420" height="250" fill="#efe6d2"/><rect x="14" y="70" width="392" height="128" rx="12" fill="#7a4a2b"/><rect x="22" y="78" width="376" height="112" rx="8" fill="{VELVET}"/>']
for i in range(8):
    x = 46+47*i
    b.append(f'<rect x="{x-18}" y="88" width="36" height="92" rx="8" fill="#7d1a2c"/>')
    if i in (0, 1, 4): b.append(f'<g transform="translate({x+2} 104) scale(.74)">{key(0, 0, BOX[i], SILVER if i == 4 else BLUE, 5, 9, INK, 90)}{star(0, 0, 13, SILVER) if i == 4 else ""}</g>')
    elif i == 4: b.append(star(x, 104, 10, '#5c1220'))
for x, c in ((110, BLUE), (330, GREEN)): b += [f'<rect x="{x-20}" y="14" width="40" height="46" rx="3" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{x+12}" cy="38" r="3" fill="{BRASS}"/>']
b += [text(210, 230, '5 + 4 − 1 = 8', 22)]
save('play-still.svg', 420, 250, b, 'A box with red velvet and eight hollows; two blue keys lie on the left and a silver key with a star in the middle; over it are a blue door and a green door, and under it stands 5 + 4 − 1 = 8')
