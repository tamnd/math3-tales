"""The pictures of A1 2.2: the three suspects in the lamplight, the two notes and Oliver's staircase."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

WALL, FLOOR = '#efe2c8', '#a98a63'
SUGAR, SALT, COFFEE = '#86aee0', '#f4f1e8', '#8a5a34'
PERCY = ('dealer', dict(coat='#6b7280', hair='#4b5563', h=146))


def sack(x, y, s=1.0, c='#cdb48a', mark=''):
    """A full sack; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 C-40 -24 -34 -54 -12 -66 L-16 -78 L16 -78 L12 -66 C34 -54 40 -24 30 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M-13 -66 H13" stroke="#7a4a2b" stroke-width="4"/>{mark}</g>')


def chair(x, y):
    return ''.join(line(x+d, y, x+d, y+34, INK, 4) for d in (-26, 26))+f'<rect x="{x-32}" y="{y-6}" width="64" height="9" rx="2" fill="{WOOD}" stroke="{INK}"/>'


# ---- 1: everybody in one room
b = ['<rect width="760" height="400" fill="#4c4337"/>', *(line(0, y, 760, y, '#443b30', 2) for y in range(80, 330, 50)), '<rect y="330" width="760" height="70" fill="#6d5840"/>', *(line(0, y, 760, y, '#5f4c36', 1.5) for y in (352, 376))]
b += ['<path d="M330 88 L168 372 H632 L470 88 Z" fill="#f6dfa0" opacity=".55"/><ellipse cx="400" cy="366" rx="236" ry="24" fill="#f6dfa0" opacity=".7"/>']
b += [line(400, 0, 400, 44, INK, 3), f'<path d="M352 90 L380 44 H420 L448 90 Z" fill="{RED}" stroke="{INK}" stroke-width="1.5"/><ellipse cx="400" cy="90" rx="48" ry="9" fill="#fff4c4" stroke="{INK}"/>']
for x, c, n in ((292, SUGAR, 'x'), (400, SALT, 'y'), (508, COFFEE, 'z')):
    b += [chair(x, 338), sack(x, 332, 1.02, c), f'<rect x="{x-17}" y="{284}" width="34" height="30" fill="{PAPER}" stroke="{INK}"/>', text(x, 305, n, 21, INK, 'middle', 'font-style="italic"')]
b += [sack(66, 384, 1.1), f'<g transform="translate(66 294)"><path d="M-30 0 C-20 -9 -8 -8 0 -2 C8 -8 20 -9 30 0 V7 H-30 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>{line(0, -2, 0, 7, INK, 1.3)}<path d="M2 -3 C6 -16 14 -20 22 -20 C14 -14 10 -8 12 -6" fill="#fffdf4" stroke="{INK}" stroke-width="1.2"/></g>']
b += [person(PERCY, 172, 392, 1.05, 1, 6), person('alice', 588, 392, 1.05, -1, -30), person('oliver', 652, 392, 1.05, -1, -70), person('edmund', 714, 392, 1.05, -1, 60)]
save('1-room.svg', 760, 400, b, 'A dark room with one hanging lamp; in its light three sacks sit on three chairs; the inspector in a grey coat questions them, Alice, Oliver and Edmund stand behind; an open book lies on a sack and one of its pages is turning')

# ---- 2: the two notes
b = []
for y, total in ((104, 12), (224, 17)):
    b += [f'<rect x="20" y="{y-84}" width="520" height="104" fill="#fffdf4" stroke="{INK}" stroke-width="1.5"/>', text(500, y-24, total, 34)]
    b += [text(446, y-25, '=', 28)]
b += [sack(144, 108, .9, SUGAR), sack(80, 228, .9, SUGAR), sack(144, 228, .9, SUGAR)]
for x, c in ((272, SALT), (360, COFFEE)):
    b += [sack(x, 108, .9, c), sack(x, 228, .9, c), f'<rect x="{x-38}" y="28" width="76" height="208" rx="20" fill="#9a958a" opacity=".52"/>', line(x-26, 200, x+26, 64, RED, 5), line(x-26, 64, x+26, 200, RED, 5)]
b += [f'<circle cx="80" cy="192" r="46" fill="none" stroke="{GREEN}" stroke-width="4"/>', arrow(80, 246, 80, 286, GREEN, 4, 12)]
b += [sack(80, 366, .9, SUGAR), text(272, 346, '17 − 12 = 5', 30, GREEN), text(138, 344, '=', 28)]
save('2-twice.svg', 560, 384, b, 'Two notes under each other: one blue, one white and one brown sack make twelve, two blue, one white and one brown make seventeen; the white and the brown pairs are crossed out; one blue sack is left, and it weighs five')

# ---- 3: the staircase
b = [f'<rect width="620" height="390" fill="{PAPER}"/>']
steps = [(20, 120, [(SUGAR, 'x'), (SALT, 'y'), (COFFEE, 'z')], 12), (220, 220, [(SALT, 'y'), (COFFEE, 'z')], 7), (400, 320, [(COFFEE, 'z')], 4)]
light = ['#8b8272', '#cdbd90', '#fbe9a9']
for (x, y, _, _), c in zip(steps, light, strict=True): b.append(f'<rect x="{x}" y="{y}" width="{600-x}" height="{370-y}" fill="{c}" stroke="{INK}" stroke-width="2"/>')
for x, y, row, total in steps:
    for i, (c, n) in enumerate(row):
        cx = x+30+i*56; b += [sack(cx, y-1, .58, c), text(cx, y+26, n, 19, INK, 'middle', 'font-style="italic"')]
        if i: b.append(text(cx-28, y+25, '+', 17))
    b.append(text(x+30+len(row)*56-24, y+26, f'= {total}', 19, INK, 'start'))
b += [person('oliver', 560, 320, .82, -1, 40), f'<circle cx="531" cy="243" r="22" fill="#fff4b8" opacity=".9"/><rect x="524" y="234" width="14" height="19" rx="3" fill="{GOLD}" stroke="{INK}"/>']
b += [f'<path d="M516 210 C500 140 440 92 350 88" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 11"/>', arrow(350, 88, 330, 89, GREEN, 5, 14)]
b += [text(456, 74, '5, 3, 4', 26, GREEN)]
save('3-stairs.svg', 620, 390, b, 'Three steps going down to the right: on the first stand three sacks x, y and z that make twelve, on the second y and z that make seven, on the lowest only z that makes four; Oliver stands at the bottom with a lamp and the light goes up')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{PAPER}"/>']
for y, n, m, t in ((62, 1, 1, 7), (134, 2, 3, 18)):
    b += [sack(40+i*32, y, .52, SALT) for i in range(n)]+[sack(164+i*32, y, .52, COFFEE) for i in range(m)]+[text(340, y-12, f'= {t}', 24)]
b += [line(20, 150, 400, 150, INK, 2), '<circle cx="164" cy="190" r="36" fill="#f6dfa0"/>', sack(164, 212, .52, COFFEE), text(340, 200, '= 4', 24, GREEN)]
b += [line(60, y, 360, y, SOFT, 5)+f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="{INK}"/>' for y, x, c in ((248, 135, BLUE), (280, 210, GOLD))]
save('play-still.svg', 420, 300, b, 'One white and one brown sack make seven, two white and three brown make eighteen; below the line one brown sack is left in the light, and it weighs four; two sliders')
