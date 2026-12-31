"""The six pictures of N1 13.1. The windows, the marks and the errors come from the machine in sums.py."""
from math import log10

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EIGHT, LEAK, NINE, bounds, show

BRASS = '#d9b44a'
TEXT = {
    'en': dict(
        thousand=',', true='true number', eight='at eight', nine='at nine', minus='difference', last='last digit kept: the tens', point='decimal point',
        gap1='0.1 apart', gap2='1 apart', move='13.4 goes to 13', singly='one after the other', together='first with each other', lost='300 swallowed', arrives='all 300 arrive', times='a hundred times',
        first='eight: 62,384', second='nine: 62,357', same='equal in both, cancelled', left='what is left', truth='true: 27', fuzzy='uncertain: up to 5 on each side', wide='uncertain: up to 10',
        step='step h (metres)', error='error', method='method error', rounding='largest rounding error', best='best: about 0.04', short='short steps', long='long steps',
        road=[('Each result is rounded', 'by at most one part in 2,000'),
              [('Large plus small', 'the small one is', 'swallowed'), ('Near minus near', 'the good digits', 'cancel'), ('Divided by a small step', 'the error grows', 'like 1/h')],
              [('Small ones first',), ('Measure the difference',), ('A middle step,', 'or subtract on paper')]],
        titles=['Two brass boxes with four windows. 62,384 goes in and 62,380 stands in the windows. 62,357 goes in and 62,360 stands there',
                'A ruler from 5 to 15. Up to 10 the marks are close together, after 10 they are ten times as far apart. An arrow moves 13.4 to the mark 13',
                'Above, a hundred small boxes with a 3 come one by one to the number 62,380, which stays the same. Below, they first make 300, and the sum is 62,680',
                'Two long bars that are almost equal. Their equal parts are crossed out. Below, magnified, the difference 27 with an uncertain part of 10 on each side',
                'Two lines over the step from 0.0001 to 0.1. The method error rises with the step, the rounding error falls. They cross at about 0.04',
                'One box above, three boxes below it, and a remedy under each of the three']),
    'vi': dict(
        thousand='\u202f', true='số thật', eight='tám giờ', nine='chín giờ', minus='hiệu', last='hàng cuối giữ được: hàng chục', point='dấu phẩy',
        gap1='cách nhau 0,1', gap2='cách nhau 1', move='13,4 về 13', singly='vào lần lượt', together='cộng với nhau trước', lost='mất cả 300', arrives='đủ cả 300 tới nơi', times='một trăm lần',
        first='tám giờ: 62\u202f384', second='chín giờ: 62\u202f357', same='giống nhau, bị triệt tiêu', left='phần còn lại', truth='đúng: 27', fuzzy='có thể lệch tới 5 ở mỗi phía', wide='có thể lệch tới 10',
        step='bước h (mét)', error='sai số', method='sai số phương pháp', rounding='sai số làm tròn lớn nhất', best='tốt nhất: khoảng 0,04', short='bước ngắn', long='bước dài',
        road=[('Kết quả nào cũng bị làm tròn', 'lệch nhiều nhất một phần 2000'),
              [('Số lớn cộng số nhỏ', 'số nhỏ bị', 'nuốt mất'), ('Hai số gần nhau trừ nhau', 'các chữ số chắc', 'triệt tiêu'), ('Chia cho bước nhỏ', 'sai số tăng', 'như 1/h')],
              [('Cộng số nhỏ trước',), ('Đo thẳng cái hiệu',), ('Bước vừa phải,', 'hoặc trừ trên giấy')]],
        titles=['Hai chiếc hộp đồng có bốn ô cửa. Đưa vào 62384 thì các ô cửa hiện 62380. Đưa vào 62357 thì hiện 62360',
                'Cây thước từ 5 đến 15. Đến 10 các vạch sát nhau, sau 10 các vạch thưa gấp mười. Mũi tên dời 13,4 về vạch 13',
                'Bên trên, một trăm ô nhỏ ghi số 3 lần lượt đi tới số 62380, và số ấy không đổi. Bên dưới, các số 3 gộp thành 300 trước, và tổng là 62680',
                'Hai thanh dài gần bằng nhau. Phần giống nhau bị gạch đi. Bên dưới, phóng to, là hiệu 27 với phần nhòe 10 ở mỗi phía',
                'Hai đường theo bước từ 0,0001 đến 0,1. Sai số phương pháp tăng theo bước, sai số làm tròn giảm. Hai đường cắt nhau ở khoảng 0,04',
                'Một ô ở trên, ba ô ở dưới, và dưới mỗi ô là một cách chữa']),
}


def group(t, n):
    return f'{int(n):,}'.replace(',', t['thousand'])


def windows(t, num):
    s = Sheet(700, 300)
    for k, (n, words) in enumerate(((EIGHT, t['eight']), (NINE, t['nine']))):
        x = 60 + 330 * k
        s.text(x + 125, 28, words, size=15)
        s.text(x + 125, 54, group(t, n), bold=True, size=19)
        s.arrow(x + 125, 64, x + 125, 92)
        s.rect(x, 96, 250, 120, BRASS, INK, 2, 14)
        s.line(x + 250, 180, x + 272, 180, INK, 5)
        s.line(x + 272, 180, x + 272, 142, INK, 5)
        s.dot(x + 272, 138, INK, 7)
        seen = str(int(show(n)))
        for i, digit in enumerate(seen[:4]):
            s.rect(x + 22 + 42 * i, 116, 36, 50, '#fff', INK, 1.5, 4)
            s.text(x + 40 + 42 * i, 150, digit, ORANGE if i == 3 else INK, size=24, bold=True)
        s.text(x + 208, 150, '0', '#6d5a1c', size=24)
        s.poly([(x + 222, 176), (x + 216, 190), (x + 228, 190)], INK)
        s.arrow(x + 166, 256, x + 166, 172, ORANGE, 2.2)
        s.text(x + 125, 278, t['last'], ORANGE, size=15)
        s.line(x + 222, 194, x + 222, 226, GREY, 1.2)
        s.text(x + 180, 242, t['point'], at='start', size=14)
    return s


def ruler(t, num):
    s = Sheet(700, 190)

    def at(v):
        return 30 + 64 * (v - 5)
    s.rect(18, 76, 664, 60, SAND, INK, 1.5, 4)
    for k in range(50, 100):
        s.line(at(k / 10), 76, at(k / 10), 92 if k % 10 else 106, INK, 1)
    for v in range(5, 16):
        s.line(at(v), 76, at(v), 106, INK, 2)
        s.text(at(v), 126, v, size=15)
    s.line(at(5), 162, at(10) - 4, 162, BLUE, 2)
    s.text(at(7.5), 182, t['gap1'], BLUE, size=15)
    s.line(at(10) + 4, 162, at(15), 162, ORANGE, 2)
    s.text(at(12.5), 182, t['gap2'], ORANGE, size=15)
    x = at(13.4)
    s.dot(x, 48, ORANGE, 5)
    s.arrow(x - 4, 50, at(13) + 2, 73, ORANGE, 2)
    s.text(x, 30, t['move'], bold=True)
    return s


def orders(t, num):
    s = Sheet(700, 330)
    start, total = group(t, show(EIGHT)), group(t, show(show(EIGHT) + 300))
    s.text(20, 28, t['singly'], at='start', bold=True)
    for i in range(3):
        x = 20 + 196 * i
        s.cell(x, 50, 112, 48, start, fill='#fff', opacity=1)
        s.arrow(x + 118, 74, x + 188, 74)
        s.cell(x + 134, 34, 32, 30, '3', fill=ORANGE, opacity=.25)
    s.cell(608, 50, 80, 48, start, fill='#fff', opacity=1)
    s.text(350, 128, t['times'] + ': ' + t['lost'], ORANGE)
    s.line(20, 152, 680, 152, PALE, 1.5)
    s.text(20, 184, t['together'], at='start', bold=True)
    for i in range(5):
        s.cell(20 + 40 * i, 210, 32, 30, '3', fill=ORANGE, opacity=.25)
    s.text(236, 230, '...')
    s.cell(262, 210, 32, 30, '3', fill=ORANGE, opacity=.25)
    s.arrow(302, 225, 348, 225)
    s.cell(356, 201, 64, 48, '300', fill=ORANGE, opacity=.25)
    s.text(438, 231, '+')
    s.cell(456, 201, 100, 48, start, fill='#fff', opacity=1)
    s.arrow(562, 225, 592, 225)
    s.cell(598, 201, 90, 48, total, fill=BLUE, opacity=.2)
    s.text(350, 288, t['arrives'], BLUE)
    return s


def bars(t, num):
    s = Sheet(700, 344)
    s.text(20, 26, t['first'], at='start', bold=True)
    s.rect(20, 36, 568, 28, BLUE, opacity=.45)
    s.rect(588, 36, 24, 28, ORANGE, opacity=.6)
    s.text(20, 92, t['second'], at='start', bold=True)
    s.rect(20, 102, 508, 28, BLUE, opacity=.45)
    s.rect(528, 102, 24, 28, ORANGE, opacity=.6)
    s.line(20, 144, 526, 144, GREY, 1.5)
    s.text(272, 164, t['same'], '#555', size=15)
    s.text(690, 26, t['fuzzy'], ORANGE, at='end', size=15)
    s.line(540, 134, 180, 232, GREY, 1.2, '5 5')
    s.line(600, 68, 450, 232, GREY, 1.2, '5 5')
    s.text(20, 226, t['left'], at='start', size=15)
    u = 10
    s.rect(180, 236, u * (int(LEAK) - 10), 34, BLUE, opacity=.45)
    s.rect(180 + u * 17, 236, u * 20, 34, ORANGE, opacity=.55)
    for v in range(0, 41, 10):
        s.line(180 + u * v, 280, 180 + u * v, 286, GREY, 1.3)
        s.text(180 + u * v, 303, v, '#666', size=14)
    s.line(180, 280, 590, 280, GREY, 1.5)
    s.line(450, 230, 450, 286, INK, 2)
    s.text(480, 226, t['truth'], at='start', bold=True)
    s.text(450, 332, t['wide'], ORANGE, size=15)
    return s


def valley(t, num):
    s = Sheet(700, 380)

    def at(h, e):
        return 110 + 170 * (log10(h) + 4), 300 - 47 * (log10(e) + 3)
    for k in range(-3, 3):
        s.line(*at(1e-4, 10.0**k), *at(.1, 10.0**k), PALE, 1)
        s.text(100, at(1e-4, 10.0**k)[1] + 5, num(10.0**k, max(0, -k)), '#666', at='end', size=14)
    for k in range(-4, 0):
        s.line(at(10.0**k, 1)[0], 300, at(10.0**k, 1)[0], 306, GREY, 1.3)
        s.text(at(10.0**k, 1)[0], 324, num(10.0**k, -k), '#666', size=14)
    s.line(110, 300, 640, 300, GREY, 1.5)
    s.line(110, 300, 110, 44, GREY, 1.5)
    steps = [10**(-4 + i / 20) for i in range(61)]
    s.curve([at(h, bounds(h)[0]) for h in steps if bounds(h)[0] > 1e-3], BLUE, 3.5)
    s.curve([at(h, bounds(h)[1]) for h in steps], ORANGE, 3.5)
    x, y = at(.038, bounds(.038)[0])
    s.line(x, y, x, 300, INK, 1.2, '4 4')
    s.dot(x, y, INK, 6)
    s.text(x, y - 34, t['best'], bold=True)
    s.text(at(.0011, 1)[0], at(1, .003)[1] + 8, t['method'], BLUE, at='start')
    s.text(at(.0006, 1)[0] + 10, at(1, 20)[1] - 4, t['rounding'], ORANGE, at='start')
    s.text(375, 352, t['step'], size=15)
    s.text(20, 28, t['error'], at='start', size=15)
    s.text(110, 372, '← ' + t['short'], '#555', at='start', size=14)
    s.text(640, 372, t['long'] + ' →', '#555', at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 322)
    (title, line), troubles, cures = t['road']
    s.rect(200, 10, 300, 68, SAND, INK, r=9)
    s.text(350, 39, title, bold=True)
    s.text(350, 61, line, size=14)
    for i, (trouble, cure) in enumerate(zip(troubles, cures, strict=False)):
        x = 12 + 232 * i
        s.arrow(350 + 80 * (i - 1), 82, x + 106, 118, INK, 2)
        s.rect(x, 122, 212, 90, '#fff', INK, r=9)
        s.text(x + 106, 149, trouble[0], bold=True, size=15)
        s.text(x + 106, 173, trouble[1], size=14)
        s.text(x + 106, 193, trouble[2], size=14)
        s.arrow(x + 106, 216, x + 106, 242, INK, 2)
        s.rect(x, 246, 212, 62, SAND, INK, r=9)
        for j, words in enumerate(cure):
            s.text(x + 106, 282 - 10 * (len(cure) - 1) + 21 * j, words, size=15)
    return s


PICTURES = [windows, ruler, orders, bars, valley, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
