"""The pictures of A1 2.5: the empty shelf at night, the exchange that is one coin short, and the two wrong exchanges that make a right one."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

PERCY = ('dealer', dict(coat='#6b7280', hair='#4b5563', h=146))


def candle(x, y, s=1.0):
    """A candle; for all four sorts (x, y) is the middle of the base."""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-34" width="12" height="34" rx="2" fill="#fdf3d0" stroke="{INK}" stroke-width="1.4"/><path d="M0 -34 V-40" stroke="{INK}" stroke-width="2"/><path d="M0 -52 C6 -45 5 -39 0 -39 C-5 -39 -6 -45 0 -52 Z" fill="{GOLD}"/></g>'


def jam(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 -26 H13 C16 -22 16 -4 13 0 H-13 C-16 -4 -16 -22 -13 -26 Z" fill="#a8324a" stroke="{INK}" stroke-width="1.4"/><rect x="-14" y="-34" width="28" height="9" rx="2" fill="#f2e6e8" stroke="{INK}" stroke-width="1.4"/><rect x="-8" y="-19" width="16" height="11" fill="#fffdf4"/></g>'


def honey(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -36 C-21 -28 -21 -6 -13 0 H13 C21 -6 21 -28 14 -36 Z" fill="#e0a02c" stroke="{INK}" stroke-width="1.4"/><rect x="-15" y="-45" width="30" height="10" rx="2" fill="#8a5a34" stroke="{INK}" stroke-width="1.4"/><path d="M-6 -24 L0 -28 L6 -24 V-16 L0 -12 L-6 -16 Z" fill="#f6d98a" stroke="{INK}"/></g>'


def nuts(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 L-12 -30 L-7 -26 L-2 -31 L4 -26 L9 -31 L13 -28 L15 0 Z" fill="#d8c39a" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-12" rx="7" ry="6" fill="#9a6434" stroke="{INK}" stroke-width="1.2"/></g>'


def basket(x, y, things=(), s=1.0):
    """A basket with straw; things stand in it from left to right."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -34 C-30 -96 30 -96 36 -34" fill="none" stroke="#7a5230" stroke-width="4"/>'
    g += ''.join(f(-27+i*54/max(1, len(things)-1), -28, .8) for i, f in enumerate(things))
    g += '<path d="M-37 -30 L-30 -40 L-24 -31 L-16 -42 L-9 -31 L-2 -40 L6 -31 L13 -42 L20 -31 L28 -40 L37 -30 Z" fill="#e2c566"/>' if not things else ''
    return g+f'<path d="M-40 -32 H40 L32 0 H-32 Z" fill="#b98a55" stroke="{INK}" stroke-width="1.5"/>{line(-37, -21, 37, -21, "#8a5f34", 2)}{line(-34, -10, 34, -10, "#8a5f34", 2)}<rect x="-13" y="-25" width="26" height="17" fill="#fffdf4" stroke="{INK}"/><circle cx="8" cy="-8" r="4" fill="{RED}"/></g>'


def sign(x, y, i, s=1.0):
    """The three lines of the label: number, weight, price."""
    if i == 0: g = ''.join(f'<rect x="{dx}" y="{dy}" width="9" height="9" fill="#cdb48a" stroke="{INK}"/>' for dx, dy in ((-11, -9), (1, -9), (-5, -20)))
    elif i == 1: g = f'<path d="M-11 0 L-9 -17 H9 L11 0 Z" fill="#59606c" stroke="{INK}"/><circle cy="-21" r="4" fill="none" stroke="#59606c" stroke-width="3"/>'
    else: g = f'<circle cy="-11" r="11" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/><circle cy="-11" r="6.5" fill="none" stroke="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# ---- 1: the shop at night
b = ['<rect width="760" height="400" fill="#5a4f42"/>', *(line(0, y, 760, y, '#50463a', 2) for y in range(70, 320, 50)), '<rect y="316" width="760" height="84" fill="#76603f"/>', *(line(0, y, 760, y, '#685436', 1.5) for y in (344, 372))]
b += ['<path d="M330 70 L170 400 H640 L430 70 Z" fill="#f6dfa0" opacity=".34"/>', line(380, 0, 380, 34, INK, 3), f'<path d="M340 72 L364 34 H396 L420 72 Z" fill="{RED}" stroke="{INK}" stroke-width="1.5"/><ellipse cx="380" cy="72" rx="40" ry="8" fill="#fff4c4" stroke="{INK}"/>']
b += [f'<path d="M20 112 L46 84 H290 L264 112 Z" fill="#8f7d66" stroke="{INK}"/><path d="M20 112 L32 99 H276 L264 112 Z" fill="#d9a864"/><rect x="20" y="112" width="244" height="12" fill="#8a5a34" stroke="{INK}"/>', line(44, 124, 44, 146, '#6b4526', 7), line(240, 124, 240, 146, '#6b4526', 7)]
b += [f'<ellipse cx="{x}" cy="106" rx="8" ry="3.4" fill="#b9853f"/>' for x in range(46, 262, 18)]+[f'<circle cx="{x}" cy="{y}" r="1.6" fill="#c9bba4"/>' for x, y in ((66, 92), (92, 88), (118, 94), (150, 89), (176, 93), (204, 88), (232, 92), (262, 90))]
b += [f'<rect x="556" y="262" width="204" height="14" fill="#8a5a34" stroke="{INK}"/><rect x="568" y="276" width="192" height="80" fill="{WOOD}" stroke="{INK}"/>', *(line(x, 276, x, 356, '#8a5a34', 2) for x in (616, 664, 712)), cat(706, 262, .8, INK, -1)]
b += [f'<rect x="592" y="250" width="34" height="13" fill="#fffdf4" stroke="{INK}"/>', candle(656, 262, .7)]
b += ['<circle cx="98" cy="216" r="40" fill="#f6dfa0" opacity=".45"/>', person('edmund', 58, 352, 1.02, 1, 62), f'<path d="M88 226 L92 206 H104 L108 226 Z" fill="#fff4c4" stroke="{INK}" stroke-width="1.4"/><path d="M92 206 C92 194 104 194 104 206" fill="none" stroke="{INK}" stroke-width="2"/>', person('abel', 536, 352, 1, -1, -20), person('alice', 330, 352, 1.02, -1, 20), person('oliver', 392, 352, 1.05, -1, -40)]
b += [f'<rect x="438" y="322" width="62" height="34" fill="#a57c4e" stroke="{INK}"/>', person(PERCY, 468, 356, .98, -1, 6), nuts(424, 254, .85)]
full = (candle, jam, jam, jam, honey)
b += [basket(150+i*60, 354, full, .72) for i in range(2)]
b += [basket(58+i*82, 394, full, .92) for i in range(3)]+[basket(328+i*82, 394, (), .92) for i in range(5)]
save('1-shelf.svg', 760, 400, b, 'A dark shop with a hanging lamp; on the wall an empty shelf with a clean stripe in front and dust behind; Edmund points at it, Alice and Oliver look, Percy eats nuts from a bag; on the floor five full baskets and five with only straw; the cat sleeps on the counter')

# ---- 2: three jars out, three things in, one coin short
b = [f'<rect width="640" height="300" fill="{PAPER}"/>', '<rect x="20" y="20" width="250" height="100" rx="12" fill="#f3e0dc"/><rect x="370" y="20" width="250" height="100" rx="12" fill="#e3edda"/>']
b += [jam(75+i*70, 100, 1.5) for i in range(3)]+[candle(435, 100, 1.4), candle(490, 100, 1.4), honey(560, 100, 1.35), arrow(286, 70, 354, 70, INK, 4, 14)]
for i, (p, q) in enumerate(((3, 3), (6, 6), (9, 8))):
    y = 170+i*48; ok = p == q
    b += [f'<rect x="20" y="{y-32}" width="600" height="42" fill="{"#fffdf4" if ok else "#f8d9cc"}" stroke="{INK if ok else RED}" stroke-width="{1 if ok else 3}"/>', sign(60, y, i, 1.05), text(145, y-2, p, 26), text(320, y-2, '=' if ok else '≠', 28, GREEN if ok else RED), text(495, y-2, q, 26)]
save('2-short.svg', 640, 300, b, 'Three jars of jam on the left, two candles and a jar of honey on the right, an arrow between them; below three lines compare number, weight and price: three equals three, six equals six, nine is not eight')

# ---- 3: two wrong exchanges and their sum
b = [f'<rect width="740" height="340" fill="{PAPER}"/>', *(sign(x, 38, i, 1.05) for i, x in enumerate((532, 602, 672)))]
rows = ((((jam,)*3, (candle, candle, honey)), ('0', '0', '−1')), (((candle,), (nuts,)), ('0', '0', '+1')), (((jam,)*3, (candle, honey, nuts)), ('0', '0', '0')))
for r, ((out, into), nums) in enumerate(rows):
    y = 62+r*92; last = r == 2
    b.append(f'<rect x="20" y="{y}" width="700" height="78" rx="10" fill="{"#e3edda" if last else "#fffdf4"}" stroke="{GREEN if last else INK}" stroke-width="{3 if last else 1}"/>')
    b += [f(80+i*52+(52 if len(out) == 1 else 0), y+66, 1.05) for i, f in enumerate(out)]+[arrow(232, y+40, 284, y+40, INK, 3.5, 12)]+[f(328+i*52+(52 if len(into) == 1 else 0), y+66, 1.05) for i, f in enumerate(into)]
    b += [text((532, 602, 672)[i], y+49, v, 27, GREEN if v == '0' else RED) for i, v in enumerate(nums)]
save('3-both.svg', 740, 340, b, 'Three rows. First: three jars of jam for two candles and a honey, with the differences nought, nought, minus one. Second: a candle for a bag of nuts, with nought, nought, plus one. Third, in green: three jars of jam for a candle, a honey and a bag of nuts, with nought three times')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{PAPER}"/>', '<path d="M40 182 C52 10 180 10 192 182" fill="none" stroke="#7a5230" stroke-width="7"/>']
b += [f(62+i*36, 174, 1) for i, f in enumerate((candle, candle, candle, candle))]+[f(50+i*33, 196, 1) for i, f in enumerate((jam, jam, jam, honey, honey))]
b += [f'<path d="M28 184 H204 L188 250 H44 Z" fill="#b98a55" stroke="{INK}" stroke-width="1.5"/>', line(34, 206, 198, 206, '#8a5f34', 3), line(39, 228, 193, 228, '#8a5f34', 3)]
b += [f'<rect x="246" y="52" width="156" height="176" fill="#fffdf4" stroke="{INK}" stroke-width="1.5"/>', *(sign(274, 102+i*52, i) for i in range(3))]
b += [text(336, 100+i*52, v, 24) for i, v in enumerate((9, 18, 25))]+[text(380, 100+i*52, v, 24, c) for i, (v, c) in enumerate((('=', GREEN), ('=', GREEN), ('≠', RED)))]
b += [f'<circle cx="{x}" cy="272" r="15" fill="#fffdf4" stroke="{BLUE}" stroke-width="2.5"/>'+text(x, 280, v, 24, BLUE) for x, v in ((70, '−'), (120, '+'), (300, '−'), (350, '+'))]
save('play-still.svg', 420, 300, b, 'A basket with four candles, three jars of jam and two jars of honey, beside it a label with three lines: number nine and weight eighteen agree, the price twenty-five does not')
