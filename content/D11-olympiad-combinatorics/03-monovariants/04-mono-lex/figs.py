"""The pictures of D11 3.4. The numbers of the evening are the ones of sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, cat, line, person, save, text
from sums import LOADS, evening

WOOD, DARK = '#b98a55', '#6b4526'
APPLE, NUT, PEA = '#b04a5a', '#a9793f', '#5f8f6b'


def sweeper(x, y, s=1.0, look=1):
    """The woman who sweeps up: broad, in an apron and felt slippers, with a broom that is taller than she is."""
    g = f'<path d="M34 4 V-168" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/><path d="M20 -2 L26 -30 H42 L50 -2 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/><path d="M29 -4 L31 -26 M36 -4 V-26 M43 -4 L39 -26" stroke="{DARK}" stroke-width="1.6"/>'
    g += '<path d="M-22 -2 H-2 M4 -2 H24" stroke="#8a8f8a" stroke-width="9" stroke-linecap="round"/>'
    g += f'<path d="M-20 -98 H20 C34 -70 34 -34 30 -12 H-30 C-34 -34 -34 -70 -20 -98 Z" fill="#6f7f5a" stroke="{INK}" stroke-width="1.6"/><path d="M-6 -92 H20 L26 -22 H-8 Z" fill="#f3ecd9"/>'
    g += f'<path d="M10 -86 L34 -72" stroke="{PAPER}" stroke-width="14" stroke-linecap="round"/><path d="M10 -86 L34 -72" stroke="#6f7f5a" stroke-width="11" stroke-linecap="round"/><circle cx="35" cy="-72" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="2" cy="-116" r="18" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/><path d="M-17 -112 C-22 -140 16 -146 21 -122 C8 -128 -6 -128 -17 -112 Z" fill="#b9b3a8"/><circle cx="-8" cy="-138" r="8" fill="#b9b3a8"/><circle cx="7" cy="-116" r="1.9" fill="{INK}"/><circle cx="15" cy="-116" r="1.9" fill="{INK}"/><path d="M7 -106 h8" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def gutter(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{DARK}" stroke-width="13" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#d9b27a" stroke-width="8" stroke-linecap="round"/>'


def ball(x, y, r, c): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.25:.1f}" fill="#fff" opacity=".8"/>'


def bag(x, y, s=1.0):
    """The leather bag on its hook, with a hole in the bottom."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -76 V-60" stroke="{INK}" stroke-width="4"/><path d="M-22 -56 C-44 -20 -34 26 -8 34 H8 C34 26 44 -20 22 -56 Z" fill="#a0693a" stroke="{INK}" stroke-width="2.6"/><path d="M-26 -56 C-14 -46 14 -46 26 -56 C14 -66 -14 -66 -26 -56 Z" fill="#5a3a22" stroke="{INK}" stroke-width="2.2"/><path d="M-20 -34 C-8 -28 8 -28 20 -34" fill="none" stroke="#5a3a22" stroke-width="3"/><ellipse cx="0" cy="34" rx="9" ry="4" fill="{INK}"/></g>'


def shoes(x, y): return ''.join(f'<path transform="translate({x+26*k} {y})" d="M0 0 V-14 H11 C13 -7 22 -8 23 0 Z" fill="#7a3b2e" stroke="{INK}" stroke-width="1.8"/>' for k in (0, 1))


def sitting(x, y, s=1.0):
    """The sweeper on the bench, with her hands on her knees."""
    g = f'<path d="M-2 -4 V34 M20 -4 V34" stroke="#5c6a4b" stroke-width="13"/><path d="M-10 40 H8 M14 40 H32" stroke="#8a8f8a" stroke-width="9" stroke-linecap="round"/><path d="M-24 0 C-32 -34 -26 -62 -16 -76 H18 C26 -62 28 -30 34 -4 V8 H-24 Z" fill="#6f7f5a" stroke="{INK}" stroke-width="1.6"/><path d="M-2 -70 H17 L31 4 H-4 Z" fill="#f3ecd9"/>'
    g += f'<path d="M4 -62 L20 -10" stroke="{PAPER}" stroke-width="13" stroke-linecap="round"/><path d="M4 -62 L20 -10" stroke="#6f7f5a" stroke-width="10" stroke-linecap="round"/><circle cx="21" cy="-7" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="2" cy="-94" r="18" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/><path d="M-17 -90 C-22 -118 16 -124 21 -100 C8 -106 -6 -106 -17 -90 Z" fill="#b9b3a8"/><circle cx="-8" cy="-116" r="8" fill="#b9b3a8"/><circle cx="7" cy="-92" r="1.9" fill="{INK}"/><circle cx="15" cy="-92" r="1.9" fill="{INK}"/><path d="M7 -82 q4 -3 8 0" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def peas(pts): return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{PEA}" stroke="{INK}" stroke-width="1"/>' for x, y in pts)


def open_bag(x, y, s, inside):
    """The bag cut open: one sees what lies in it."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -92 V-62" stroke="{INK}" stroke-width="4"/><path d="M-26 -60 C-54 -20 -42 34 -9 46 H9 C42 34 54 -20 26 -60 Z" fill="#f0dcc0" stroke="#a0693a" stroke-width="7"/>{inside}<path d="M-30 -60 C-14 -50 14 -50 30 -60 C14 -71 -14 -71 -30 -60 Z" fill="#5a3a22" stroke="{INK}" stroke-width="2"/><path d="M-8 47 H8" stroke="{INK}" stroke-width="5"/></g>'


def flaps(x, y, nums, mark, s=1.0):
    """Three numbers side by side on flaps, as on an old clock. The one with the index mark is gold."""
    g = ''
    for i, v in enumerate(nums):
        w = 62 if i < 2 else 112; a = x+(0, 72, 144)[i]
        g += f'<rect x="{a}" y="{y}" width="{w}" height="50" rx="7" fill="{"#f4cf63" if i == mark else "#33403c"}" stroke="{INK}" stroke-width="2.4"/><path d="M{a} {y+25} H{a+w}" stroke="{"#b98a12" if i == mark else "#1f2825"}" stroke-width="1.6"/>'+text(a+w/2, y+36, v, 31, INK if i == mark else '#fff')
    return g


if __name__ == '__main__':
    E = evening()
    # ---- 1: the bag at nine
    b = ['<rect width="800" height="470" fill="#e9dcc4"/><path d="M0 366 H800 V470 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (398, 434)), gutter(20, 40, 250, 66), gutter(560, 60, 790, 34)]
    b += [ball(90, 36, 11, '#4f7f9b'), ball(180, 50, 7, '#d9a41c'), ball(640, 40, 10, '#8c5a78')]
    b += [line(318, 40, 318, 60, INK, 5), line(180, 40, 470, 40, '#8a6a48', 11), open_bag(318, 152, 1.62, ball(-14, -26, 13, NUT)+ball(14, -22, 13, NUT)+peas([(-24+8*i+4*(j % 2), -4+8*j) for j in range(5) for i in range(7 if j < 4 else 5) if abs(-24+8*i+4*(j % 2)) < 32-4*max(0, j-2)]))]
    b += [peas([(318, 246), (318, 290), (318, 340)]), ball(258, 424, 25, APPLE), text(258, 432, 3, 24, '#fff'), ball(368, 412, 15, NUT), text(368, 418, 2, 18, '#fff')]
    b += [f'<path d="M448 440 L470 90 M500 440 L486 90 M451 390 H497 M454 340 H495 M457 290 H493 M460 240 H491 M463 190 H489" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>', person('oliver', 476, 246, 1.24, -1, 60)]
    for x, w, c, lab, n in ((566, 62, APPLE, 3, 4), (642, 62, NUT, 2, 7), (718, 76, PEA, 1, 0)):
        top = ''.join(ball(x-w*.34+(w*.68)*i/(n-1), 338-(6 if i % 2 else 0), 13 if lab == 3 else 8, c) for i in range(n)) if n else peas([(x-32+7.2*i, 338-(5 if i % 2 else 0)) for i in range(10)])
        b += [top, f'<path d="M{x-w/2} 342 H{x+w/2} L{x+w/2-7} 412 H{x-w/2+7} Z" fill="{WOOD}" stroke="{DARK}" stroke-width="3"/>', text(x, 390, lab, 32, '#fff')]
    b += [sweeper(84, 446, 1.2, 1), person('alice', 184, 450, 1.32, 1, 30), cat(560, 456, .85)]
    save('4-bag.svg', 800, 470, b, 'An open leather bag hangs from a beam. Two balls as large as walnuts lie at the top, many peas below them, and peas fall out of the hole one after the other. On the floor lie a ball as large as an apple with a 3 and one as large as a walnut with a 2. Oliver stands on a ladder. Beside him are three baskets with the numbers 3, 2 and 1. The sweeper, Alice and Euclid look on')

    # ---- 2: the three numbers, line by line
    rows = [(1, 0, 0), *(x for *_, x in E)]; cut = rows.index((0, 1, LOADS[1]))
    show = [rows[0], rows[1], rows[2], rows[3], rows[4], None, rows[cut-1], rows[cut], rows[cut+1]]
    b = [f'<rect width="560" height="604" fill="{PAPER}"/>', ball(171, 34, 20, APPLE), ball(243, 34, 13, NUT), peas([(330, 38)])]
    y, old = 64, None
    for r in show:
        if r is None: b += [*(f'<circle cx="280" cy="{y+8+13*i}" r="3" fill="{INK}"/>' for i in range(3))]; y += 48; old = None; continue
        b += [flaps(140, y, r, -1 if old is None else next(i for i in range(3) if r[i] != old[i]))]; y += 59; old = r
    save('4-lines.svg', 560, 604, b, 'Three numbers side by side for the apples, the walnuts and the peas, one line for each second: 1, 0, 0, then 0, 3, 0, then 0, 2, 900, then 0, 2, 899, then 0, 2, 898, and later 0, 2, 0, then 0, 1, 2100, then 0, 1, 2099. The first number that changes is gold in each line')

    # ---- 3: the columns of the evening
    b = ['<rect width="780" height="500" fill="#f7f0df"/>', line(60, 440, 740, 440, INK, 3)]
    X, U = {3: 130, 2: 300, 1: 470, 0: 640}, 370/LOADS[2]
    tops = {3: 0, 2: LOADS[0], 1: LOADS[1], 0: LOADS[2]}
    for w, x in X.items():
        b += [ball(x+(i-(w-1)/2)*30, 470, 12, NUT) for i in range(w)]
        if tops[w]: b += [f'<rect x="{x-22}" y="{440-U*tops[w]:.1f}" width="44" height="{U*tops[w]:.1f}" fill="#cfe0c4" stroke="{PEA}" stroke-width="2.6"/>', f'<path d="M{x} {440-U*tops[w]+8:.1f} V432 M{x-8} 421 L{x} 433 L{x+8} 421" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>', text(x-(18 if w == 1 else 6), 440-U*tops[w]-12, tops[w], 25, INK)]
        else: b += [f'<circle cx="{x}" cy="440" r="7" fill="{BLUE}"/>']
        if w: q = 440-U*tops[w-1]; b += [f'<path d="M{x+(0 if w == 3 else 6)} 430 C{x+50} {min(q, 400)-20:.1f} {x+90} {q-6:.1f} {x+138} {q+2:.1f}" fill="none" stroke="{RED}" stroke-width="3.4" stroke-dasharray="9 6"/>', f'<path d="M{x+128} {q-7:.1f} L{x+142} {q+3:.1f} L{x+126} {q+9:.1f}" fill="none" stroke="{RED}" stroke-width="3.4"/>']
    for w, h in ((3, '9:00'), (2, '9:15'), (1, '9:50'), (0, '0:20')): b += [text(X[w]+(58 if w else 66), 432, h, 21, '#6b5a45')]
    save('4-stairs.svg', 780, 500, b, 'Four columns for three, two, one and no walnuts. The peas go down in each column, and then a dashed line jumps to the next column on the right side: to 900, to 2100 and to 9000. The changes are at 9:00, 9:15 and 9:50, and the last column ends at 0:20')

    # ---- 4: ten o'clock
    b = ['<rect width="800" height="440" fill="#e2d2b6"/><path d="M0 336 H800 V440 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (368, 404)), gutter(300, 40, 560, 74), ball(420, 48, 9, '#4f7f9b')]
    b += [f'<rect x="28" y="106" width="104" height="230" fill="#7c5a3a" stroke="{INK}" stroke-width="2.4"/><rect x="37" y="116" width="86" height="220" fill="#22304d"/><circle cx="62" cy="152" r="3" fill="#fff"/><circle cx="102" cy="138" r="2" fill="#fff"/><path d="M37 272 C64 264 90 280 123 272 V336 H37 Z" fill="#3f5a7a"/>']
    b += [f'<circle cx="214" cy="112" r="40" fill="#fffaf0" stroke="{DARK}" stroke-width="6"/><path d="M214 112 V80 M214 112 L195 101" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>', *(f'<path d="M214 78 V84" transform="rotate({30*i} 214 112)" stroke="{INK}" stroke-width="2.4"/>' for i in range(12))]
    b += [f'<path d="M150 350 H312 M164 352 V396 M298 352 V396" stroke="{DARK}" stroke-width="9" stroke-linecap="round"/>', sitting(262, 352, 1.22), shoes(168, 344)]
    b += [bag(640, 178, 1.9), peas([(640, 262), (640, 304), (640, 346)]), peas([(572+150*(.7548777*i % 1), 372+54*(.5698403*i % 1)) for i in range(34)]), peas([(410+84*(.7548777*i % 1), 396+34*(.5698403*i % 1)) for i in range(12)])]
    b += [f'<path d="M518 232 L440 404" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/><path d="M446 386 L418 398 L432 420 L464 408 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/>', person('oliver', 520, 420, 1.35, -1, 20), person('alice', 372, 424, 1.35, -1, 10)]
    save('4-broom.svg', 800, 440, b, 'Ten o clock. The sweeper sits on a bench beside her shoes. Alice stands in front of her. Oliver sweeps with a broom that is taller than he is. From the fat leather bag one pea falls after the other, and the floor is full of peas')

    # ---- the still picture of the play
    b = [f'<rect x="4" y="4" width="410" height="304" rx="8" fill="#f7f0df" stroke="{DARK}" stroke-width="3"/>', open_bag(108, 160, 1.7, ball(-14, 6, 13, NUT)+ball(14, 8, 13, NUT)+ball(0, -18, 13, NUT)+peas([(-16+8*i, 28) for i in range(5)]))]
    b += [ball(250, 62, 22, APPLE), ball(250, 148, 15, NUT), ball(250, 230, 8, PEA)]
    for i, v in enumerate((0, 3, 5)): b += [f'<rect x="296" y="{34+84*i}" width="100" height="56" rx="7" fill="{"#f4cf63" if i == 0 else "#33403c"}" stroke="{INK}" stroke-width="2.4"/>', text(346, 74+84*i, v, 34, INK if i == 0 else '#fff')]
    save('play-still.svg', 418, 312, b, 'The open bag with three walnuts and five peas, and beside it the three numbers 0, 3 and 5')
