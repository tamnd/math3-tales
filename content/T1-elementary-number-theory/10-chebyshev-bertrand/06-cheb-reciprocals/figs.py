"""The six pictures of T1 10.6, drawn from the bowl, the blocks and the cupboard in sums.py."""
from math import log

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AT, MERTENS, PASSED

OIL = '#f6c945'
TEXT = {
    'en': dict(
        sep=',', full=['1st cup', '2nd cup', '3rd cup', '4th cup'], house='house', near='near', block=['1/2', 'more than 1/2'],
        gift='what a stone gives, in cups', columns='powers of 3', rows='powers of 2', near_curve='log log x + 0.2615', bound='log log x − 1',
        stone='stone x', cups='cups', names=['all stones', 'the houses', 'the squares'], ends=['no upper end', 'no upper end', 'never 1'],
        road=[('All stones', 'half a cup for each block'), ('The cupboard', 'one drawer, one number'), ('Product of Euler', 'more than log x'),
              ('Logarithm', 'a product becomes a sum'), ('Extras', 'together less than 1'), ('The bowl', 'more than log log x − 1')],
        titles=['A bowl with marks for four cups. The first is full at house 5, the second at 277, the third at 5,195,977',
                'Bars of height 1/2, 1/3, up to 1/16 in blocks of 1, 2, 4 and 8 bars',
                'A cupboard with five rows for 1, 2, 4, 8, 16 and four columns for 1, 3, 9, 27',
                'Six points from x = 10 to a million on the curve log log x plus 0.2615, and the bound far below',
                'Three bowls. In two of them an arrow goes up between dashed walls, the third is not full',
                'Six steps: all stones, the cupboard, the product of Euler, logarithm, extras, the bowl']),
    'vi': dict(
        sep='\u2009', full=['chén thứ 1', 'chén thứ 2', 'chén thứ 3', 'chén thứ 4'], house='nhà', near='gần', block=['1/2', 'hơn 1/2'],
        gift='phần góp của mỗi mốc, tính bằng chén', columns='lũy thừa của 3', rows='lũy thừa của 2', near_curve='log log x + 0,2615',
        bound='log log x − 1', stone='mốc x', cups='chén', names=['mọi mốc', 'các nhà', 'số chính phương'],
        ends=['không bị chặn', 'không bị chặn', 'không tới 1'],
        road=[('Mọi mốc', 'mỗi khúc nửa chén'), ('Cái tủ', 'mỗi số một ngăn'), ('Tích Euler', 'lớn hơn log x'),
              ('Logarit', 'tích thành tổng'), ('Phần dôi', 'cả thảy chưa tới 1'), ('Cái bát', 'lớn hơn log log x − 1')],
        titles=['Cái bát có vạch cho bốn chén. Chén thứ nhất đầy ở nhà 5, thứ hai ở nhà 277, thứ ba ở nhà 5 195 977',
                'Các cột cao 1/2, 1/3, cho đến 1/16, chia thành khúc 1, 2, 4 và 8 cột',
                'Cái tủ có năm hàng 1, 2, 4, 8, 16 và bốn cột 1, 3, 9, 27',
                'Sáu điểm từ x = 10 đến một triệu trên đường cong log log x cộng 0,2615, cận dưới nằm thấp hơn nhiều',
                'Ba cái bát. Ở hai bát có mũi tên đi lên giữa hai thành vẽ nét đứt, bát thứ ba không đầy',
                'Sáu bước: mọi mốc, cái tủ, tích Euler, logarit, phần dôi, cái bát']),
}


def bowl(t, num):
    s = Sheet(700, 322)
    level = [292 - 62 * k for k in range(5)]
    s.path(f'M180 {level[3]}H390V252Q390 292 350 292H220Q180 292 180 252Z', OIL, opacity=.75)
    s.path('M180 26V252Q180 292 220 292H350Q390 292 390 252V26', stroke=INK, width=3)
    for k in range(1, 5):
        s.line(180, level[k], 390, level[k], INK, 1.5, '6 5' if k == 4 else '')
        s.text(285, level[k] + 22, t['full'][k - 1], size=16)
        if k < 4:
            words = f"{t['house']} {PASSED[k - 1][0]:,}".replace(',', t['sep'])
        else:
            words = f"{t['near']} 2 · 10¹⁸"
        s.line(394, level[k], 420, level[k], GREY, 1.5)
        s.text(428, level[k] + 5, words, at='start', size=17, bold=True)
    s.add(kit.person('oliver', 92, 306, .95, 1, 24))
    s.line(30, 308, 670, 308, INK, 2)
    s.add(kit.cat(620, 306, .75, look=-1))
    return s


def blocks(t, num):
    s = Sheet(700, 312)
    for m in range(2, 17):
        k = (m - 1).bit_length()
        x, h = 40 + 41 * (m - 2), 420 / m
        s.rect(x, 250 - h, 37, h, (BLUE, ORANGE)[k % 2], opacity=.85)
        s.text(x + 18, 270, m, size=15)
    for a, b in ((2, 2), (3, 4), (5, 8), (9, 16)):
        x, z = 40 + 41 * (a - 2), 40 + 41 * (b - 1) - 4
        y = 250 - 420 / a - 14
        s.text((x + z) / 2 + (20 if a == 3 else 0), y, t['block'][a > 2], size=15, bold=True)
    s.line(24, 250, 676, 250, INK, 2)
    s.text(350, 300, t['gift'], size=15)
    return s


def cupboard(t, num):
    s = Sheet(700, 312)
    s.rect(196, 46, 360, 240, SAND, INK, 3, 4, .6)
    for b in range(4):
        for a in range(5):
            m = 2 ** a * 3 ** b
            x, y = 206 + 86 * b, 56 + 45 * a
            s.rect(x, y, 80, 39, '#fff', INK, 1.5, 3)
            s.text(x + 40, y + 21, 1 if m == 1 else f'1/{m}', size=16, bold=a == 0 or b == 0)
            s.dot(x + 40, y + 31, ORANGE, 3)
    s.text(376, 32, t['columns'], size=16)
    s.arrow(450, 27, 520, 27, GREY, 2)
    s.text(100, 150, t['rows'], size=16)
    s.arrow(100, 162, 100, 230, GREY, 2)
    s.text(572, 170, '…', at='start', size=22)
    s.text(376, 306, '…', size=22)
    return s


def curve(t, num):
    s = Sheet(700, 366)
    p = s.plane(60, 300, 96, (0, 6), (0, 3), unit_y=88, grid=False, numbers=False)
    for j in range(1, 4):
        s.line(*p(0, j), *p(6, j), PALE, 1)
        s.text(50, p(0, j)[1] + 5, j, at='end', size=14)
    s.text(50, 305, 0, at='end', size=14)
    s.curve([p(k / 20, log(k / 20 * log(10)) + MERTENS) for k in range(8, 121)], BLUE, 3)
    s.curve([p(k / 20, log(k / 20 * log(10)) - 1) for k in range(24, 121)], GREY, 2.5)
    for k in range(1, 7):
        s.dot(*p(k, AT[10 ** k]), ORANGE, 7)
        s.text(p(k, 0)[0] + 6, 322, '10' + '⁰¹²³⁴⁵⁶'[k], size=16)
    s.text(p(3.9, 0)[0], p(0, 2.75)[1], t['near_curve'], at='end', size=16, bold=True)
    s.text(p(4.3, 0)[0], p(0, .85)[1], t['bound'], at='start', size=16, bold=True)
    s.text(74, 24, t['cups'], at='start', size=15)
    s.text(520, 350, t['stone'], size=15)
    return s


def three(t, num):
    s = Sheet(700, 250)
    for i, (name, end) in enumerate(zip(t['names'], t['ends'], strict=True)):
        x, top = 60 + 215 * i, (76, 96, 146)[i]
        s.path(f'M{x} {top}H{x + 150}V158Q{x + 150} 188 {x + 120} 188H{x + 30}Q{x} 188 {x} 158Z', OIL, opacity=.75)
        s.path(f'M{x} 66V158Q{x} 188 {x + 30} 188H{x + 120}Q{x + 150} 188 {x + 150} 158V66', stroke=INK, width=3)
        if i < 2:
            s.line(x, 66, x, 12, INK, 3, '7 6')
            s.line(x + 150, 66, x + 150, 12, INK, 3, '7 6')
            s.arrow(x + 75, top + 44, x + 75, 20 + 26 * i, ORANGE, 4, head=14)
        else:
            s.line(x, 118, x + 150, 118, INK, 1.5, '6 5')
            s.text(x + 158, 123, 1, at='start', size=16, bold=True)
        s.text(x + 75, 214, name, size=16, bold=True)
        s.text(x + 75, 237, end, size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bowl, blocks, cupboard, curve, three, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
