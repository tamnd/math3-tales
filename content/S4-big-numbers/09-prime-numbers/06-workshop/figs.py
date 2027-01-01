"""The pictures of the workshop of S4 chapter 9: the whole blanket before the bet, the board in the middle of a game, the narrow blanket, six bundles, the cards with holes, and two scarves tied together.
"""
# ruff: noqa: E501
from lighthouse import CREAM, DARK, INK, WOOD, rectangle, square
from sheet import Sheet, both

RED, BROWN, BLUE2 = '#b0302a', '#8a5a2b', '#3f78b5'
NIGHT, SEAM, PASTEL = '#2c3654', '#a39a8c', ('#f0b9b4', '#b5d2e6', '#f4dd98', '#bfe0c8', '#d5c5e4')
BUNDLES, ONE_WAY, GAME = (15, 17, 21, 23, 27, 29), ((2, 3), (2, 7)), {13: (BLUE2, 2), 45: (BLUE2, 1), 24: (BROWN, 1), 31: (BROWN, 2), 66: (BROWN, 1), 51: (BLUE2, 1)}


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


assert all((prime(n) and k == 2) or (not prime(n) and k == 1) for n, (_, k) in GAME.items()) and 43 not in GAME and 34 not in GAME
assert [n for n in BUNDLES if prime(n)] == [17, 23, 29]

TEXT = {
    'en': dict(blanket='The blanket with the numbers 2 to 100; 57, 59, 87 and 89 have a red frame, and below it wait four moths with the numbers 2, 3, 5 and 7', game='The board of Nell with brown and blue buttons, and two dice that show a 4 and a 3', narrow='The top part of a narrow sheet with six numbers in each row; every second number from 4 on is coloured',
               bundles='Six rolled bundles of cloth with the numbers 15, 17, 21, 23, 27 and 29', cards='Number cards on threads: the card at the top is empty, under it an empty card and a 14; under the empty card a 2 and a 3, under the 14 an empty card and a 7', tied='A scarf of three patches and a scarf of seven patches, tied together with a red knot'),
    'vi': dict(blanket='Tấm chăn có các số từ 2 đến 100; các số 57, 59, 87 và 89 có khung đỏ, bên dưới có bốn con nhậy số 2, 3, 5 và 7 đang đợi', game='Bàn cờ của cô Nell có cúc nâu và cúc xanh dương, cạnh đó là hai con xúc xắc ra 4 và 3', narrow='Phần trên của một tờ giấy hẹp, mỗi hàng sáu số; từ số 4 trở đi cứ cách một số lại có một số được tô màu',
               bundles='Sáu cuộn vải có ghi các số 15, 17, 21, 23, 27 và 29', cards='Những tấm bìa treo trên dây: tấm trên cùng để trống, bên dưới là một tấm trống và số 14; dưới tấm trống là số 2 và số 3, dưới số 14 là một tấm trống và số 7', tied='Chiếc khăn ba ô và chiếc khăn bảy ô buộc vào nhau bằng một nút chỉ đỏ'),
}


def moth(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"><path d="M-3 -11 Q-8 -19 -13 -18 M3 -11 Q8 -19 13 -18" fill="none"/>'
            f'<path d="M0 -9 Q-22 -4 -19 14 Q-8 15 0 6 Q8 15 19 14 Q22 -4 0 -9 Z" fill="#a9a59f"/><path d="M-13 5 h.1 M13 5 h.1" stroke-width="4"/><ellipse cx="0" cy="1" rx="4.6" ry="11" fill="#86827c"/></g>')


def button(x, y, k=1.0, colour=BROWN):
    holes = ''.join(f'<circle cx="{a}" cy="{b}" r="2.7" fill="{CREAM}"/>' for a in (-5, 5) for b in (-5, 5))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle r="19" fill="{colour}" stroke="{INK}" stroke-width="2"/><circle r="13" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>{holes}</g>'


def die(x, y, n, a=90, turn=0):
    spots = {3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)]}[n]
    return (f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-a / 2}" y="{-a / 2}" width="{a}" height="{a}" rx="{a * .16}" fill="#fffdf7" stroke="{INK}" stroke-width="2.6"/>'
            + ''.join(f'<circle cx="{u * a * .27:.1f}" cy="{v * a * .27:.1f}" r="{a * .09:.1f}" fill="{INK}"/>' for u, v in spots) + '</g>')


def card(x, y, words, k=1.0, knot=False):
    w, h = 62, 50
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M{-w / 2} 2 Q{-w / 2} -5 {-w / 2 + 7} -5 H{w / 2 - 7} Q{w / 2} -5 {w / 2} 2 V{h - 5} H{-w / 2} Z" fill="{CREAM}" stroke="{INK}" stroke-width="2.2"/><circle cx="0" cy="2.5" r="3" fill="{DARK}"/>'
    if knot:
        g += f'<path d="M0 {h - 5} v8 M-7 {h + 14} L0 {h + 4} L7 {h + 14}" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/><circle cx="0" cy="{h + 4}" r="5" fill="{RED}"/>'
    return g + (f'<text x="0" y="37" text-anchor="middle" font-size="32" font-weight="bold" fill="{INK}">{words}</text>' if words else '') + '</g>'


def cloth_top(s, colour='#dfe6d3', line='#cdd8bd'):
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(46, s.h, 62):
        s.line(0, y, s.w, y, line, 1.8)


def draw(lang, t, num):
    # 1: the whole blanket, four numbers to bet on, four moths that wait
    s = Sheet(700, 750)
    s.rect(0, 0, 700, 750, NIGHT)
    s.line(0, 26, 700, 26, '#cfc6b2', 4)
    a, x, y = 64, 30, 34
    for n in range(2, 101):
        r, c = divmod(n - 1, 10)
        u, v = x + c * a, y + r * a
        s.rect(u + .7, v + .7, a - 1.4, a - 1.4, PASTEL[(c + 2 * r) % 5], INK, 1.5)
        s.text(u + a / 2, v + a * .64, n, size=25, bold=True)
    for n in (57, 59, 87, 89):
        r, c = divmod(n - 1, 10)
        s.rect(x + c * a + 4, y + r * a + 4, a - 8, a - 8, 'none', '#c03d0a', 5)
    for c in (1, 4, 6, 9):
        s.rect(x + a * (c + .5) - 4, 19, 8, 24, WOOD, DARK, 1.4, r=2)
    for i, u in enumerate((96, 246, 396, 546)):
        s.add(moth(u, 712, 1.35, (-10, 6, -5, 12)[i]))
        s.rect(u + 36, 690, 42, 42, CREAM, INK, 1.8, r=6)
        s.text(u + 57, 721, (2, 3, 5, 7)[i], size=28, bold=True)
    s.save('01', lang, t['blanket'])

    # 2: the board in the middle of a game
    a = 66
    s = Sheet(700, 470)
    cloth_top(s)
    x, y = 40, 37
    s.rect(x - 14, y - 14, 6 * a + 28, 6 * a + 28, WOOD, DARK, 2.4, r=8)
    for r in range(1, 7):
        for c in range(1, 7):
            u, v, n = x + (c - 1) * a, y + (r - 1) * a, 10 * r + c
            s.rect(u, v, a, a, '#f7e7bf' if (r + c) % 2 else '#fffaf0', INK, 1.4)
            s.text(u + a * .42, v + a * .5, n, size=29, bold=True)
            if n in GAME:
                colour, count = GAME[n]
                for i in range(count):
                    s.add(button(u + a * (.8 - .3 * i), v + a * .78, .6, colour))
    s.add(die(570, 150, 4, 104, -8), die(584, 306, 3, 104, 9))
    s.save('02', lang, t['game'])

    # 3: the upper part of the narrow blanket
    a, x, y = 62, 164, 22
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e9ddc8')
    left, right = x - 16, x + 6 * a + 16
    torn = ' '.join(f'L{right - (right - left) * i / 10:.1f} {(386, 372)[i % 2]}' for i in range(11))
    s.path(f'M{left} {y - 12} H{right} {torn} Z', fill='#fffdf7', stroke=DARK, width=2)
    for n in range(1, 31):
        r, c = divmod(n - 1, 6)
        u, v = x + c * a, y + r * a
        s.rect(u, v, a, a, '#a9cbe6' if n > 2 and n % 2 == 0 else '#ffffff', INK, 1.6)
        s.text(u + a / 2, v + a * .64, n, size=26, bold=True)
    s.path(f'M{x + 12} {y + 12} l{a - 24} {a - 24} m0 {24 - a} l{24 - a} {a - 24}', stroke='#c03d0a', width=4, opacity=0)
    s.add(f'<circle cx="{x + 1.5 * a}" cy="{y + a / 2}" r="25" fill="none" stroke="#2c6fa6" stroke-width="4"/>')
    s.save('03', lang, t['narrow'])

    # 4: six bundles
    s = Sheet(700, 250)
    cloth_top(s, '#ecd9bb', '#dcc49d')
    for i, n in enumerate(BUNDLES):
        u, v = 128 + (i % 3) * 222, 70 + (i // 3) * 112
        tint = ('#d98a8a', '#7fa8c9', '#e6c774', '#8fbf9f', '#b39ac6', '#e3a46b')[i]
        s.add(f'<rect x="{u - 88}" y="{v - 36}" width="166" height="72" rx="10" fill="{tint}" stroke="{INK}" stroke-width="2.2"/><ellipse cx="{u + 78}" cy="{v}" rx="17" ry="36" fill="{tint}" stroke="{INK}" stroke-width="2.2"/><path d="M{u + 78} {v - 22} q11 4 10 22 q-2 18 -11 16 q-8 -4 -7 -18 q2 -10 7 -8" fill="none" stroke="{INK}" stroke-width="1.8"/>'
              f'<path d="M{u - 66} {v - 36} v72" stroke="{RED}" stroke-width="6"/><rect x="{u - 46}" y="{v - 24}" width="84" height="48" rx="5" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/>')
        s.text(u - 4, v + 13, n, size=34, bold=True)
    s.save('04', lang, t['bundles'])

    # 5: cards with three empty places
    s = Sheet(700, 410)
    s.rect(0, 0, 700, 410, '#f6e0e2')
    s.rect(0, 0, 700, 20, WOOD, DARK, 2)
    (p, q), (o, w) = ONE_WAY
    assert p * q * o * w == 84 and o * w == 14
    k, top, mid, low = 1.3, 50, 172, 294
    s.line(350, 20, 350, top, DARK, 2)
    for d, name, kids in ((-1, '', (p, q)), (1, o * w, ('', w))):
        u = 350 + d * 130
        s.line(350, top + 45 * k, u, mid, DARK, 2)
        for e, word in zip((-1, 1), kids, strict=True):
            s.line(u, mid + 45 * k, u + e * 62, low, DARK, 2)
            s.add(card(u + e * 62, low, word, k, True))
        s.add(card(u, mid, name, k))
    s.add(card(350, top, '', k))
    s.save('05', lang, t['cards'])

    # 6: two scarves tied together
    s = Sheet(700, 150)
    cloth_top(s)
    a = 58
    x = 40
    rectangle(s, x, 46, 3, 1, a, 'cloth')
    for i in range(7):
        s.add(square('cloth', x + 3 * a + 40 + i * a, 46, a, i + 1))
    m = x + 3 * a + 20
    s.path(f'M{m - 20} 75 H{m + 20} M{m} 75 l-12 26 M{m} 75 l13 25', stroke=RED, width=5, opacity=0, extra='stroke-linecap="round"')
    s.add(f'<circle cx="{m}" cy="75" r="10" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>')
    s.save('06', lang, t['tied'])


both(draw, TEXT)
