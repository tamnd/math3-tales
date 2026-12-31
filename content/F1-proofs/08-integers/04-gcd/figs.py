"""The seven pictures of F1 8.4: the gate, the first cut, all six cuts, the way up, the wrong pair, the half and the map."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUTS, LEFT, RIGHT, ROD

STONE = '#cfc8b8'
MASON = ('edmund', dict(coat='#7d6a55', hair='#8f8f8f', h=134))
TEXT = {
    'en': dict(
        wall='old wall', gate='gate', rock='rock', long='long cord', short='short cord', out='sticks out', cat='for the cat', off='cut off, for the cat', cut='cut here',
        start='start', after='after cut', keep='Alice keeps', good='keep 3 and 2', bad='keep 8 and 2', fits=['rod 1 fits both', 'rod 2 fits both, but not 3'],
        half='half', cases=['The short cord is at most half', 'The short cord is more than half'], rest='remainder',
        boxes=['8.2: sums and differences', 'fits both, so fits what sticks out', '8.3: one remainder', 'smaller than the short cord', 'The same rods', 'with each step, down and up', 'It stops',
               'whole numbers cannot fall for ever', 'The last remainder that is not 0', 'is the greatest common divisor', 'Quick', 'less than half in two steps'],
        titles=['A gate with a gap of 252 fingers on the left and a gap of 198 fingers on the right. The mason stands beside it',
                'Two cords of 252 and 198 fingers. The long one is cut where the short one ends, and pieces of 198 and 54 are left',
                'Pairs of cords after each cut, from 252 and 198 down to 18 and 18, and beside them in grey the pieces for the cat',
                'Cords of 18, 36, 54, 198 and 252 fingers with marks at each 18 fingers',
                'Cords of 8 and 3 fingers. On the left the short cord and the remainder are kept, on the right the long cord and the remainder',
                'Two long cords. In both cases the remainder ends before the half of the long cord',
                'A map: from 8.2 comes that the rods stay the same, from 8.3 that it stops and that it is quick, and the first two lead to the answer']),
    'vi': dict(
        wall='tường cũ', gate='cổng', rock='vách núi', long='sợi dài', short='sợi ngắn', out='thừa ra', cat='phần của mèo', off='cắt ra cho mèo', cut='cắt ở đây',
        start='lúc đầu', after='sau nhát', keep='Alice giữ', good='giữ 3 và 2', bad='giữ 8 và 2', fits=['thước 1 vừa cả hai', 'thước 2 vừa cả hai, nhưng không vừa 3'],
        half='một nửa', cases=['Sợi ngắn không quá nửa sợi dài', 'Sợi ngắn dài quá nửa sợi dài'], rest='số dư',
        boxes=['8.2: tổng và hiệu', 'vừa cả hai thì vừa mẩu thừa', '8.3: có đúng một số dư', 'nhỏ hơn sợi ngắn', 'Thước vẫn y nguyên', 'qua mỗi bước, xuống và lên', 'Phải dừng',
               'số nguyên không giảm mãi', 'Số dư cuối cùng khác 0', 'là ước chung lớn nhất', 'Nhanh', 'hai bước, chưa đến một nửa'],
        titles=['Cái cổng có chỗ trống 252 đốt bên trái và 198 đốt bên phải. Bác thợ đá đứng bên cạnh',
                'Hai sợi dây 252 đốt và 198 đốt. Sợi dài bị cắt ở chỗ sợi ngắn kết thúc, còn lại khúc 198 và mẩu 54',
                'Các cặp dây sau mỗi nhát cắt, từ 252 và 198 xuống 18 và 18, bên cạnh là các khúc màu xám của mèo',
                'Các sợi dây 18, 36, 54, 198 và 252 đốt, cứ 18 đốt có một vạch',
                'Hai sợi dây 8 đốt và 3 đốt. Bên trái giữ sợi ngắn và số dư, bên phải giữ sợi dài và số dư',
                'Hai sợi dài. Trong cả hai trường hợp, số dư kết thúc trước điểm giữa của sợi dài',
                'Sơ đồ: từ 8.2 suy ra thước vẫn y nguyên, từ 8.3 suy ra phải dừng và nhanh, hai điều đầu dẫn đến đáp số']),
}


def cord(s, x, y, long, colour=BLUE, opacity=.35, words=None, h=22, size=16, bold=True):
    s.rect(x, y, long, h, colour, INK, 1.3, r=4, opacity=opacity)
    if words is not None:
        s.text(x + long / 2, y + h / 2 + 6, words, size=size, bold=bold)


def wall(s, x1, x2, top, y):
    """Rows of stones between x1 and x2."""
    for i, z in enumerate(range(top, y, 26)):
        s.rect(x1, z, x2 - x1, 26, STONE, INK, 1.2)
        for x in range(x1 + (22 if i % 2 else 40), x2 - 4, 40):
            s.line(x, z, x, z + 26, INK, 1.2)


def gate(t, num):
    s, u, y = Sheet(700, 290), .95, 220
    a = 72
    b = a + LEFT * u
    c = b + 100
    d = c + RIGHT * u
    s.line(8, y, 692, y, GREY, 2)
    wall(s, 8, a, 116, y)
    s.poly([(d, y), (d, 116), (d + 14, 88), (d + 50, 74), (692, 96), (692, y)], '#b9b4a8', INK, 1.5)
    for x in (b, c - 10):
        s.rect(x, 82, 10, y - 82, '#8a6b45', INK, 1.2)
    for k in range(5):
        s.rect(b + 14 + k * 15, 104, 9, y - 110, '#d9c4a0', INK, 1.2)
    for z in (122, 194):
        s.line(b + 12, z, c - 12, z, '#8a6b45', 4)
    s.text((b + c) / 2, 70, t['gate'], bold=True)
    s.text(8, 104, t['wall'], at='start', size=15)
    s.text((d + 692) / 2, 62, t['rock'], size=15)
    s.add(kit.person(MASON, a + 130, y, 1.2, 1, 20))
    s.size(a, y + 22, b, y + 22)
    s.text((a + b) / 2, y + 48, LEFT, bold=True, size=18)
    s.size(c, y + 22, d, y + 22)
    s.text((c + d) / 2, y + 48, RIGHT, bold=True, size=18)
    return s


def first(t, num):
    s, x, u = Sheet(700, 300), 120, 2.2
    a, b = LEFT * u, RIGHT * u
    s.text(x - 14, 56, t['long'], at='end')
    s.text(x - 14, 92, t['short'], at='end')
    cord(s, x, 38, a)
    s.text(x + b / 2, 55, RIGHT, bold=True)
    s.text(x, 28, f'{LEFT} = {RIGHT} + {LEFT - RIGHT}', at='start', bold=True)
    cord(s, x, 74, b, words=RIGHT)
    s.rect(x + b, 38, a - b, 22, ORANGE, INK, 1.3, r=4, opacity=.55)
    s.text(x + b + (a - b) / 2, 55, LEFT - RIGHT, bold=True)
    s.text(x + b + (a - b) / 2, 26, t['out'], size=15)
    s.line(x + b, 30, x + b, 118, INK, 2, '6 5')
    s.text(x + b + 8, 116, t['cut'], at='start', size=15)
    s.arrow(350, 122, 350, 158, INK, 2.5)
    s.text(x - 14, 196, t['long'], at='end')
    s.text(x - 14, 232, t['short'], at='end')
    cord(s, x, 178, b, words=RIGHT)
    cord(s, x, 214, a - b, ORANGE, .55, LEFT - RIGHT)
    s.line(8, 246, 692, 246, PALE, 1)
    cord(s, x + 130, 262, b, GREY, .25, RIGHT)
    s.text(x + 118, 279, t['off'], at='end', size=15)
    return s


def all_cuts(t, num):
    s, x, u = Sheet(700, 440), 116, 1.32
    s.text(x, 24, t['keep'], at='start', bold=True)
    s.text(470, 24, t['cat'], at='start', bold=True)
    pairs = [(a, b) for a, b, _ in CUTS] + [(ROD, ROD)]
    for i, (a, b) in enumerate(pairs):
        y = 42 + i * 57
        s.text(x - 14, y + 23, t['start'] if i == 0 else f"{t['after']} {i}", at='end', size=15)
        for k, long in enumerate((a, b)):
            s.rect(x, y + k * 20, long * u, 16, BLUE, INK, 1.2, r=3, opacity=.5 if k else .3)
            s.text(x + long * u + 8, y + 14 + k * 20, long, at='start', size=15, bold=True)
        if i:
            cat = CUTS[i - 1][1]
            s.rect(470, y + 10, cat * .85, 16, GREY, INK, 1.2, r=3, opacity=.3)
            s.text(470 + cat * .85 + 8, y + 24, cat, at='start', size=15)
        if i:
            s.line(10, y - 9, 690, y - 9, PALE, 1)
    return s


def way_up(t, num):
    s, x, u = Sheet(700, 300), 70, 2.05
    for i, long in enumerate((ROD, 2 * ROD, 3 * ROD, RIGHT, LEFT)):
        y = 30 + i * 52
        s.text(x - 14, y + 20, long, at='end', bold=True, size=18)
        for k in range(long // ROD):
            s.rect(x + k * ROD * u, y, ROD * u, 28, BLUE, INK, 1.2, opacity=.2 if k % 2 else .45)
        n = long // ROD
        s.text(x + long * u + 9, y + 20, f'{n} · {ROD}', at='start', size=15)
    return s


def wrong_pair(t, num):
    s, u = Sheet(700, 270), 30
    for x, kept, title, fits in ((40, 3, t['good'], t['fits'][0]), (380, 8, t['bad'], t['fits'][1])):
        s.text(x, 26, title, at='start', bold=True, size=18)
        for j, long in enumerate((8, 3)):
            y = 46 + j * 40
            keep = long == kept
            for k in range(long):
                left = long == 8 and k >= 6
                s.rect(x + k * u, y, u, 28, ORANGE if left else BLUE if keep else GREY, INK, 1.2, opacity=.55 if left else .35 if keep else .12)
            s.text(x + long * u + 10, y + 20, long, at='start', bold=keep)
        s.line(x + 6 * u, 40, x + 6 * u, 120, INK, 2, '6 5')
        for j, long in enumerate((kept, 2)):
            y = 152 + j * 36
            for k in range(long):
                s.rect(x + k * u, y, u, 26, ORANGE if j else BLUE, INK, 1.2, opacity=.55 if j else .35)
            s.text(x + long * u + 10, y + 19, long, at='start', bold=True)
        s.text(x, 252, fits, at='start', size=15)
    s.line(350, 14, 350, 256, PALE, 2)
    return s


def halves(t, num):
    s, w = Sheet(700, 330), 560
    x = 70
    for i, (part, n) in enumerate(((.4, 2), (.64, 1))):
        y = 48 + i * 152
        s.text(x, y - 18, t['cases'][i], at='start', bold=True)
        s.rect(x, y, w, 26, SAND, INK, 1.3, r=4)
        s.text(x - 8, y + 19, 'a', at='end', italic=True, size=18)
        for k in range(n):
            s.rect(x + k * part * w, y + 38, part * w, 26, BLUE, INK, 1.3, r=4, opacity=.35)
            s.text(x + (k + .5) * part * w, y + 57, 'b', italic=True, size=18)
        s.rect(x + n * part * w, y + 38, (1 - n * part) * w, 26, ORANGE, INK, 1.3, r=4, opacity=.55)
        s.rect(x, y + 76, (1 - n * part) * w, 26, ORANGE, INK, 1.3, r=4, opacity=.55)
        s.text(x + (1 - n * part) * w / 2, y + 95, t['rest'], size=15)
        s.line(x + w / 2, y - 8, x + w / 2, y + 108, INK, 2, '6 5')
        s.text(x + w / 2 + 8, y + 108, t['half'], at='start', size=15)
    return s


def lies_on(t, num):
    s, b = Sheet(700, 350), t['boxes']

    def box(x, y, w, k, fill='#fff'):
        s.rect(x, y, w, 66, fill, INK, r=9)
        s.text(x + w / 2, y + 28, b[2 * k], bold=True)
        s.text(x + w / 2, y + 51, b[2 * k + 1], size=14)

    box(20, 12, 280, 0, SAND)
    box(390, 12, 270, 1, SAND)
    box(10, 138, 220, 2)
    box(240, 138, 240, 3)
    box(490, 138, 200, 5)
    box(110, 268, 300, 4, '#fbe3cf')
    for x1, y1, x2, y2 in ((140, 82, 122, 134), (460, 82, 380, 134), (570, 82, 588, 134), (130, 208, 200, 264), (350, 208, 310, 264)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((gate, first, all_cuts, way_up, wrong_pair, halves, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
