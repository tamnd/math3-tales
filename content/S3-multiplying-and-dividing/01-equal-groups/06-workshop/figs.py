"""The pictures of the workshop of S3 Chapter 1. The numbers come from sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from market import CREAM, DARK, GOLD, INK, WOOD, cloth, donkey, egg, hen, nest
from sheet import Sheet, both
from sums import BASKETS, CHOICE, FEET, GAME, NESTS, NIGHT, ROUNDS, STEP, WET, WHISPERS

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import bubble, inside, walking_cat

SAND, RED = '#e6d2a5', '#c2410c'
COLOURS = ['brown', 'white', 'grey', 'brown', 'white', 'grey', 'brown', 'white', 'grey']


def sheet_of(s, x, y, w, h, groups, each):
    """A piece of paper with circles and strokes in them."""
    s.rect(x, y, w, h, CREAM, DARK, 2, r=3)
    wide = 2 if groups <= 4 else 3
    for i in range(groups):
        row, col = divmod(i, wide)
        full = min(wide, groups - row * wide)
        cx = x + w * (col + .5) / full
        cy = y + h * (row + .5) / ((groups + wide - 1) // wide)
        s.add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="34" ry="32" fill="none" stroke="{RED}" stroke-width="4"/>')
        for j in range(each):
            s.line(round(cx - 7 * (each - 1) + 14 * j, 1), cy - 15, round(cx - 7 * (each - 1) + 14 * j + 2, 1), cy + 15, INK, 4.5)


def shoe(x, y, k=1.0, colour='#3f78b5'):
    """One shoe from above, 30 x 74 times k."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-12 34 Q-17 4 -15 -18 Q-12 -38 0 -38 Q12 -38 15 -18 Q17 4 12 34 Q0 42 -12 34 Z" fill="{colour}"/>'
            f'<path d="M-8 28 Q-10 12 -7 4 H7 Q10 12 8 28 Q0 34 -8 28 Z" fill="#3d3a36"/><path d="M-8 -4 L8 -11 M-8 -11 L8 -4" stroke="{CREAM}" stroke-width="2.6"/></g>')


def wicker(x, y, n, k=1.0):
    """An open basket from above, 140 wide times k, with n eggs in it."""
    g = f'<g transform="translate({x} {y}) scale({k})"><circle r="70" fill="#c99552" stroke="{DARK}" stroke-width="3"/>'
    g += ''.join(f'<path d="M{54 * cos(a):.1f} {54 * sin(a):.1f} L{68 * cos(a + .16):.1f} {68 * sin(a + .16):.1f}" stroke="{DARK}" stroke-width="3"/>' for a in (i * pi / 12 for i in range(24)))
    g += f'<circle r="52" fill="#8a6131" stroke="{DARK}" stroke-width="2"/>'
    for u, v in ((-26, -2), (0, -2), (26, -2), (-13, 32), (13, 32))[:n]:
        g += egg(u, v, .72)
    return g + '</g>'


def curl(x, y, r, look=1):
    """A curl of wood from a plane: a thin band that is rolled up, with a loose end."""
    spots = [(r * (1 - .1 * i / 2.6) * cos(.5 + i * .42), .86 * r * (1 - .1 * i / 2.6) * sin(.5 + i * .42)) for i in range(20)]
    line = f'M{2.6 * r:.1f} {.62 * r:.1f} Q{1.7 * r:.1f} {1.15 * r:.1f} ' + ' L'.join(f'{u:.1f} {v:.1f}' for u, v in spots)
    return f'<g transform="translate({x} {y}) scale({look} 1)" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{line}" stroke="#8f5a24" stroke-width="8"/><path d="{line}" stroke="#f7dba6" stroke-width="4.6"/></g>'


TEXT = {
    'en': dict(night='Three perches. One hen sits on the first, two hens sit on the second, and nine hens sit on the third, which bends down', play='Four nests with four eggs, no egg, one egg and three eggs',
               game='Alice has a piece of paper with 3 circles and 4 strokes in each. Oliver has one with 5 circles and 2 strokes in each', book='An open book. On the left page are three pairs of shoes, and on the right page is a line with three empty places',
               lost='Five nests with 4, 4, 3, 4 and 4 eggs, and one egg that lies before them', choice='Row A has nests with 2, 2, 3 and 1 eggs. Row B has four nests with 2 eggs. Row C has five nests with 2 eggs. On the slate it says 4 × 2',
               line='The numbers 3, 6, 9, then a hen sits on a number, then 15 and 18', wet='Six lines on a wet wall, with a spot in the place of each sign: 3 and 3 is 9, 3 and 3 is 6, 1 and 5 is 6, 1 and 5 is 5, 4 and 0 is 4, 4 and 0 is 0', feet='A wall of boards. Under it one sees ten feet of hens', baskets='Four baskets from above. Five eggs lie in one, and three are empty',
               legs='Three hens, a donkey and a black cat walk over the yard', door='A door stands open a little. Light falls out, and curls of wood lie on the floor'),
    'vi': dict(night='Ba thanh đậu. Một cô gà trên thanh thứ nhất, hai cô trên thanh thứ hai, chín cô trên thanh thứ ba, thanh này cong xuống', play='Bốn cái ổ: ổ đầu có bốn quả trứng, ổ thứ hai trống, rồi một quả và ba quả',
               game='Alice có tờ giấy vẽ 3 vòng tròn, mỗi vòng 4 vạch. Oliver có tờ giấy vẽ 5 vòng tròn, mỗi vòng 2 vạch', book='Một quyển sổ mở ra. Trang bên trái vẽ ba đôi giày, trang bên phải có một phép tính với ba chỗ trống',
               lost='Năm cái ổ có 4, 4, 3, 4 và 4 quả trứng, và một quả nằm ở phía trước', choice='Hàng A có các ổ 2, 2, 3 và 1 quả trứng. Hàng B có bốn ổ, mỗi ổ 2 quả. Hàng C có năm ổ, mỗi ổ 2 quả. Trên bảng ghi 2 × 4',
               line='Các số 3, 6, 9, rồi một cô gà ngồi che một số, rồi 15 và 18', wet='Sáu dòng trên bức tường ướt, chỗ dấu nào cũng nhòe: 3 với 3 bằng 9, 3 với 3 bằng 6, 5 với 1 bằng 6, 5 với 1 bằng 5, 4 với 0 bằng 4, 4 với 0 bằng 0', feet='Một bức vách gỗ. Phía dưới vách nhìn thấy mười bàn chân gà', baskets='Bốn cái giỏ nhìn từ trên xuống. Một giỏ có năm quả trứng, ba giỏ trống',
               legs='Ba cô gà, một con lừa và một con mèo đen đi qua sân', door='Một cánh cửa hé mở. Ánh sáng hắt ra, trên sàn có mấy cuộn vỏ bào'),
}


def draw(lang, t, num):
    # 1: the perch that bent
    s = Sheet(700, 430)
    inside(s, 386)
    for n, y, sag in zip(NIGHT, (110, 212, 312), (0, 0, 44), strict=True):
        for x in (30, 670):
            s.rect(x - 7, y - 10, 14, 30, DARK, r=3)
        bar = f'M22 {y} Q350 {y + 2 * sag} 678 {y}'
        s.add(f'<path d="{bar}" fill="none" stroke="{DARK}" stroke-width="13" stroke-linecap="round"/><path d="{bar}" fill="none" stroke="#c98f4e" stroke-width="9" stroke-linecap="round"/>')
        places = [86 + 66 * i for i in range(n)] if n > 2 else [350] if n == 1 else [180, 500]
        for i, x in enumerate(places):
            s.add(hen(x, round(y - 5 + sag * (1 - ((x - 350) / 328) ** 2), 1), .74, 1 if i % 3 else -1, COLOURS[i], sit=True))
    s.save('01', lang, t['night'])

    # 2: the play
    s = Sheet(700, 180)
    cloth(s)
    for x, n in zip((98, 266, 434, 602), ROUNDS[3], strict=True):
        s.add(nest(x, 142, n, 1.3))
    s.save('02', lang, t['play'])

    # 3: the game for two
    s = Sheet(700, 310)
    cloth(s, '#e9dcc4')
    s.add(kit.person('alice', 62, 268, 1.4, 1, 20), kit.person('oliver', 638, 268, 1.4, -1, 20))
    sheet_of(s, 126, 44, 200, 218, *GAME[0])
    sheet_of(s, 346, 44, 236, 218, *GAME[1])
    s.save('03', lang, t['game'])

    # 4: the book
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe2e3')
    s.add(f'<path d="M350 46 Q210 18 60 40 V286 Q210 264 350 292 Q490 264 640 286 V40 Q490 18 350 46 Z" fill="{CREAM}" stroke="{DARK}" stroke-width="3"/><path d="M350 46 V292" stroke="{DARK}" stroke-width="2.4"/>')
    for x, colour in ((118, '#3f78b5'), (206, '#cf4a3c'), (294, '#4f8a5b')):
        s.add(shoe(x - 18, 156, 1.0, colour), shoe(x + 18, 156, 1.0, colour))
    for x in (380, 470, 560):
        s.rect(x, 130, 54, 58, '#fff', DARK, 2.4, r=6)
    s.text(452, 172, '×', INK, size=34, bold=True)
    s.text(542, 172, '=', INK, size=34, bold=True)
    s.save('04', lang, t['book'])

    # 5: one egg without a nest
    s = Sheet(700, 230)
    cloth(s)
    for x, n in zip((80, 215, 350, 485, 620), NESTS, strict=True):
        s.add(nest(x, 130, n, 1.06))
    s.add(egg(148, 198, .95, turn=60))
    s.save('05', lang, t['lost'])

    # 6: which one belongs to the line
    s = Sheet(700, 360)
    cloth(s)
    for y, (name, nests) in zip((108, 218, 328), CHOICE.items(), strict=True):
        s.text(44, y - 20, name, INK, size=32, bold=True)
        for i, n in enumerate(nests):
            s.add(nest(132 + 112 * i, y, n, .88))
    s.rect(560, 34, 124, 82, '#c98f4e', DARK, 3, r=8)
    s.rect(571, 45, 102, 60, '#3d4b52', DARK, 2, r=3)
    s.text(622, 87, '4 × 2' if lang == 'en' else '2 × 4', '#fffdf7', size=33, bold=True)
    s.save('06', lang, t['choice'])

    # 7: a hen sits on the number
    s = Sheet(700, 170)
    inside(s, 130)
    for i in range(WHISPERS):
        x = 64 + 114 * i
        if i == 3:
            s.add(f'<ellipse cx="{x}" cy="76" rx="50" ry="30" fill="#fff" stroke="{DARK}" stroke-width="2.2"/>', hen(x, 100, 1.22, -1, 'brown', sit=True))
        else:
            bubble(s, x, 76, STEP * (i + 1), 38, INK, 96)
    s.save('07', lang, t['line'])

    # 8: the signs that the rain took away
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#7d543d')
    for y in range(46, 320, 46):
        s.line(0, y, 700, y, '#65422f', 2)
    for i, (a, b, c) in enumerate(WET):
        x, y = (54, 404)[i // 3], 76 + 96 * (i % 3)
        if lang == 'vi' and a < b:
            a, b = b, a
        s.add(f'<ellipse cx="{x + 62}" cy="{y - 14}" rx="33" ry="25" fill="#9b7159"/><path d="M{x + 40} {y - 8} Q{x + 62} {y - 32} {x + 86} {y - 18} M{x + 44} {y - 24} Q{x + 66} {y + 2} {x + 84} {y - 8}" fill="none" stroke="#b08a73" stroke-width="5" stroke-linecap="round"/>'
              f'<path d="M{x + 50} {y + 8} v17 M{x + 62} {y + 10} v28 M{x + 75} {y + 7} v13" stroke="#9b7159" stroke-width="5" stroke-linecap="round"/>')
        for u, word in ((8, a), (122, b), (172, '='), (222, c)):
            s.text(x + u, y, word, '#fffdf7', size=44, bold=True)
    for i in range(90):
        x, y = (i * 83 + 22) % 700, (i * 57 + 12) % 306
        if all(y + 15 < 38 + 96 * j or y > 84 + 96 * j for j in range(3)) or 332 < x < 384:
            s.line(x, y, x - 4, y + 15, '#c5dbe4', 2.2)
    s.save('08', lang, t['wet'])

    # 9: feet under the boards
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, SAND)
    for i in range(FEET):
        for x in (78 + 136 * i - 21, 78 + 136 * i + 21):
            for colour, w in ((INK, 11), ('#e0a030', 7)):
                s.path(f'M{x} 190 V222 M{x - 13} 230 L{x} 220 L{x + 13} 230 M{x} 220 V233', stroke=colour, width=w, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.rect(0, 0, 700, 198, '#d8ab72', DARK, 2.4)
    for y in (50, 99, 148):
        s.line(0, y, 700, y, '#b98a4e', 2)
    s.save('09', lang, t['feet'])

    # 10: three empty baskets
    s = Sheet(700, 190)
    cloth(s)
    for x, n in zip((98, 266, 434, 602), BASKETS, strict=True):
        s.add(wicker(x, 95, n, 1.05))
    s.save('10', lang, t['baskets'])

    # 11: who walks over the yard
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, SAND)
    s.rect(0, 0, 700, 60, '#bcd6a0')
    s.add(donkey(208, 190, 1.05, 1), walking_cat(540, 176, .78))
    for i, x in enumerate((130, 350, 570)):
        s.add(hen(x, 300, 1.05, 1, COLOURS[i]))
    s.save('11', lang, t['legs'])

    # 12: the next door
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 300, '#b98a5c')
    for x in range(50, 700, 50):
        s.line(x, 0, x, 300, '#a1744a', 2)
    s.rect(0, 300, 700, 80, '#d8bd92')
    s.poly([(286, 300), (430, 300), (560, 380), (226, 380)], '#f8e3a2')
    s.rect(270, 40, 170, 260, '#ffe9a8', DARK, 6)
    s.poly([(270, 40), (392, 66), (392, 330), (270, 300)], WOOD, DARK, 4)
    for a in (.33, .66):
        s.line(round(270 + 122 * a), round(40 + 26 * a), round(270 + 122 * a), round(300 + 30 * a), DARK, 1.8)
    s.add(f'<circle cx="376" cy="196" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
    for x, y, r, look in ((470, 352, 15, 1), (560, 340, 12, 1), (432, 322, 11, -1), (604, 364, 14, -1), (326, 356, 13, -1)):
        s.add(curl(x, y, r, look))
    s.add(walking_cat(140, 352, .62))
    s.save('12', lang, t['door'])


both(draw, TEXT)
