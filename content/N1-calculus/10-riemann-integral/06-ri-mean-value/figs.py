"""The pictures of tale 10.6: the bank of earth, Oliver's string, the level, the two calm places, the meadow and its rectangle, the terrace, the road."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, INK, ORANGE, RUST, Field, depth, flow, garden
from sheet import Sheet, both
from sums import CALM

EARTH, HILL = '#e6cfa6', '#c98f4e'
TEXT = {
    'en': dict(titles=['The bank from the side, 60 metres long, with its heights every ten metres', 'The bank with a string at 4.5 decimetres', 'The bank with a level at 6 decimetres, a hill above it and two hollows below it',
                       'The two places where the level of 6 decimetres meets the edge of the bank', 'The meadow and the rectangle of 53 1/3 metres', 'A terrace of 3 and of 5 decimetres and the line at 4', 'The road of the tale: from the earth to the mean, and then a fork'],
               long='metres from the left end', high='heights in decimetres', above='{} above', below='room below the string: {}', nobody='nobody digs here', mean='mean depth', middle='halfway: 45', gate='metres from the gate', fill='fill', dig='dig', line='mean 4',
               flow=[('The earth stays', 'none in, none out'), ('The mean', 'integral : length'), ('No jump', 'with both ends'), ('A jump', 'the terrace'), ('Some place', 'has the mean'), ('Perhaps no place', 'has the mean')], trust='two theorems on trust'),
    'vi': dict(titles=['Mô đất nhìn từ bên cạnh, dài 60 mét, với chiều cao ở mỗi mười mét', 'Mô đất với sợi dây ở 4,5 đề-xi-mét', 'Mô đất với mức san phẳng ở 6 đề-xi-mét, một ngọn đồi ở trên và hai chỗ trũng ở dưới',
                       'Hai chỗ mức san phẳng 6 đề-xi-mét gặp mép mô đất', 'Cánh đồng và hình chữ nhật sâu 53 1/3 mét', 'Khoảnh sân cao 3 và 5 đề-xi-mét, với đường kẻ ở 4', 'Đường đi của câu chuyện: từ đất đến giá trị trung bình, rồi rẽ hai ngả'],
               long='số mét tính từ đầu bên trái', high='chiều cao tính bằng đề-xi-mét', above='trên dây {}', below='chỗ trống dưới dây: {}', nobody='ở đây không ai phải đào', mean='sâu trung bình', middle='chính giữa: 45', gate='số mét tính từ cổng', fill='đắp', dig='đào', line='trung bình 4',
               flow=[('Đất giữ nguyên', 'không thêm, không bớt'), ('Giá trị trung bình', 'tích phân chia cho chiều dài'), ('Không có chỗ nhảy', 'kể cả hai đầu'), ('Có chỗ nhảy', 'khoảnh sân có bậc'), ('Có một chỗ', 'đạt trung bình'), ('Có khi không chỗ nào', 'đạt trung bình')], trust='tin hai định lý'),
}


def bank(s, y0=240, sx=9.4, sy=19):
    return Field(s, 60, y0, sx, sy, f=garden, b=60, river=False, colour=EARTH)


def plain(s, lang, t, num):
    m = bank(s)
    m.edge()
    m.road()
    m.marks(range(0, 61, 10))
    for x in range(0, 61, 10):
        if garden(x):
            s.line(*m.at(x, 0), *m.at(x, garden(x)), RUST, 1.5, '4 4')
        s.text(m.at(x, 0)[0] + (0 if garden(x) else -14 if x == 0 else 14), m.at(x, garden(x))[1] - 10, num(garden(x)), RUST, bold=True)
    s.text(342, 288, t['long'], size=15)
    s.text(640, 40, t['high'], RUST, at='end', size=15)


def level(s, h, words, t, num, lang):
    m = bank(s)
    u = 10 * (9 - h) ** .5
    a, b = 30 - u, 30 + u
    s.poly([m.at(a, h), *m.shore(a, b, 60), m.at(b, h)], fill=HILL)
    s.poly([m.at(0, 0), m.at(0, h), m.at(a, h), *reversed(m.shore(0, a, 30))], fill=BLUE, opacity=.3)
    s.poly([m.at(60, 0), m.at(60, h), m.at(b, h), *m.shore(b, 60, 30)], fill=BLUE, opacity=.3)
    m.edge()
    m.road()
    m.marks(range(0, 61, 10))
    s.line(*m.at(-1, h), *m.at(61, h), INK, 3)
    s.text(m.at(61.5, 0)[0], m.at(0, h)[1] + 5, num(h), at='start', bold=True)
    s.text(342, m.at(0, (h + 9) / 2)[1] + 8, t['above'].format(num(words[0])), bold=True)
    s.text(342, 34, t['below'].format(num(words[1])), DARK, bold=True)
    s.arrow(222, 38, m.at(2, 0)[0], m.at(0, h)[1] + 26, DARK, 1.5)
    s.arrow(462, 38, m.at(58, 0)[0], m.at(0, h)[1] + 26, DARK, 1.5)
    s.text(342, 288, t['long'], size=15)


def guess(s, lang, t, num):
    level(s, 4.5, (127.3, 37.3), t, num, lang)


def right(s, lang, t, num):
    level(s, 6, (69.3, 69.3), t, num, lang)


def calm(s, lang, t, num):
    m = bank(s)
    m.edge()
    m.road()
    m.marks([0, 30, 60])
    s.line(*m.at(-1, 6), *m.at(61, 6), INK, 3)
    s.text(m.at(61.5, 0)[0], m.at(0, 6)[1] + 5, '6', at='start', bold=True)
    for x in CALM:
        s.line(*m.at(x, 0), *m.at(x, 6), RUST, 2, '5 4')
        s.dot(*m.at(x, 6), RUST, 8)
        s.text(m.at(x, 0)[0], 262, num(round(x, 2)), RUST, bold=True)
    s.text(342, 170, t['nobody'], bold=True)
    s.arrow(330, 150, m.at(CALM[0], 0)[0] + 12, m.at(0, 6)[1] + 6, INK, 1.5)
    s.arrow(354, 150, m.at(CALM[1], 0)[0] - 12, m.at(0, 6)[1] + 6, INK, 1.5)
    s.text(342, 288, t['long'], size=15)


def meadow(s, lang, t, num):
    m = Field(s, 60, 290, 5.6, 2, river=False)
    h, c = 160 / 3, 57.735
    s.rect(*m.at(0, h), 560, h * 2, ORANGE, RUST, 2.5, opacity=.3)
    m.edge()
    m.road()
    m.marks([0, 50, 100])
    s.line(*m.at(50, 0), *m.at(50, depth(50)), INK, 1.5, '4 4')
    s.text(m.at(49, 0)[0], 262, t['middle'], at='end', size=15)
    s.line(*m.at(c, 0), *m.at(c, h), RUST, 2)
    s.dot(*m.at(c, h), RUST, 8)
    s.text(m.at(c, 0)[0] + 8, 312, num(57.7), RUST, bold=True)
    s.text(70, m.at(0, h)[1] - 12, f'{t["mean"]}: 53⅓', at='start', bold=True)
    s.text(340, 338, t['gate'], size=15)


def terrace(s, lang, t, num):
    m = Field(s, 60, 210, 9.4, 28, f=lambda x: 3 if x < 30 else 5, b=60, river=False, colour=EARTH)
    s.rect(m.at(29, 0)[0], m.at(0, 5)[1], 9.4, 56, '#ffffff')
    s.rect(*m.at(0, 4), 282, 28, BLUE, opacity=.3)
    s.rect(*m.at(30, 5), 282, 28, HILL)
    for a, b, h in ((0, 30, 3), (30, 60, 5)):
        s.line(*m.at(a, h), *m.at(b, h), DARK, 3)
        s.text(m.at((a + b) / 2, 0)[0], 180, h, bold=True)
    m.road()
    m.marks([0, 30, 60])
    s.line(*m.at(-1, 4), *m.at(61, 4), INK, 3)
    s.text(m.at(15, 0)[0], m.at(0, 3.4)[1] + 1, t['fill'], bold=True)
    s.text(m.at(45, 0)[0], m.at(0, 4.4)[1] + 1, t['dig'], bold=True)
    s.text(60, m.at(0, 4)[1] - 12, t['line'], at='start', bold=True)
    s.text(342, 256, t['long'], size=15)


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'a': (190, 14, *b[0]), 'm': (510, 14, *b[1]), 'c': (190, 130, *b[2]), 'j': (510, 130, *b[3]), 'y': (190, 250, *b[4]), 'n': (510, 250, *b[5])},
         [('a', 'm'), ('m', 'c'), ('m', 'j'), ('c', 'y'), ('j', 'n')], w=220)
    s.text(204, 226, t['trust'], at='start', size=15, italic=True)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((plain, 302), (guess, 302), (right, 302), (calm, 302), (meadow, 352), (terrace, 270), (road, 330))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
