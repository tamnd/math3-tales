"""The seven pictures of A2 1.4: three cards, an arrow that sticks out, boxes in boxes, two collections, the white card, the prices, the road."""
from math import sqrt

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import prices

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
WOOD = '#8a6a45'
TEXT = {
    'en': dict(
        cards=[('slips', '(1, 0), (0, 1)'), ('recipes', '1, x, x², x³, ...'), ('endless lists', '')], head='Jars for this shelf', reach='all that can be mixed', joins='may join', no='may not', out='all of them together',
        fault='a fault?', yes='all independent families', finite='finite ones only', inside='inside', outside='not inside', card=['This shelf has', 'a basis.'], length='length in metres', price='price', fair='proportional',
        road=[('Put one more in', 'if it cannot be mixed'), ('Boxes in boxes', 'a chain'), ('The large box', 'finitely many lines'),
              ("Zorn's lemma", 'taken on trust'), ('Nothing can join', 'that is a basis'), ('A white card', 'it says "exists"')],
        titles=['Forsolk sits on his stool in front of three cards. The first says (1, 0), (0, 1), the second 1, x, x², x³ and so on, the third has only a headline',
                'A flat plane with two arrows in it and a third arrow w in the plane. An arrow v sticks out upwards',
                'Four boxes, one inside the other, with the jars e1 to e6. Three marked jars lie in the third box. A dashed box lies round all',
                'Two collections as large frames. On the left the box round the chain lies inside the frame, on the right it lies outside',
                'Alice and Oliver before a large card with the headline Jars for this shelf. Below it: This shelf has a basis. The rest is white',
                '81 points with the price from −4 to 4 on nine levels, far from the straight line of the proportional price',
                'Six steps: put one more in, boxes in boxes, the large box, Zorn’s lemma, nothing can join, a white card']),
    'vi': dict(
        cards=[('phiếu', '(1, 0), (0, 1)'), ('công thức', '1, x, x², x³, ...'), ('dãy số vô tận', '')], head='Các lọ của kệ này', reach='mọi thứ pha được', joins='được vào', no='không được', out='gom tất cả lại',
        fault='có lỗi?', yes='mọi họ độc lập tuyến tính', finite='chỉ các họ hữu hạn', inside='nằm trong', outside='nằm ngoài', card=['Kệ này', 'có cơ sở.'], length='độ dài tính ra mét', price='giá', fair='tỉ lệ',
        road=[('Cho thêm một lọ', 'nếu không pha được'), ('Hộp trong hộp', 'một xích'), ('Hộp lớn', 'hóa đơn hữu hạn dòng'),
              ('Bổ đề Zorn', 'ta tạm tin'), ('Không thêm được', 'đó là cơ sở'), ('Tấm thẻ trắng', 'chỉ ghi chữ "có"')],
        titles=['Ông Forsolk ngồi trên ghế đẩu trước ba tấm thẻ. Tấm thứ nhất ghi (1, 0), (0, 1), tấm thứ hai ghi 1, x, x², x³ và cứ thế, tấm thứ ba chỉ có đầu đề',
                'Một mặt phẳng có hai mũi tên, và mũi tên thứ ba w cũng nằm trong mặt phẳng. Mũi tên v chĩa lên trên, ra ngoài mặt phẳng',
                'Bốn cái hộp lồng nhau với các lọ từ e1 đến e6. Ba lọ được đánh dấu nằm trong hộp thứ ba. Một hộp nét đứt bọc ngoài tất cả',
                'Hai bộ sưu tập vẽ thành hai khung lớn. Bên trái, hộp bọc cả xích nằm trong khung, bên phải thì nằm ngoài khung',
                'Alice và Oliver đứng trước một tấm thẻ lớn có đầu đề Các lọ của kệ này. Bên dưới ghi: Kệ này có cơ sở. Phần còn lại để trắng',
                '81 điểm có giá từ −4 đến 4 trên chín mức, nằm xa đường thẳng của giá tỉ lệ',
                'Sáu bước: cho thêm một lọ, hộp trong hộp, hộp lớn, bổ đề Zorn, không thêm được, tấm thẻ trắng']),
}


def cards(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#2f3040')
    s.path('M400 0L120 268H690Z', fill='#fdf6de')
    s.rect(0, 268, 700, 32, '#4a4438')
    for k, (name, words) in enumerate(t['cards']):
        x = 156 + 158 * k
        s.line(x + 75, 30, x + 75, 46, INK, 2)
        s.dot(x + 75, 30, INK, 3.5)
        s.rect(x, 46, 150, 104, '#fff', INK, 1.8, 4)
        s.text(x + 75, 70, t['head'], size=14, bold=True)
        s.line(x + 12, 80, x + 138, 80, GREY, 1.2)
        s.text(x + 75, 116, words, BLUE, size=17)
        s.rect(x + 8, 160, 134, 26, SAND, INK, 1.2, 3)
        s.text(x + 75, 178, name, size=15)
    s.rect(60, 236, 60, 7, '#6b4a2c', INK, 1.5, 2)
    for x in (66, 114):
        s.line(x, 243, x, 268, '#6b4a2c', 5)
    s.add(person(FORSOLK, 90, 262, .95, 1, 50), person('oliver', 612, 288, .74, -1), person('alice', 656, 288, .74, -1))
    return s


def joins(t, num):
    s = Sheet(700, 300)
    s.poly([(60, 260), (470, 260), (610, 140), (200, 140)], BLUE, opacity=.13)
    o = (280, 214)
    s.arrow(*o, 430, 224, BLUE, 3)
    s.arrow(*o, 340, 156, BLUE, 3)
    s.arrow(*o, 446, 178, GREY, 2.5)
    s.arrow(*o, 220, 44, ORANGE, 3.5)
    s.dot(*o, INK, 5)
    s.text(456, 172, 'w', size=18, bold=True, at='start')
    s.text(206, 40, 'v', size=18, bold=True, at='end')
    s.text(234, 44, t['joins'], at='start')
    s.text(456, 192, t['no'], size=15, at='start')
    s.text(140, 284, t['reach'], size=15, at='start')
    return s


def chain(t, num):
    s = Sheet(700, 300)
    y = 134
    for left, right, h in ((58, 120, 56), (50, 200, 90), (42, 366, 162), (34, 532, 200)):
        s.rect(left, y - h / 2, right - left, h, BLUE, INK, 1.8, 10, .07)
    s.rect(20, y - 114, 660, 228, 'none', ORANGE, 2.5, 12)
    for k, x in enumerate((82, 162, 246, 328, 412, 494)):
        mark = k in (0, 2, 3)
        s.dot(x, y, ORANGE if mark else GREY, 19)
        s.text(x, y + 6, 'e' + '₁₂₃₄₅₆'[k], '#fff', bold=True)
    s.text(610, y + 6, '...', GREY, size=24, bold=True)
    s.text(350, 278, t['out'], bold=True)
    s.path(f'M82 {y + 24}Q205 {y + 70} 328 {y + 24}', stroke=ORANGE, width=2.5)
    s.text(266, y + 68, t['fault'], size=15)
    return s


def collections(t, num):
    s = Sheet(700, 310)
    for left, good in ((18, True), (366, False)):
        s.text(left + 158, 24, t['yes'] if good else t['finite'], bold=True)
        s.rect(left, 38, 316, 172 if not good else 252, SAND, INK, 2, 10)
        for k, words in enumerate(('1', '1, x', '1, x, x²')):
            s.rect(left + 14 + 100 * k, 116, 84, 40, '#fff', BLUE, 2, 6)
            s.text(left + 56 + 100 * k, 142, words)
            if k:
                s.text(left + 106 - 100 + 100 * k, 142, '⊂', size=15)
        s.text(left + 158, 190, '...', GREY, size=22, bold=True)
        s.rect(left + 62, 226, 192, 40, '#fff', ORANGE if good else GREY, 2.5, 6)
        s.text(left + 158, 252, '1, x, x², x³, x⁴, ...')
        s.text(left + 158, 284, t['inside'] if good else t['outside'], size=15)
        s.arrow(left + 158, 196, left + 158, 222, ORANGE if good else GREY, 2.5, '' if good else '5 4')
    return s


def white(t, num):
    s = Sheet(700, 310)
    s.dot(350, 16, INK, 4)
    s.rect(200, 22, 300, 262, '#fff', INK, 2.5, 5)
    s.rect(208, 30, 284, 246, 'none', PALE_LINE, 1, 3)
    s.text(350, 58, t['head'], size=17, bold=True)
    s.line(230, 70, 470, 70, GREY, 1.2)
    s.text(350, 104, t['card'][0], BLUE, size=22)
    s.text(350, 132, t['card'][1], BLUE, size=22)
    s.add(person('oliver', 150, 296, 1.05, 1, 50), person('alice', 560, 296, 1.05, -1))
    return s


PALE_LINE = '#d8d2c2'


def tariff(t, num):
    s = Sheet(700, 340)
    for y in range(-4, 5):
        s.line(46, 172 - 34 * y, 654, 172 - 34 * y, PALE, 1)
        s.text(34, 177 - 34 * y, num(y), GREY, at='end', size=14)
    p = s.plane(360, 172, 29, (-10, 10), (-4, 4), grid=False, unit_y=34, numbers=False)
    for x in range(-10, 11, 2):
        if x:
            s.text(p(x, 0)[0], 190, num(x), GREY, size=14)
    s.text(12, 18, t['price'], at='start', size=15)
    s.text(690, 334, t['length'], at='end', size=15)
    s.line(*p(-4.4, -4.4), *p(4.4, 4.4), BLUE, 2.5)
    for x, y in prices():
        s.dot(*p(x, y), ORANGE, 4.5)
    s.text(p(4.5, 4.5)[0] + 8, p(0, 4.4)[1] - 2, t['fair'], BLUE, at='start', bold=True)
    s.ring(*p(3 - 2 * sqrt(2), 3), 10, colour=INK, width=2, dash='')
    s.ring(*p(2 * sqrt(2), 0), 10, colour=INK, width=2, dash='')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cards, joins, chain, collections, white, tariff, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
