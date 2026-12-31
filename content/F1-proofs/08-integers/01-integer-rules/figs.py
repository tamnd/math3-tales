"""The seven pictures of F1 8.1: the board, the empty box, the steps of two, the mirror, the shortest stone, the halves and the map."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HALVES, STEPS

MASON = ('edmund', dict(coat='#7d6a55', hair='#8f8f8f', h=134))
TEXT = {
    'en': dict(
        head='RULES OF THE YARD',
        rules=['1  the order does not matter', '2  the brackets do not matter', '3  a sum is shared out', '4  what 0 and 1 leave alone',
               '5  each number has an opposite', '6  positive with positive', '7  exactly one of three kinds', '8  there is a smallest one'],
        equal='=', take='take one away on each side', times=['times 3', 'times 2', 'times 1', 'times 0', 'times −1', 'times −2', 'times −3'],
        step='+2', mirror='mirror', before='2 is on the left of 5', after='−5 is on the left of −2', by='times −1',
        s='s', ss='s · s', call='s: the shortest stone?', other='s · s: whole, longer than 0, and shorter', gone='and so on, without a last one',
        boxes=['The board: Rules 1 to 5', 'Rules 6 and 7: positive', 'Rule 8: a smallest one', 'a · 0 = 0', '(−a)(−b) = ab', 'a · a > 0 if a is not 0', '1 is positive',
               'Nothing lies between 0 and 1'],
        titles=['The mason and Oliver stand beside a board with eight short rules, and Oliver holds a piece of chalk',
                'Two boxes named 5 times 0 are equal to one such box. One box is crossed out on each side',
                'Seven bars from −6 up to 6, each 2 higher than the one before',
                'A number line with a mirror at 0: 2 and 5 on the right, −2 and −5 on the left',
                'The space between 0 and 1 with a stone of length s and a shorter stone of length s times s',
                'Bars of length one half, one quarter, one eighth, one sixteenth and one thirty-second between 0 and 1',
                'A map with arrows from the rules of the board to the facts of the tale']),
    'vi': dict(
        head='NỘI QUY BÃI ĐÁ',
        rules=['1  thứ tự không quan trọng', '2  đặt ngoặc ở đâu cũng được', '3  nhân tổng: nhân từng số hạng', '4  cộng 0, nhân 1: giữ nguyên',
               '5  số nào cũng có số đối', '6  dương gặp dương', '7  đúng một trong ba loại', '8  có một số nhỏ nhất'],
        equal='=', take='bớt ở mỗi bên một hộp', times=['nhân 3', 'nhân 2', 'nhân 1', 'nhân 0', 'nhân −1', 'nhân −2', 'nhân −3'],
        step='+2', mirror='gương', before='2 ở bên trái 5', after='−5 ở bên trái −2', by='nhân −1',
        s='s', ss='s · s', call='s: viên ngắn nhất chăng?', other='s · s: tròn đốt, dài hơn 0, mà lại ngắn hơn s', gone='cứ như vậy, không có viên cuối',
        boxes=['Bảng: Điều 1 đến Điều 5', 'Điều 6 và 7: số dương', 'Điều 8: có số nhỏ nhất', 'a · 0 = 0', '(−a)(−b) = ab', 'a · a > 0 nếu a khác 0', '1 là số dương',
               'Giữa 0 và 1 không có gì'],
        titles=['Bác thợ đá và Oliver đứng cạnh tấm bảng có tám điều ngắn, Oliver cầm viên phấn',
                'Hai hộp ghi 5 nhân 0 bằng một hộp như thế. Mỗi bên gạch đi một hộp',
                'Bảy cột từ −6 lên đến 6, cột sau cao hơn cột trước 2',
                'Trục số có tấm gương đặt ở số 0: 2 và 5 ở bên phải, −2 và −5 ở bên trái',
                'Khoảng giữa 0 và 1 có viên đá dài s và một viên ngắn hơn dài s nhân s',
                'Các thanh dài một phần hai, một phần tư, một phần tám, một phần mười sáu và một phần ba mươi hai giữa 0 và 1',
                'Sơ đồ có mũi tên đi từ các điều trên bảng đến những điều trong truyện']),
}


def board(t, num):
    s = Sheet(700, 350)
    s.line(20, 330, 680, 330, GREY, 2)
    s.rect(196, 14, 330, 262, '#33413a', '#8a6b45', 7, r=6)
    for x in (226, 496):
        s.line(x, 280, x, 330, '#8a6b45', 7)
    s.text(361, 46, t['head'], '#fff', size=17, bold=True)
    for i, words in enumerate(t['rules']):
        s.text(222, 78 + i * 25, words, '#fff', at='start', size=16)
    s.rect(552, 176, 7, 20, '#fff', GREY, 1)
    s.add(kit.person(MASON, 110, 330, 1.45, 1, 20), kit.person('oliver', 610, 330, 1.45, -1, 30))
    return s


def boxes(t, num):
    s, y, word = Sheet(700, 230), 60, '5 · 0'
    for x, colour in ((70, BLUE), (210, ORANGE), (470, ORANGE)):
        s.rect(x, y, 120, 84, colour, INK, r=6, opacity=.2)
        s.text(x + 60, y + 49, word, size=22, bold=True)
    s.text(200, y + 50, '+', size=22, bold=True)
    s.text(400, y + 52, t['equal'], size=28, bold=True)
    for x in (210, 470):
        s.line(x + 8, y + 76, x + 112, y + 8, INK, 3)
    s.path('M270 160V186H530V160', stroke=GREY, width=1.5)
    s.text(400, 212, t['take'], size=16)
    return s


def steps(t, num):
    s, u, y0 = Sheet(700, 350), 20, 170
    s.line(30, y0, 670, y0, INK, 1.5)
    for i, (_, value) in enumerate(STEPS):
        x = 48 + i * 90
        top = y0 - value * u if value > 0 else y0
        if value:
            s.rect(x, top, 62, abs(value) * u, ORANGE if value > 0 else BLUE, r=4, opacity=.55)
        s.text(x + 31, y0 - value * u + (-10 if value >= 0 else 24), num(value), bold=True, size=18)
        s.text(x + 31, 334, t['times'][i], size=15)
        if i:
            s.text(x - 14, y0 - (value - 1) * u + 4, t['step'], size=14)
    return s


def mirror(t, num):
    s, u, x0, y = Sheet(700, 270), 50, 350, 150
    s.arrow(40, y, 664, y, GREY, 2)
    for v in range(-6, 7):
        s.line(x0 + v * u, y - 5, x0 + v * u, y + 5, GREY, 1.5)
        s.text(x0 + v * u, y + 26, num(v), size=15, bold=abs(v) in (2, 5))
    s.rect(x0 - 4, 62, 8, 82, '#b9cfe6', INK, 1)
    s.text(x0, 50, t['mirror'], size=15)
    for v, colour in ((2, BLUE), (5, ORANGE)):
        s.dot(x0 + v * u, y, colour, 9)
        s.dot(x0 - v * u, y, colour, 9)
    s.path(f'M{x0 + 100} {y - 14}C{x0 + 80} 100 {x0 - 80} 100 {x0 - 92} {y - 20}', stroke=BLUE, width=2)
    s.arrow(x0 - 92, y - 20, x0 - 98, y - 11, BLUE, 2, head=8)
    s.path(f'M{x0 + 250} {y - 14}C{x0 + 200} 45 {x0 - 200} 45 {x0 - 242} {y - 22}', stroke=ORANGE, width=2)
    s.arrow(x0 - 242, y - 22, x0 - 248, y - 11, ORANGE, 2, head=8)
    s.text(x0 + 175, y + 62, t['before'], size=16)
    s.text(x0 - 175, y + 62, t['after'], size=16)
    s.arrow(x0 + 60, y + 90, x0 - 60, y + 90, INK, 2)
    s.text(x0, y + 82, t['by'], size=15)
    return s


def shortest(t, num):
    s, x0, w, v = Sheet(700, 260), 60, 580, .62
    s.line(x0, 210, x0 + w, 210, INK, 2)
    for x, word in ((0, 0), (1, 1)):
        s.line(x0 + x * w, 200, x0 + x * w, 220, INK, 2)
        s.text(x0 + x * w, 242, word, bold=True, size=18)
    for y, long, colour, name, words in ((60, v, BLUE, t['s'], t['call']), (140, v * v, ORANGE, t['ss'], t['other'])):
        s.text(x0, y - 10, words, at='start')
        s.rect(x0, y, long * w, 34, colour, INK, r=4, opacity=.35)
        s.text(x0 + long * w / 2, y + 23, name, bold=True, size=18)
        s.line(x0 + long * w, y + 36, x0 + long * w, 210, GREY, 1.5, '4 5')
    return s


def halves(t, num):
    s, x0, w = Sheet(700, 300), 60, 580
    for i, h in enumerate(HALVES):
        s.rect(x0, 20 + i * 38, float(h) * w, 26, ORANGE, INK, 1.2, r=3, opacity=.4)
        s.text(x0 + float(h) * w + 12, 39 + i * 38, f'{h.numerator}/{h.denominator}', at='start', bold=True)
    s.text(x0, 230, t['gone'], at='start')
    s.line(x0, 252, x0 + w, 252, INK, 2)
    for x in (0, 1):
        s.line(x0 + x * w, 243, x0 + x * w, 261, INK, 2)
        s.text(x0 + x * w, 284, x, bold=True, size=18)
    return s


def lies_on(t, num):
    s, b = Sheet(700, 350), t['boxes']

    def box(x, y, w, words, fill='#fff', bold=False):
        s.rect(x, y, w, 44, fill, INK, r=8)
        s.text(x + w / 2, y + 28, words, size=15, bold=bold)

    box(12, 14, 214, b[0], SAND)
    box(243, 14, 214, b[1], SAND)
    box(474, 14, 214, b[2], SAND)
    box(12, 106, 214, b[3])
    box(12, 198, 214, b[4])
    box(243, 198, 214, b[5])
    box(243, 290, 214, b[6])
    box(400, 106, 288, b[7], '#fbe3cf', True)
    for x1, y1, x2, y2 in ((210, 60, 397, 122), (119, 60, 119, 103), (119, 152, 119, 195), (228, 220, 240, 220), (320, 60, 320, 195), (350, 244, 350, 287), (428, 60, 428, 103), (581, 60, 581, 103)):
        s.arrow(x1, y1, x2, y2, INK, 2, head=9)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((board, boxes, steps, mirror, shortest, halves, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
