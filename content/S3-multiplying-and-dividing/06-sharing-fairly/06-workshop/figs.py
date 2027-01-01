"""The pictures of the S3 workshop 6: cherries, a card with three corners, and the puzzles."""
from math import cos, pi, sin

import kit
from landing import CREAM, DARK, INK, RUST
from market import LID, RIBBONS, basket, cloth, egg, gosling, hall, label, market_goose, tray, tray_size
from sheet import Sheet, both

FEATHER = 'stroke-linejoin="round" stroke-linecap="round"'
OLIVER, ABEL = 4, 1 + 2 + 3 + 4                                  # the cherries of the opening story
LEAVES = [6, 2, 4, 4]                                            # puzzle 1
CARDS = [(18, 3, None), (None, 4, 5), (28, None, 7)]             # puzzle 5
assert (OLIVER + ABEL) % 2 == 0 and ABEL - 3 == OLIVER + 3 == 7
assert sum(LEAVES) == 4 * 4 and LEAVES[0] - 2 == LEAVES[1] + 2 == 4 and 24 == 4 * 6 and 30 == 5 * 6


def leaf(x, y, k=1.0, turn=0):
    """A cabbage leaf, 34 x 40 times k, with its middle at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round" stroke-linecap="round"><path d="M0 19 C-6 14 -11 15 -13 9 C-19 7 -16 0 -18 -4 C-17 -12 -11 -12 -8 -17 C-3 -21 3 -21 8 -17 C12 -13 17 -11 17 -4 '
            'C17 1 19 6 13 9 C11 15 6 14 0 19 Z" fill="#8fbf5f" stroke="#3d6b2e" stroke-width="2.2"/><path d="M0 22 V-12 M0 9 L-10 1 M0 9 L10 1 M0 -1 L-8 -9 M0 -1 L8 -9" fill="none" stroke="#e6f2c8" stroke-width="2.4"/></g>')


def child(i, x, y, k=1.0, look=-1):
    """One of the four goslings: with a curl, with spots, plain, and the smallest one."""
    k = k * (.8 if i == 3 else 1)
    mark = [f'<path d="M13 -51 q-9 -6 -4 -13 q7 -1 5 6" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>',
            '<path d="M-13 -21 h.1 M-4 -24 h.1 M-5 -15 h.1 M4 -17 h.1" stroke="#6f4323" stroke-width="5.4" stroke-linecap="round"/>', '', ''][i]
    return gosling(x, y, k, look) + f'<g transform="translate({x} {y}) scale({k * look} {k})">{mark}</g>'


def sleeper(x, y, k=1.0):
    """The smallest gosling, asleep: it lies on the ground, its head is down, its eye is closed."""
    return (f'<g transform="translate({x} {y}) scale({-k} {k})" stroke="{INK}" stroke-width="2" {FEATHER}><path d="M-30 -12 Q-22 -28 -2 -28 Q20 -28 24 -12 Q20 0 -4 0 Q-26 0 -30 -12 Z" fill="#f3d867"/>'
            f'<path d="M-24 -13 Q-10 -24 8 -18 Q4 -5 -8 -5 Q-18 -6 -24 -13 Z" fill="#b6a561" stroke="none"/><path d="M35 -10 L46 -5 L34 -2 Z" fill="#e58a2e"/><circle cx="24" cy="-12" r="13" fill="#f3d867"/>'
            '<path d="M22 -13 q5 5 9 0" fill="none"/></g>'
            f'<path d="M{x - 30 * k:.0f} {y - 36 * k:.0f} h9 l-9 10 h9 M{x - 46 * k:.0f} {y - 58 * k:.0f} h13 l-13 14 h13" fill="none" stroke="#35506b" stroke-width="2.8" {FEATHER}/>')


def above(x, y, w, h, turn=0):
    """The goose from above on her tray, with both wings spread: w x h, her middle at (x, y). Her head is at the top before the turn."""
    a, b = w / 2, h / 2
    down, across = b * 1.84 / 6, (a - 8) / 5
    wing = (f'M0 {-b * .8:.0f} C{a * .2:.0f} {-b * .98:.0f} {a * .7:.0f} {-b * 1.04:.0f} {a - 8:.0f} {-b * .92:.0f} ' + f'q12 {down / 2:.1f} 0 {down:.1f} ' * 6 + f'q{-across / 2:.1f} 18 {-across:.1f} 0 ' * 5 + 'Z')
    quills = ''.join(f'M{a * .34:.0f} {b * q:.0f} Q{a * .62:.0f} {b * (q - .1):.0f} {a * .9:.0f} {b * (q + .03):.0f} ' for q in (-.62, -.31, 0, .31, .62))
    one = f'<path d="{wing}" fill="#fff" stroke="{INK}" stroke-width="2.6"/><path d="{quills}" fill="none" stroke="#c9d3d6" stroke-width="3"/>'
    top = -b * .84
    return (f'<g transform="translate({x} {y}) rotate({turn})" {FEATHER}>{one}<g transform="scale(-1 1)">{one}</g>'
            f'<path d="M-17 {top + 60:.0f} L-14 {top - 18:.0f} Q-21 {top - 54:.0f} 0 {top - 56:.0f} Q21 {top - 54:.0f} 14 {top - 18:.0f} L17 {top + 60:.0f} Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/><path d="M-9 {top - 53:.0f} L0 {top - 78:.0f} L9 {top - 53:.0f} Q0 {top - 60:.0f} -9 {top - 53:.0f} Z" fill="#e58a2e" stroke="{INK}" stroke-width="2.2"/>'
            f'<circle cx="-11" cy="{top - 36:.0f}" r="3.2" fill="{INK}"/><circle cx="11" cy="{top - 36:.0f}" r="3.2" fill="{INK}"/>'
            f'<path d="M0 {top + 18:.0f} C44 {top + 22:.0f} 74 {b * -.2:.0f} 62 {b * .3:.0f} Q46 {b * .74:.0f} 0 {b * 1.04:.0f} Q-46 {b * .74:.0f} -62 {b * .3:.0f} C-74 {b * -.2:.0f} -44 {top + 22:.0f} 0 {top + 18:.0f} Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M-14 {b * .68:.0f} L0 {b * .95:.0f} L14 {b * .68:.0f} M-30 0 q10 12 20 0 q10 12 20 0 q10 12 20 0 M-20 {b * .3:.0f} q10 12 20 0 q10 12 20 0" fill="none" stroke="#c9d3d6" stroke-width="3"/>'
            f'<path d="M-15 {top + 8:.0f} H15" stroke="{LID}" stroke-width="12"/><path d="M0 {top + 8:.0f} l-22 -12 v24 Z M0 {top + 8:.0f} l22 -12 v24 Z" fill="{LID}" stroke="{INK}" stroke-width="1.8"/></g>')


def cherry(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M0 -11 Q3 -27 14 -33" fill="none" stroke="#4f7a35" stroke-width="3" stroke-linecap="round"/>'
            '<circle r="13.500" fill="#b3202c" stroke="#5f1018" stroke-width="2.200"/><path d="M-7 -4 Q-5 -8 -1 -9" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round"/></g>')


def card(s, x, y, top, left, right, k=1.0, size=44):
    """A card with three corners, 300 x 210 times k, with its middle at (x, y). None is an empty corner with a spot of ink."""
    s.poly([(x, y - 112 * k), (x + 158 * k, y + 98 * k), (x - 158 * k, y + 98 * k)], fill=CREAM, stroke=DARK, width=3)
    for a, b, n in ((0, -32, top), (-92, 74, left), (92, 74, right)):
        if n is None:
            s.add(f'<path transform="translate({x + a * k} {y + (b - 15) * k}) scale({k})" d="M-24 2 C-30 -14 -14 -24 -4 -19 C6 -30 24 -18 22 -6 C34 4 22 20 10 16 C2 28 -14 24 -14 14 C-22 14 -26 10 -24 2 Z" fill="#35506b"/>')
        else:
            s.text(x + a * k, y + b * k, n, size=size * k, bold=True)


def note(s, x, y, w, words, size=46, turn=0):
    h = size * 1.7
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4"/>'
          f'<text y="{size * .36:.1f}" text-anchor="middle" font-size="{size}" font-weight="600" fill="{INK}">{words}</text></g>')


def sign(s, kind, x, y, k=1.0):
    """The sun, the moon or the star, as a name of an answer."""
    if kind == 'sun':
        rays = ''.join(f'M{15 * cos(i * pi / 4):.1f} {15 * sin(i * pi / 4):.1f} L{22 * cos(i * pi / 4):.1f} {22 * sin(i * pi / 4):.1f} ' for i in range(8))
        g = f'<circle r="11" fill="#edc03e" stroke="{DARK}" stroke-width="2"/><path d="{rays}" stroke="{DARK}" stroke-width="3.4" stroke-linecap="round"/>'
    elif kind == 'moon':
        g = f'<path d="M5 -20 A20 20 0 1 0 16 13 A16 16 0 0 1 5 -20 Z" fill="#dfe7ea" stroke="{DARK}" stroke-width="2"/>'
    else:
        g = '<path d="' + ''.join(f'{"L" if i else "M"}{(21 if i % 2 == 0 else 9) * sin(i * pi / 5):.1f} {-(21 if i % 2 == 0 else 9) * cos(i * pi / 5):.1f} ' for i in range(10)) + f'Z" fill="{RUST}" stroke="{DARK}" stroke-width="2"/>'
    s.add(f'<g transform="translate({x} {y}) scale({k})">{g}</g>')


TEXT = {
    'en': dict(d='÷', back=('6 × 3 = 18', '3 × 6 = 18', '18 ÷ 3 = 6'), plates='Professor Abel and Oliver stand behind a table with two plates of cherries, and the goose has her neck out', two='Twelve eggs in a heap, and below them three empty baskets beside one empty basket in which three places are marked',
               card='The front of a card with 18, 3 and 6 in its corners, and its back with three facts and an empty line', thumb='A card with three corners. A thumb covers the upper corner, and below stand 5 and 6',
               leaves='Four goslings with six, two, four and four leaves', notes='Twelve eggs, three baskets, and three notes with the sun, the moon and the star', orders='Sun: four baskets with six eggs each. Moon: six baskets with four eggs each',
               tray='The goose sits on a tray with her wings spread. One row of six nests is free, and the label says 30', ink='Three cards with three corners, each with a spot of ink on one corner', four='Four notes on a string: 7 ÷ 1, 0 ÷ 7, 7 ÷ 0 and 7 ÷ 7', sleeper='Four goslings with three leaves each. The smallest one lies fast asleep',
               door='Thirteen boiled eggs and four empty plates on a table'),
    'vi': dict(d=':', back=('3 × 6 = 18', '6 × 3 = 18', '18 : 3 = 6'), plates='Giáo sư Abel và Oliver đứng sau chiếc bàn có hai đĩa anh đào, cô ngỗng vươn cổ', two='Một đống mười hai quả trứng, bên dưới là ba chiếc giỏ trống và một chiếc giỏ trống có vẽ sẵn chỗ cho ba quả',
               card='Mặt trước tấm thẻ có 18, 3 và 6 ở ba góc, mặt sau có ba phép tính và một dòng trống', thumb='Một tấm thẻ ba góc. Ngón tay cái che góc trên, hai góc dưới là 5 và 6',
               leaves='Bốn chú ngỗng con có sáu lá, hai lá, bốn lá và bốn lá', notes='Mười hai quả trứng, ba chiếc giỏ và ba mẩu giấy có hình mặt trời, mặt trăng, ngôi sao', orders='Mặt trời: bốn giỏ, mỗi giỏ sáu quả trứng. Mặt trăng: sáu giỏ, mỗi giỏ bốn quả trứng',
               tray='Cô ngỗng ngồi trên chiếc khay, xòe cánh che gần hết. Chỉ hở một hàng sáu ổ, nhãn ghi 30', ink='Ba tấm thẻ ba góc, mỗi tấm bị một vết mực che mất một góc', four='Bốn mẩu giấy kẹp trên dây: 7 : 1, 0 : 7, 7 : 0 và 7 : 7', sleeper='Bốn chú ngỗng con, trước mặt mỗi chú có ba lá. Ngỗng út nằm ngủ say',
               door='Mười ba quả trứng luộc và bốn chiếc đĩa trống trên bàn'),
}


def draw(lang, t, num):
    d = t['d']
    # 1: one for you, one for me
    s = Sheet(700, 430)
    hall(s, 250, posts=(24,), behind=False)
    s.add(kit.person('abel', 320, 300, 1.25, 1, -30), kit.person('oliver', 575, 300, 1.25, -1, -40))
    s.rect(206, 276, 12, 140, DARK)
    s.rect(658, 276, 12, 140, DARK)
    s.rect(192, 262, 492, 120, '#d9a86a', DARK, 2.4, r=6)
    for x, w in ((340, 276), (584, 176)):
        s.add(f'<ellipse cx="{x}" cy="326" rx="{w / 2}" ry="48" fill="#fff" stroke="#7d8790" stroke-width="2.400"/><ellipse cx="{x}" cy="325" rx="{w / 2 - 16}" ry="37" fill="#f1f4f5"/>')
    for i in range(ABEL):
        s.add(cherry(246 + 46 * (i % 5) + (4 if i > 4 else 0), 312 + 32 * (i // 5), 1, (i * 31) % 40 - 20))
    for i in range(OLIVER):
        s.add(cherry(530 + 37 * i, 328 + (0, 6, -6, 4)[i], 1, (i * 27) % 40 - 20))
    s.add(market_goose(70, 404, 1.45, 1, hiss=True))
    s.save('01', lang, t['plates'])

    # 2: the play as a still picture
    s = Sheet(700, 400)
    cloth(s)
    for i in range(12):
        s.add(egg(185 + 66 * (i % 6) + (i // 6) * 8, 72 + 56 * (i // 6), 1.15, 'plain', (i * 23) % 40 - 20))
    for i, ribbon in enumerate(list(RIBBONS)[:3]):
        s.add(basket(86 + 112 * i, 360, ribbon, 0, .98))
    s.line(412, 220, 412, 372, DARK, 2.4)
    s.add(basket(530, 360, 'green', 0, .98))
    for a, b in ((-24, 2), (0, 5), (24, 2)):     # three marked places, so that there are twelve eggs and no more
        s.add(f'<ellipse cx="{530 + a}" cy="{311 + b}" rx="9" ry="12" fill="none" stroke="{CREAM}" stroke-width="2.4" stroke-dasharray="4 3.4"/>')
    s.save('02', lang, t['two'])

    # 3: the front and the back of a card
    s = Sheet(700, 310)
    cloth(s)
    card(s, 182, 160, 18, 3, 6, .98)
    s.poly([(510, 50), (668, 256), (352, 256)], fill='#f3e3c3', stroke=DARK, width=3)
    for i, words in enumerate((*t['back'], '')):
        y = 156 + 27 * i
        if words:
            s.text(510, y, words, size=22, bold=True)
        else:
            s.line(446, y + 2, 574, y + 2, INK, 2.4)
    s.save('03', lang, t['card'])

    # 4: a thumb on the corner
    s = Sheet(700, 330)
    cloth(s)
    card(s, 350, 176, '', 5, 6, 1.25)
    s.add(f'<path d="M520 24 C470 20 420 44 372 66 C340 80 322 104 334 128 C346 150 378 148 404 134 C450 112 490 108 530 112 Z" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
          f'<path d="M352 84 C336 94 330 112 338 124 C350 134 372 124 380 108 C376 92 366 84 352 84 Z" fill="#fbe3d3" stroke="{INK}" stroke-width="1.6"/><path d="M514 12 L640 20 V126 L522 124 Z" fill="#2f6f8f" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    s.save('04', lang, t['thumb'])

    # 5: puzzle 1
    s = Sheet(700, 350)
    hall(s, 130, posts=(24,), behind=False)
    for i, n in enumerate(LEAVES):
        x = 130 + 145 * i
        s.add(child(i, x, 160, 1.15))
        for j in range(n):
            s.add(leaf(x - 24 + 48 * (j % 2), 206 + 48 * (j // 2), 1, (-7, 9, 5, -10, 12, -4)[j]))
    s.save('05', lang, t['leaves'])

    # 6: puzzle 2
    s = Sheet(700, 410)
    cloth(s)
    for i in range(12):
        s.add(egg(56 + 48 * (i % 6) + (i // 6) * 7, 82 + 54 * (i // 6), 1.1, 'plain', (i * 29) % 44 - 22))
    for i, ribbon in enumerate(list(RIBBONS)[:3]):
        s.add(basket(428 + 104 * i, 168, ribbon, 0, .94))
    for i, (kind, words) in enumerate((('sun', f'3 {d} 12'), ('moon', f'12 {d} 3'), ('star', f'12 {d} 4'))):
        note(s, 130 + 220 * i, 262, 190, words, 46, (-2, 1, -1)[i])
        sign(s, kind, 130 + 220 * i, 350, 1.25)
    s.save('06', lang, t['notes'])

    # 7: puzzle 3
    s = Sheet(700, 440)
    cloth(s)
    names = list(RIBBONS)
    for i in range(4):
        s.add(basket(96 + 134 * (i % 2), 168 + 130 * (i // 2), names[i], 6, .94))
    for i in range(6):
        s.add(basket(392 + 116 * (i % 3), 168 + 130 * (i // 3), names[i], 4, .94))
    s.line(310, 30, 310, 410, DARK, 2.4)
    sign(s, 'sun', 163, 370, 1.3)
    sign(s, 'moon', 508, 370, 1.3)
    s.save('07', lang, t['orders'])

    # 8: puzzle 4
    s = Sheet(700, 480)
    cloth(s)
    k = 1.35
    w, h = (v * k for v in tray_size(5, 6))
    at = tray(s, 380, 214, 5, 6, k, False)
    s.path(f'M{380 - w / 2 + 6} 214 Q{380 - w / 2 - 50} 214 {380 - w / 2 - 58} 246', stroke='#8d7434', width=3, opacity=0)
    label(s, 380 - w / 2 - 58, 268, 30, 30)
    a, b = at(2, 1)[1] - 24 * k, 214 + h / 2 + 26
    s.add(above(380, (a + b) / 2 + 2, w + 40, b - a, 180))
    s.save('08', lang, t['tray'])

    # 9: puzzle 5
    s = Sheet(700, 210)
    cloth(s)
    for i, c in enumerate(CARDS):
        card(s, 126 + 224 * i, 112, *c, k=.68, size=52)
    s.save('09', lang, t['ink'])

    # 10: puzzle 6
    s = Sheet(700, 210)
    cloth(s)
    s.path('M14 52 Q350 84 686 52', stroke='#8d7434', width=3, opacity=0)
    for i, (p, q) in enumerate(((7, 1), (0, 7), (7, 0), (7, 7))):
        x = 104 + 164 * i
        note(s, x, 120, 138, f'{p} {d} {q}', 42, (2, -1, 1, -2)[i])
        s.rect(x - 6, 54, 12, 42, '#e0b878', DARK, 2, r=3)
    s.save('10', lang, t['four'])

    # 11: puzzle 7
    s = Sheet(700, 300)
    hall(s, 130, posts=(24,), behind=False)
    for i in range(4):
        x = 130 + 145 * i
        s.add(child(i, x, 160, 1.15) if i < 3 else sleeper(x, 160, 1.05))
        for j in range(3):
            s.add(leaf(x - 24 + 48 * (j % 2), 206 + 48 * (j // 2), 1, (-7, 9, 5)[j]))
    s.save('11', lang, t['sleeper'])

    # 12: the next door
    s = Sheet(700, 330)
    cloth(s)
    for i in range(13):
        row, col = (0, i) if i < 7 else (1, i - 7)
        s.add(egg(200 + 50 * col + 25 * row, 76 + 56 * row, 1.15, 'plain', (i * 31) % 46 - 23))
    for i in range(4):
        x = 104 + 164 * i
        s.add(f'<ellipse cx="{x}" cy="240" rx="70" ry="48" fill="#fff" stroke="#7d8790" stroke-width="2.4"/><ellipse cx="{x}" cy="240" rx="52" ry="34" fill="#f1f4f5" stroke="#cfd6d9" stroke-width="1.6"/>')
    s.save('12', lang, t['door'])


if __name__ == '__main__':
    both(draw, TEXT)
