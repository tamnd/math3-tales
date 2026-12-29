"""The pictures of A1 5.3. The two ways, the boxes and the patterns are drawn from the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, VELVET = '#d3a63c', '#a3243b'
T, W, C = (2, 1), (-1, 0), (1, 1)


def key(x, y, teeth, c, u=9, w=13):
    """A short key with its bow on the left; (x, y) is the middle of the bow. A cut is a tooth that goes back."""
    n = len(teeth); x1 = x+34+n*w+8
    p = [(x+13, y-5), (x1, y-5), (x1, y+5)]
    for i in reversed(range(n)):
        a, b, d = x+34+(i+1)*w, x+34+i*w, y+5+(u if teeth[i] > 0 else 6)*teeth[i]
        if teeth[i]: p += [(a-1.5, y+5), (a-1.5, d), (b+1.5, d), (b+1.5, y+5)]
    p.append((x+13, y+5))
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{c}" stroke-width="5.5"/>'
            f'<polygon points="{" ".join(f"{q:.1f},{r:.1f}" for q, r in p)}" fill="{c}" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>')


def minus(s):
    return str(s).replace('-', '−')


# ---- 1: the garden gate and the string
b = ['<rect width="760" height="400" fill="#dfeaee"/><circle cx="668" cy="62" r="26" fill="#f3d27a"/>', '<rect y="306" width="760" height="94" fill="#b9c49a"/><path d="M250 306 H470 L520 400 H200 Z" fill="#d8cba8"/>']
for x0, x1 in ((0, 268), (452, 760)):
    b.append(f'<rect x="{x0}" y="176" width="{x1-x0}" height="130" fill="#c9b79a" stroke="{INK}" stroke-width="2"/>')
    b += [f'<rect x="{x}" y="{184+24*j}" width="{min(44, x1-3-x)}" height="19" rx="3" fill="{"#bda988" if (j+x//50)%3 else "#d6c7ac"}"/>' for j in range(5) for x in range(x0+4+(22 if j%2 else 0), x1-12, 49)]
b += [f'<rect x="268" y="150" width="16" height="158" fill="{WOOD}"/><rect x="436" y="150" width="16" height="158" fill="{WOOD}"/>']
b += [f'<path d="M286 164 L388 186 V320 L286 304 Z" fill="{GREEN}" stroke="{INK}" stroke-width="2"/>', *(line(286+20.4*i, 166+4.4*i, 286+20.4*i, 304+3.2*i, '#3f6549', 2) for i in range(1, 5)), f'<circle cx="378" cy="252" r="5" fill="{BRASS}" stroke="{INK}"/>']
for i, (x, y, r) in enumerate(((590, 182, 17), (622, 160, 15), (654, 186, 18), (690, 164, 16), (722, 188, 17), (742, 152, 13), (606, 214, 14), (672, 216, 15), (712, 222, 13))):
    b += [f'<ellipse cx="{x-14}" cy="{y+12}" rx="12" ry="7" fill="#5f8a54"/><circle cx="{x}" cy="{y}" r="{r}" fill="{("#c8455a", "#e08a92")[i%2]}"/><path d="M{x-6} {y} a6 6 0 1 1 6 6 a9 9 0 0 1 -9 -9" fill="none" stroke="#8f2438" stroke-width="2"/>']
b += [person('edmund', 334, 386, 1.14, -1, 8), person('alice', 232, 384, 1.1, 1, 20), person('oliver', 462, 382, 1.1, 1, -4), person(('dealer', dict(coat='#8f5f3a', hair='#3b2f26')), 536, 384, 1.12, 1, None), person('clara', 610, 386, 1.1, 1, 30)]
b += ['<path d="M350 352 C372 346 364 356 372 362" fill="none" stroke="#efe6d2" stroke-width="3.5"/>', f'<path d="M364 364 v9 a8 8 0 0 0 16 0 v-9" fill="none" stroke="{RED}" stroke-width="6"/>', line(364, 361, 364, 366, '#e9ecee', 6), line(380, 361, 380, 366, '#e9ecee', 6)]
save('1-roses.svg', 760, 400, b, 'A garden wall with an open green gate and roses; Oliver, William and Clara look at the roses; Edmund stands at the gate, and a string with a magnet hangs out of his pocket; Alice looks at it')

# ---- 2: two ways to the mark (3, 1)
u, ox, oy = 100, 160, 206
b = []
for i in range(-1, 5): b.append(line(ox+u*i, 16, ox+u*i, 290, SOFT, 1.6))
for j in range(-0, 2): b.append(line(20, oy-u*j, 600, oy-u*j, SOFT, 1.6))


def at(p):
    return ox+u*p[0], oy-u*p[1]


def walk(steps, d):
    p, out = (0, 0), []
    for (vx, vy), n in steps:
        q = (p[0]+n*vx, p[1]+n*vy)
        c = {T: BLUE, W: GREEN, C: RED}[(vx, vy)]
        (x1, y1), (x2, y2) = at(p), at(q)
        out.append(arrow(x1, y1+d, x2, y2+d, c, 6, 18)); p = q
    return out


b += walk(((T, 1), (W, -1)), 0)+walk(((W, -1), (W, -1), (C, 1)), 0)
b += [text(ox+92, oy-62, '1 · (2, 1)', 18, BLUE, 'end'), text(ox+250, oy-u-14, '−1 · (−1, 0)', 18, GREEN), text(ox+100, oy+30, '−2 · (−1, 0)', 18, GREEN), text(ox+264, oy-38, '1 · (1, 1)', 18, RED, 'start')]
mx, my = at((3, 1))
b += [f'<circle cx="{ox}" cy="{oy}" r="10" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><rect x="{mx+4}" y="{my-26}" width="40" height="58" rx="3" fill="{GREEN}" stroke="{INK}" stroke-width="2"/><circle cx="{mx+36}" cy="{my+4}" r="3.5" fill="{BRASS}"/>', text(mx+54, my+8, '(3, 1)', 20, INK, 'start')]
save('2-gate.svg', 620, 250, [f'<g transform="translate(0 0)">{"".join(b)}</g>'], 'Squared paper with two ways from the brass point to a green gate at (3, 1): the upper way goes (2, 1) and then one to the right; the lower way goes two to the right and then (1, 1)')

# ---- 3: three boxes
b = []


def box(x, keys):
    o = [f'<rect x="{x}" y="120" width="180" height="112" rx="8" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="{x+9}" y="129" width="162" height="94" rx="5" fill="{VELVET}"/>']
    return o+[key(x+42, 147+30*i, t, c, 6, 14) for i, (t, c) in enumerate(keys)]


def card(x, y, c=PAPER):
    return f'<rect x="{x}" y="{y}" width="52" height="34" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'+line(x+8, y+12, x+42, y+12, '#8a8578', 2)+line(x+8, y+22, x+32, y+22, '#8a8578', 2)


for x, keys in ((20, ((T, '#e9d9a6'),)), (220, ((T, '#e9d9a6'), (W, '#e9d9a6'))), (420, ((T, '#e9d9a6'), (W, '#e9d9a6'), (C, '#f0a58c')))):
    b += box(x, keys)
    n = len(keys)
    for i in range(3):
        cx = x+8+58*i
        if n == 3: b += [card(cx+2*k, 74-9*k) for k in range(6)]
        elif n == 2 or i != 1: b.append(card(cx+2, 74))
        else: b += [f'<rect x="{cx+2}" y="74" width="52" height="34" rx="3" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="5 4"/>']
save('3-boxes.svg', 620, 245, b, 'Three red velvet boxes: with one key there are cards for two doors and an empty place for the third one; with two keys there is one card for each door; with three keys there is a pile of cards for each door')

# ---- 4: four patterns
P = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))
b = []
q = 38
for i, (p, n) in enumerate(zip(P, (5, 1, 2, 1), strict=True)):
    x = 40+118*i
    b.append(text(x-14, 84, n, 24, INK))
    for f, v in enumerate(p): b += [f'<rect x="{x+q*(f%2)}" y="{38+q*(f//2)}" width="{q}" height="{q}" fill="{"#f0d48a" if v > 0 else "#5f7d97"}" stroke="{INK}" stroke-width="1.5"/>', text(x+q*(f%2)+q/2, 38+q*(f//2)+27, '+' if v > 0 else '−', 22, INK if v > 0 else PAPER)]
    b.append(text(x+94 if i < 3 else x+91, 84, '' if i < 3 else '=', 24, INK) if i == 3 else '')
for f, v in enumerate((9, 5, 3, 3)): b += [f'<rect x="{512+44*(f%2)}" y="{32+44*(f//2)}" width="44" height="44" fill="{PAPER}" stroke="{GOLD}" stroke-width="3"/>', text(534+44*(f%2), 63+44*(f//2), v, 24)]
save('4-patterns.svg', 620, 152, b, 'Four squares with four fields each, plus fields are yellow and minus fields are blue; before them stand the numbers 5, 1, 2 and 1; on the right a square with 9 and 5 at the top and 3 and 3 at the bottom')

# ---- the play, standing still
s, ox, oy = 40, 130, 190
b = ['<rect width="420" height="250" fill="#efe6d2"/>', *(line(10+s*i, 10, 10+s*i, 240, '#d8d2c2', 1.4) for i in range(11)), *(line(10, 30+s*j, 410, 30+s*j, '#d8d2c2', 1.4) for j in range(6))]
X, Y = (lambda p: ox+s*p[0]), (lambda p: oy-s*p[1])
for way, c in ((((0, 0), (2, 1), (3, 1)), BLUE), (((0, 0), (1, 0), (2, 0), (3, 1)), RED)):
    b += [arrow(X(p), Y(p), X(r), Y(r), c, 4, 12) for p, r in zip(way, way[1:], strict=False)]
b += [f'<circle cx="{ox}" cy="{oy}" r="7" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', line(X((3, 1))-9, Y((3, 1))-9, X((3, 1))+9, Y((3, 1))+9, RED, 4), line(X((3, 1))-9, Y((3, 1))+9, X((3, 1))+9, Y((3, 1))-9, RED, 4)]
for i, t in enumerate(('1, −1, 0', '0, −2, 1')): b += [f'<rect x="{318}" y="{28+44*i}" width="86" height="34" rx="4" fill="{PAPER}" stroke="{(BLUE, RED)[i]}" stroke-width="2"/>', text(361, 51+44*i, t, 16, (BLUE, RED)[i])]
save('play-still.svg', 420, 250, b, 'Squared paper with two ways to the same red mark, and beside it two cards with the numbers 1, −1, 0 and 0, −2, 1')
