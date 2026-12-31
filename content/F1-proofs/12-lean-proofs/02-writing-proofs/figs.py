"""The six pictures of F1 12.2: the scales, 25 counters, one letter for two numbers, scrap and fair copy, three pages, what lies on what."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PARTS, SIDE, K

GOOD, WOOD = '#398d76', '#b9a27e'
KEEPER = ('dealer', dict(coat='#5b6470', hair='#4a4038'))
TEXT = {
    'en': dict(
        easy='easy', full='pairs', left='one left over', same='the same number', frac='so a/b = 1, and its square is 1', want='want: a is even', odd='what if a is odd?', five='5 · 5 = 25, one left over',
        sq='then a² is odd', have='but a² is even', scrap='scrap paper: from the goal', fair='fair copy: from what is given',
        f=['Let n be an odd number.', 'There is a k with n = 2k + 1.', 'n² = 2(2k² + 2k) + 1.', 'So n² is odd.'], little='too little', much='too much', right='a place of its own', easy6='line 6: easy', plan='plan?', lemma='lemma', by='by the lemma',
        lem='Lemma: n² even, so n even', root='An odd number has an odd square', tree=['suppose: a/b in lowest terms', 'a² = 2b²', 'a is even', 'b² = 2c²', 'b is even', '2 divides both'], against='against lowest terms',
        titles=['A pair of scales in balance: on the left a slip with the word easy, on the right an empty slip', 'Five rows of five counters in four parts: 16, 4, 4 and 1',
                'Two bars of the same length, both named 2k, for a and for b', 'On the left a scrap of paper that starts with the goal, on the right a page with four sentences in order',
                'Three pages: one with a hole at line 6, one full of lines, one with a separate lemma', 'A tree: the lemma stands beside the chain and carries the steps a is even and b is even']),
    'vi': dict(
        easy='dễ', full='thành đôi', left='thừa một viên', same='cùng một số', frac='vậy a/b = 1, và bình phương là 1', want='muốn có: a chẵn', odd='nếu a lẻ thì sao?', five='5 · 5 = 25, thừa một viên',
        sq='thì a² lẻ', have='nhưng a² chẵn', scrap='giấy nháp: từ đích đi ngược', fair='bản sạch: từ điều đã cho',
        f=['Gọi n là một số lẻ.', 'Có một số k sao cho n = 2k + 1.', 'n² = 2(2k² + 2k) + 1.', 'Vậy n² là số lẻ.'], little='ít quá', much='nhiều quá', right='có chỗ riêng', easy6='dòng 6: dễ', plan='đường đi?', lemma='bổ đề', by='theo bổ đề',
        lem='Bổ đề: n² chẵn thì n chẵn', root='Số lẻ có bình phương lẻ', tree=['giả sử: a/b tối giản', 'a² = 2b²', 'a chẵn', 'b² = 2c²', 'b chẵn', '2 là ước chung'], against='trái với tối giản',
        titles=['Cái cân thăng bằng: bên trái là mẩu giấy có chữ dễ, bên phải là mẩu giấy trắng', 'Năm hàng, mỗi hàng năm viên sỏi, tách thành bốn phần: 16, 4, 4 và 1',
                'Hai thanh dài bằng nhau, đều mang tên 2k, một cho a và một cho b', 'Bên trái là tờ giấy nháp bắt đầu từ đích, bên phải là trang giấy có bốn câu theo thứ tự',
                'Ba trang giấy: một trang thủng ở dòng 6, một trang kín đặc, một trang có bổ đề riêng', 'Hình cây: bổ đề đứng bên cạnh chuỗi các bước, đỡ bước a chẵn và bước b chẵn']),
}


def scales(t, num):
    s = Sheet(700, 270)
    s.line(20, 250, 680, 250, GREY, 2)
    s.line(350, 246, 350, 70, WOOD, 9)
    s.rect(290, 238, 120, 12, WOOD, r=4)
    s.line(190, 74, 510, 74, INK, 6)
    s.dot(350, 74, ORANGE, 9)
    for x, words in ((190, t['easy']), (510, '')):
        s.line(x, 76, x - 56, 170, GREY, 1.6)
        s.line(x, 76, x + 56, 170, GREY, 1.6)
        s.path(f'M{x - 64} 170H{x + 64}C{x + 50} 194 {x - 50} 194 {x - 64} 170Z', WOOD, INK, 1.5)
        s.rect(x - 38, 142, 76, 28, '#fff', INK, 1.5, r=2)
        if words:
            s.text(x, 162, words, italic=True, size=18)
    s.add(kit.person(KEEPER, 70, 250, 1.1), kit.cat(630, 250, .9, look=-1))
    return s


def counters(t, num):
    s, step, gap = Sheet(700, 290), 40, 24
    m = 2 * K
    x0, y0 = 60, 38
    colours = (BLUE, GOOD, GOOD, ORANGE)
    s.rect(x0 - 20, y0 - 20, m * step, m * step, BLUE, r=8, opacity=.12)
    s.rect(x0 - 20 + m * step + gap, y0 - 20, step, m * step, GOOD, r=8, opacity=.14)
    s.rect(x0 - 20, y0 - 20 + m * step + gap, m * step, step, GOOD, r=8, opacity=.14)
    for i in range(SIDE):
        for j in range(SIDE):
            part = 3 if i == m and j == m else 1 if j == m else 2 if i == m else 0
            s.dot(x0 + j * step + gap * (j == m), y0 + i * step + gap * (i == m), colours[part], 13)
    for i in range(m):
        for j in range(0, m, 2):
            s.line(x0 + j * step + 13, y0 + i * step, x0 + (j + 1) * step - 13, y0 + i * step, BLUE, 3)
    for j in range(0, m, 2):
        y = y0 + m * step + gap
        s.line(x0 + j * step + 13, y, x0 + (j + 1) * step - 13, y, GOOD, 3)
        x = x0 + m * step + gap
        s.line(x, y0 + j * step + 13, x, y0 + (j + 1) * step - 13, GOOD, 3)
    rows = ((BLUE, f'{PARTS[0]} = 4 · 4', t['full']), (GOOD, f'{PARTS[1]} = 4 · 1', t['full']), (GOOD, f'{PARTS[2]} = 1 · 4', t['full']), (ORANGE, f'{PARTS[3]} = 1 · 1', t['left']))
    for i, (colour, words, note) in enumerate(rows):
        y = 52 + i * 44
        s.dot(350, y, colour, 10)
        s.text(374, y + 6, words, at='start', bold=True, size=18)
        s.text(480, y + 6, note, colour, at='start', size=16)
    s.line(340, 212, 640, 212, GREY, 1.5)
    s.text(374, 240, f'{" + ".join(map(str, PARTS))} = {sum(PARTS)}', at='start', bold=True, size=18)
    return s


def twins(t, num):
    s = Sheet(700, 250)
    for y, name in ((30, 'a'), (96, 'b')):
        s.text(54, y + 27, name, bold=True, italic=True, size=22)
        for i in range(2):
            s.rect(80 + i * 130, y, 130, 40, BLUE if i == 0 else GOOD, INK, 1.5, opacity=.75)
            s.text(145 + i * 130, y + 27, 'k', '#fff', bold=True, italic=True, size=19)
    s.line(340, 20, 340, 146, ORANGE, 2, '6 5')
    s.text(354, 88, t['same'], ORANGE, at='start', size=17, bold=True)
    s.text(210, 186, t['frac'], size=17, bold=True)
    s.line(20, 230, 680, 230, GREY, 2)
    s.add(kit.person(KEEPER, 560, 230, 1.15, look=-1), kit.person('oliver', 640, 230, 1.05, look=-1))
    return s


def sheets(t, num):
    s = Sheet(700, 350)
    s.text(170, 24, t['scrap'], size=16, bold=True)
    s.text(530, 24, t['fair'], size=16, bold=True)
    s.path('M24 44L316 38L322 330L18 334Z', '#f6e7b8', INK, 1.6)
    s.rect(370, 40, 312, 292, '#fff', INK, 1.8)
    ys = (296, 240, 184, 128)
    for y, words, colour in zip(ys, (t['want'], t['odd'], t['five'], t['sq']), (ORANGE, INK, INK, INK), strict=True):
        s.text(170, y, words, colour, size=18, italic=True, bold=colour == ORANGE)
    for a, b in zip(ys, ys[1:], strict=False):
        s.arrow(60, a - 6, 60, b + 6, GREY, 2)
    s.text(170, 76, t['have'], size=18, italic=True)
    s.path('M150 88L190 108M190 88L150 108', stroke=ORANGE, width=3)
    for i, words in enumerate(t['f']):
        y = 80 + i * 68
        s.text(414, y + 5, words, at='start', size=17)
        if i < 3:
            s.arrow(391, y + 8, 391, y + 58, BLUE, 2)
    return s


def pages(t, num):
    s = Sheet(700, 300)
    for x, head in ((30, t['little']), (255, t['much']), (480, t['right'])):
        s.rect(x, 40, 190, 240, '#fff', INK, 1.8)
        s.text(x + 95, 26, head, bold=True, size=17)
    for i in range(10):
        y = 62 + i * 22
        if i == 5:
            s.rect(44, y - 13, 162, 24, ORANGE, r=4, opacity=.25)
            s.text(125, y + 5, t['easy6'], ORANGE, size=15, bold=True)
        else:
            s.line(46, y, 120 + (i * 37) % 80, y, GREY, 4)
    for i in range(33):
        s.line(268, 50 + i * 6.9, 400 + (i * 23) % 34, 50 + i * 6.9, GREY, 2.6)
    s.rect(300, 144, 100, 32, '#fff', ORANGE, 2, r=6)
    s.text(350, 166, t['plan'], ORANGE, bold=True, size=16)
    s.rect(492, 52, 166, 70, GOOD, GOOD, 2, r=6, opacity=.18)
    s.text(575, 72, t['lemma'], GOOD, bold=True, size=16)
    for i in range(2):
        s.line(506, 88 + i * 18, 610 + i * 20, 88 + i * 18, GREY, 4)
    for i in range(6):
        y = 146 + i * 23
        if i in (2, 4):
            s.rect(492, y - 12, 166, 22, GOOD, r=4, opacity=.18)
            s.text(575, y + 5, t['by'], GOOD, size=14, bold=True)
        else:
            s.line(500, y, 590 + (i * 31) % 60, y, GREY, 4)
    return s


def tree(t, num):
    s = Sheet(700, 440)
    ys = [16 + i * 72 for i in range(6)]
    x, w = 80, 236
    for y, words in zip(ys, t['tree'], strict=True):
        s.rect(x, y, w, 42, SAND, INK, 1.8, r=8)
        s.text(x + w / 2, y + 27, words, bold=True)
    for a, b in zip(ys, ys[1:], strict=False):
        s.arrow(x + w / 2, a + 44, x + w / 2, b - 2)
    s.rect(420, 60, 256, 42, PALE, INK, 1.8, r=8)
    s.text(548, 87, t['root'], size=15)
    s.arrow(548, 104, 548, 192, GOOD, 3)
    s.rect(420, 196, 256, 46, GOOD, GOOD, 2.4, r=8, opacity=.2)
    s.text(548, 225, t['lem'], bold=True, size=16)
    s.arrow(418, 212, 320, ys[2] + 24, GOOD, 3)
    s.arrow(440, 244, 320, ys[4] + 18, GOOD, 3)
    s.path(f'M{x} {ys[0] + 21}C10 80 10 340 {x - 8} {ys[5] + 18}', stroke=ORANGE, width=2.6)
    s.poly([(x - 1, ys[5] + 21), (x - 14, ys[5] + 20), (x - 8, ys[5] + 9)], ORANGE, ORANGE)
    s.text(x + w + 16, ys[5] + 27, t['against'], ORANGE, at='start', bold=True)
    return s


def draw(lang, t, num):
    pictures = (scales, counters, twins, sheets, pages, tree)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
