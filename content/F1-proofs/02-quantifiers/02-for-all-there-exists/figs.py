"""The pictures of F1 2.2. The hours and the staircases are the ones of sums.py."""
from math import cos, radians, sin

from kit import GOLD, INK, PAPER, WOOD, cat, line, person, save, text

SKY, ROAD, STONE, LIT = '#e4ecef', '#cbbfa6', '#8d8a82', '#ffd36b'
WALLS = ['#e9cfae', '#d9b7a0', '#cfd5c0', '#e6d9b8', '#c9c4d4']
DOORS = ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']


def door(x, y, w, h, c, s=None, lit=False):
    """A door on hinges; (x, y) is the left end of its sill."""
    g = f'<rect x="{x-3}" y="{y-h-3}" width="{w+6}" height="{h+3}" fill="{PAPER}" stroke="{INK}"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{LIT if lit else c}" stroke="{INK}"/>'
    g += ''.join(f'<rect x="{x-2}" y="{y-h*k-3:.1f}" width="6" height="6" fill="{INK}"/>' for k in (.82, .2))+f'<circle cx="{x+w-6}" cy="{y-h*.45:.1f}" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width=".6"/>'
    return g+(text(x+w/2, y-h*.62, s, 14 if w < 40 else 17 if len(s) > 2 else 20, INK if lit else PAPER) if s is not None else '')


def paper(x, y, turn=0):
    """A signed paper with lines of writing."""
    g = f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-15" y="-20" width="30" height="40" fill="#fff" stroke="{INK}"/>'
    return g+''.join(line(-10, k, 10 if k < 6 else 2, k, '#8a8678', 1.6) for k in (-12, -5, 2, 9))+'<path d="M-9 15 q4 -5 7 0 t8 -1" fill="none" stroke="#1d4ed8" stroke-width="1.6"/></g>'


def kennax(x, y, s=1.0, look=1, arm=None):
    """The locksmith: a dark green dress, a leather apron, black hands and three files in the belt."""
    g = person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{k} -62 l2 -18" stroke="#c9cdd2" stroke-width="2.6"/><path d="M{k} -62 l-1 8" stroke="{WOOD}" stroke-width="4"/>' for k in (-9, -4, 1))+f'<path d="M-15 -60 L15 -60" stroke="{INK}" stroke-width="3"/></g>'


def mayor(x, y, s=1.0, look=1, arm=None, lean=7):
    """The mayor: a wine red coat, a chain, and a pocket full of keys that pulls to one side."""
    g = person(('abel', dict(h=132, coat='#8f2f3f', hair='#7d5a3c')), 0, 0, 1, 1, arm)
    g += f'<path d="M-9 -94 Q1 -66 11 -94" fill="none" stroke="{GOLD}" stroke-width="3.4"/><circle cx="1" cy="-78" r="5" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    if lean: g += f'<path d="M-26 -46 L-10 -46 L-7 -16 C-10 -8 -25 -8 -28 -16 Z" fill="#6f2230" stroke="{INK}"/>'+''.join(f'<path d="M{k} -46 v-7" stroke="{GOLD}" stroke-width="2.4"/><circle cx="{k}" cy="-56" r="3.4" fill="none" stroke="{GOLD}" stroke-width="2"/>' for k in (-24, -18, -12))
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate({-lean})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def key(x, y, teeth, s=1.0, turn=0, c=GOLD):
    """A key that lies with its ring at (x, y); the three teeth have heights from 1 to 5."""
    g = f'<circle cx="0" cy="0" r="9" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="4.6"/><rect x="11" y="-3" width="52" height="6" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<rect x="{31+i*11}" y="2" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def bucket(x, y, s=1.0):
    """A bucket full of keys; (x, y) is the middle of its base."""
    g = ''.join(key(a, -34+b, t, .5, r) for a, b, t, r in ((-12, 0, (2, 4, 1), -70), (0, -4, (3, 1, 5), -95), (11, 0, (5, 2, 2), -110), (-4, 2, (1, 3, 4), -50), (6, 2, (4, 4, 2), -130)))
    g += f'<path d="M-22 -36 L22 -36 L16 0 L-16 0 Z" fill="#8f979c" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -26 H20 M-17 -8 H17" stroke="#6d757a" stroke-width="2"/><path d="M-21 -34 C-18 -70 18 -70 21 -34" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# ---- 1: one minute past eight
b = [f'<rect width="760" height="380" fill="{SKY}"/>', f'<path d="M0 296 H760 V380 H0 Z" fill="{ROAD}"/>']
for x0, w, h, k in ((0, 250, 240, 0), (250, 236, 214, 2), (486, 274, 232, 1)):
    b += [f'<rect x="{x0}" y="{296-h}" width="{w}" height="{h}" fill="{WALLS[k]}" stroke="{INK}"/>', f'<path d="M{x0-6} {296-h} L{x0+w/2} {296-h-44} L{x0+w+6} {296-h} Z" fill="#b4533a" stroke="{INK}"/>']
b += ['<rect x="52" y="118" width="104" height="178" fill="#4c453d" stroke="#3b3a36" stroke-width="2"/>', '<path d="M52 118 L14 104 V312 L52 296 Z" fill="#7a4a2b" stroke="#3b3a36" stroke-width="2"/>', text(33, 172, '1', 30, PAPER)]
b += [person(('dealer', dict(h=140, coat='#f3ecd9', hair='#6b4a2f')), 104, 296, 1.1, 1), '<path d="M94 176 q-3 16 6 22 q12 8 20 -2 q5 -8 2 -18 q-7 8 -14 4 q-8 4 -14 -6 Z" fill="#fff" stroke="#b9c4ca"/>']
b += [door(268+i*72, 296, 48, 118, DOORS[i+1], str(i+2)) for i in range(3)]
b += [f'<rect x="524" y="120" width="104" height="92" fill="#4c453d" stroke="{INK}" stroke-width="2"/>', *(line(x, 120, x, 212, GOLD, 4) for x in (550, 576, 602)), f'<rect x="512" y="210" width="128" height="10" fill="{WOOD}" stroke="{INK}"/>']
b += [f'<rect x="646" y="112" width="74" height="96" fill="#fff" stroke="{INK}"/>']+[line(656, 134+k*36+d, 708-(d and 18), 134+k*36+d, '#8a8678', 2.4) for k in range(2) for d in (0, 11)]
b += [f'<circle cx="684" cy="76" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', line(684, 76, 684+10*sin(radians(240.5)), 76-10*cos(radians(240.5)), INK, 4), line(684, 76, 684+17*sin(radians(6)), 76-17*cos(radians(6)), INK, 2.4)]
b += [person('alice', 206, 360, 1.3, -1, 40), '<path d="M168 248 l-3 -32 q-1 -7 5 -7 q6 0 5 7 l-2 26" fill="none" stroke="#26211f" stroke-width="2.6"/>']
b += [person('oliver', 330, 362, 1.3, -1, 10), kennax(476, 366, 1.28, -1, -40), bucket(414, 368, 1.1), bucket(536, 368, 1.1), cat(620, 366, .95, look=-1)]
save('1-hairpin.svg', 760, 380, b, 'Door 1 is open and a man with shaving foam on his chin looks out; Alice holds up a bent hairpin; Oliver and the locksmith stand with two buckets of keys in front of doors 2, 3 and 4; the clock on the wall shows one minute past eight')

# ---- 2: six doors in each hour
b = [f'<rect width="640" height="470" fill="{PAPER}"/>']
for r in range(10):
    y = 52+r*44
    b.append(f'<rect x="74" y="{y-38}" width="536" height="42" rx="4" fill="{WALLS[(3, 2)[r % 2]]}"/>')
    b += [f'<circle cx="42" cy="{y-17}" r="17" fill="#fff" stroke="{INK}" stroke-width="2"/>', line(42, y-17, 42+8.5*sin(radians(30*(8+r))), y-17-8.5*cos(radians(30*(8+r))), INK, 3.4), line(42, y-17, 42, y-30, INK, 2)]
    for c in range(6):
        d = r*6+c+1; x = 92+c*88
        b.append(door(x, y+2, 26, 34, DOORS[d*5 % 6], str(d), d < 60))
        b.append(f'<path d="M{x+38} {y-16} l7 8 l13 -18" fill="none" stroke="#4d7c5a" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>' if d < 60 else text(x+48, y-6, '?', 30, '#c2410c'))
save('2-hours.svg', 640, 470, b, 'Ten rows of six doors with the numbers 1 to 60; in front of each row a clock, from eight to five; the first fifty-nine doors are bright and have a green tick, and door 60 is dark and has a question mark')

# ---- 3: bricks
b = [f'<rect width="700" height="390" fill="{WALLS[4]}"/>', f'<rect y="340" width="700" height="50" fill="{ROAD}"/>']
b += ['<rect x="276" y="44" width="156" height="298" fill="#5a4632" stroke="#3b3a36" stroke-width="2"/><rect x="290" y="58" width="128" height="284" fill="#8f3f2b"/>']
for r in range(12):
    for c in range(4):
        x, w = 290+c*43-(21 if r % 2 else 0), 40
        x1, x2 = max(290, x), min(418, x+w)
        if x2 > x1: b.append(f'<rect x="{x1+1}" y="{59+r*23.6:.1f}" width="{x2-x1-1}" height="21" fill="{("#b4593f", "#a84e36", "#bd6548")[(r*3+c) % 3]}"/>')
b += [line(386, 58, 386, 122, '#eee', 1.2), f'<ellipse cx="386" cy="130" rx="6" ry="8" fill="{INK}"/>']+[f'<path d="M386 {128+k} q{s*12} -9 {s*16} {5+k}" fill="none" stroke="{INK}" stroke-width="1.6"/>' for s in (-1, 1) for k in (-2, 2, 6)]
b += ['<path d="M432 44 L642 14 V376 L432 342 Z" fill="#4e6b52" stroke="#3b3a36" stroke-width="2"/>', '<path d="M452 60 L622 38 V188 L452 180 Z M452 198 L622 208 V354 L452 326 Z" fill="none" stroke="#3a5240" stroke-width="3"/>', f'<circle cx="628" cy="200" r="6" fill="{GOLD}" stroke="{INK}"/>']


def scrawl(x, y, n):
    """Chalk writing that nobody can read: n small slanting strokes."""
    return f'<path d="M{x} {y} '+' '.join(f'q4 {(-11, -6, -13, -7)[k % 4]} 6 {(-1, 0, 1, 0)[k % 4]} t5 0' for k in range(n))+'" fill="none" stroke="#f3efe4" stroke-width="2.2" stroke-linecap="round"/>'


b += [scrawl(462, 90, 4), scrawl(520, 84, 7), scrawl(470, 120, 6), text(566, 112, 'p', 30, '#f3efe4', extra='font-style="italic"'), line(548, 121, 586, 119, '#f3efe4', 2.4), text(566, 144, 'q', 30, '#f3efe4', extra='font-style="italic"'), scrawl(468, 164, 5), scrawl(530, 166, 7)]
b += [person('oliver', 216, 374, 1.4, 1, 8), key(268, 256, (2, 1, 4), .8, 0), kennax(98, 376, 1.4, 1, -30), person('alice', 640, 382, 1.35, -1, 46), f'<rect x="590" y="232" width="24" height="32" fill="{PAPER}" stroke="{INK}" transform="rotate(-10 602 248)"/>']
b.append(f'<path d="M250 376 q2 -10 12 -10 l14 5 q8 1 8 7 h-34 Z" fill="{WOOD}" stroke="{INK}"/>')
save('3-bricks.svg', 700, 390, b, 'An open door with a brick wall right behind it and a spider on the bricks; on the inside of the door there is a line in chalk with a p above a q; Oliver holds a key and one shoe lies beside him, Kennax looks on, and Alice writes the line into her notebook')

# ---- 4: the staircases
b, x0, u = [], 26, 34
for n in (2, 3, 5):
    top = 220-n*u
    for r in range(n):
        for c in range(n+1): b.append(f'<rect x="{x0+c*u}" y="{top+r*u}" width="{u}" height="{u}" fill="{"#5b86b8" if c <= r else LIT}" stroke="{INK}" stroke-width="1.3"/>')
    b.append(f'<path d="M{x0+u} {top} '+' '.join(f'V{top+(r+1)*u} H{x0+(r+2)*u}' for r in range(n-1))+f' V{220}" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(text(x0+(n+1)*u/2, 250, f'{n} · {n+1} = {n*(n+1)}', 20))
    x0 += (n+1)*u+52
save('4-stairs.svg', x0-26, 268, b, 'Three rectangles of squares, 2 by 3, 3 by 4 and 5 by 6; a thick line of steps cuts each one into a blue staircase and an equal yellow one')

# ---- the play, standing still
b = ['<rect width="420" height="170" fill="#e9e2d0"/><rect y="136" width="420" height="34" fill="#b9b1a0"/>']
for i in range(8):
    x = 11+i*51
    b.append(door(x, 136, 42, 98, '#7a4a2b', str(i+1)) if i not in (1, 4) else f'<rect x="{x}" y="38" width="42" height="98" fill="#2c2824" stroke="{INK}"/>')
b += [f'<rect x="62" y="38" width="42" height="98" fill="{LIT}" stroke="{INK}"/>', cat(83, 134, .62)]
b += [f'<rect x="{216+(r % 2)*0+c*21}" y="{39+r*12.2:.1f}" width="{19}" height="10.6" fill="#b4593f"/>' for r in range(8) for c in range(2)]
save('play-still.svg', 420, 170, b, 'Eight doors, and two of them are open; behind the second sits a cat in the light, and behind the fifth there are bricks')
