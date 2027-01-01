"""The pictures of the workshop of S3 Chapter 1. The numbers come from sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from market import CREAM, DARK, GOLD, INK, WOOD, cloth, donkey, egg, hen, nest
from sheet import Sheet, both
from sums import BASKETS, CHOICE, FEET, GAME, NESTS, NIGHT, ROUNDS, STEP, WHISPERS

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import bubble, inside

CAT, SAND, RED = '#26241f', '#e6d2a5', '#c2410c'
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


def walking_cat(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" fill="{CAT}"><path d="M-74 0 V-52 C-80 -96 -40 -104 10 -98 C50 -96 74 -84 74 -52 V0 H58 V-34 H42 V0 H26 V-42 H-26 V0 H-42 V-34 H-58 V0 Z"/><circle cx="86" cy="-96" r="27"/><path d="M62 -108 L66 -142 L88 -120 Z M90 -120 L110 -138 L108 -104 Z"/>'
            f'<path d="M-70 -72 C-104 -84 -96 -130 -112 -146" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/><circle cx="96" cy="-98" r="3.8" fill="{CREAM}"/></g>')


TEXT = {
    'en': dict(night='Three perches. One hen sits on the first, two hens sit on the second, and nine hens sit on the third, which bends down', play='Four nests with five eggs, one egg, two eggs and four eggs',
               game='Alice has a piece of paper with 3 circles and 4 strokes in each. Oliver has one with 5 circles and 2 strokes in each', book='An open book. On the left page are three pairs of shoes, and on the right page is a line with three empty places',
               lost='Five nests with 4, 4, 3, 4 and 4 eggs, and one egg that lies before them', choice='Row A has nests with 2, 2, 3 and 1 eggs. Row B has four nests with 2 eggs. Row C has five nests with 2 eggs',
               line='The numbers 3, 6, 9, then a hen sits before a number, then 15 and 18', feet='A wall of boards. Under it one sees ten feet of hens', baskets='Four baskets from above. Five eggs lie in one, and three are empty',
               legs='Three hens, a donkey and a black cat walk over the yard', door='A door stands open a little. Light falls out, and curls of wood lie on the floor'),
    'vi': dict(night='Ba thanh đậu. Một cô gà trên thanh thứ nhất, hai cô trên thanh thứ hai, chín cô trên thanh thứ ba, thanh này cong xuống', play='Bốn cái ổ có năm quả trứng, một quả, hai quả và bốn quả',
               game='Alice có tờ giấy vẽ 3 vòng tròn, mỗi vòng 4 vạch. Oliver có tờ giấy vẽ 5 vòng tròn, mỗi vòng 2 vạch', book='Một quyển sổ mở ra. Trang bên trái vẽ ba đôi giày, trang bên phải có một phép tính với ba chỗ trống',
               lost='Năm cái ổ có 4, 4, 3, 4 và 4 quả trứng, và một quả nằm ở phía trước', choice='Hàng A có các ổ 2, 2, 3 và 1 quả trứng. Hàng B có bốn ổ, mỗi ổ 2 quả. Hàng C có năm ổ, mỗi ổ 2 quả',
               line='Các số 3, 6, 9, rồi một cô gà ngồi che một số, rồi 15 và 18', feet='Một bức vách gỗ. Phía dưới vách nhìn thấy mười bàn chân gà', baskets='Bốn cái giỏ nhìn từ trên xuống. Một giỏ có năm quả trứng, ba giỏ trống',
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
            s.add(nest(140 + 120 * i, y, n, .94))
    s.save('06', lang, t['choice'])

    # 7: a hen sits on the number
    s = Sheet(700, 170)
    inside(s, 130)
    for i in range(WHISPERS):
        x = 64 + 114 * i
        if i == 3:
            s.add(hen(x, 138, 1.3, -1, 'brown'))
        else:
            bubble(s, x, 76, STEP * (i + 1), 38, INK, 96)
    s.save('07', lang, t['line'])

    # 8: feet under the boards
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, SAND)
    for i in range(FEET):
        for x in (78 + 136 * i - 21, 78 + 136 * i + 21):
            for colour, w in ((INK, 11), ('#e0a030', 7)):
                s.path(f'M{x} 190 V222 M{x - 13} 230 L{x} 220 L{x + 13} 230 M{x} 220 V233', stroke=colour, width=w, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.rect(0, 0, 700, 198, '#d8ab72', DARK, 2.4)
    for y in (50, 99, 148):
        s.line(0, y, 700, y, '#b98a4e', 2)
    s.save('08', lang, t['feet'])

    # 9: three empty baskets
    s = Sheet(700, 190)
    cloth(s)
    for x, n in zip((98, 266, 434, 602), BASKETS, strict=True):
        s.add(wicker(x, 95, n, 1.05))
    s.save('09', lang, t['baskets'])

    # 10: who walks over the yard
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, SAND)
    s.rect(0, 0, 700, 60, '#bcd6a0')
    s.add(donkey(208, 190, 1.05, 1), walking_cat(540, 176, .78))
    for i, x in enumerate((130, 350, 570)):
        s.add(hen(x, 300, 1.05, 1, COLOURS[i]))
    s.save('10', lang, t['legs'])

    # 11: the next door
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
    for x, y, r in ((450, 348, 15), (500, 330, 12), (404, 356, 12), (556, 356, 14), (328, 352, 13)):
        s.add(f'<path d="M{x - r} {y} a{r} {r * .8:.1f} 0 1 1 {r} {r * .8:.1f} a{r * .6:.1f} {r * .5:.1f} 0 1 1 {r * .5:.1f} {-r * .7:.1f}" fill="none" stroke="#a8692f" stroke-width="7" stroke-linecap="round"/><path d="M{x - r} {y} a{r} {r * .8:.1f} 0 1 1 {r} {r * .8:.1f} a{r * .6:.1f} {r * .5:.1f} 0 1 1 {r * .5:.1f} {-r * .7:.1f}" fill="none" stroke="#f0cf96" stroke-width="4" stroke-linecap="round"/>')
    s.add(walking_cat(140, 352, .62))
    s.save('11', lang, t['door'])


both(draw, TEXT)
