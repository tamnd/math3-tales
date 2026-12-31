"""The six pictures of tale 11.6: the field of the three heirs, boards of equal area, the land to a product, two fields without end, the way to the landing, the map."""
import os
import sys
from math import e, log

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, ORANGE, SOFT, Graph, forked
from sheet import Sheet, both

TEXT = {
    'en': dict(titles=['The curve 1/x from 1 to 8 with three pieces: 1 to 2, 2 to 4 and 4 to 8',
                       'Four boards under 1/x from 1 to 2 and four boards from 2 to 4. The second ones are twice as long and half as deep',
                       'The land under 1/x from 1 to 6: 0.693 from 1 to 2 and 1.099 from 2 to 6. Beside it the land from 1 to 3 with 1.099',
                       'The land from 1 to x for two fields: the curve for 1/x passes 1 at e, about 2.718, the curve for 1/x squared stays below 1',
                       'The curve 1/x from 1/8 to 2 with four pieces: 1/8 to 1/4, 1/4 to 1/2, 1/2 to 1 and 1 to 2',
                       'A map: the land from 1 to x forks into the slope and the stretch. The stretch gives times becomes plus, then no end. Both roads meet at the place e'],
               x='x, hundreds of steps along the road', depth='depth 1/x', bank='the river bank', heirs=['the eldest', 'the second', 'the youngest'], units='each of the four pieces: {}', land='land from 1 to x', one='1/x: no end', two='1/x²: below 1', stretch='stretched by 2',
               road=[('The land from 1 to x', 'called ℓ(x)'), ('It has the slope 1/x', 'so it is the missing page'), ('The stretch', 'twice as long, half as deep'), ('Times becomes plus', 'ℓ(ab) = ℓ(a) + ℓ(b)'), ('No end', 'each doubling adds 0.693'), ('Each size at one place', 'size 1 at e')]),
    'vi': dict(titles=['Đường cong 1/x từ 1 đến 8 với ba phần: 1 đến 2, 2 đến 4 và 4 đến 8',
                       'Bốn tấm ván dưới 1/x từ 1 đến 2 và bốn tấm từ 2 đến 4. Các tấm sau dài gấp đôi và rộng bằng nửa',
                       'Phần đất dưới 1/x từ 1 đến 6: 0,693 từ 1 đến 2 và 1,099 từ 2 đến 6. Bên cạnh là phần đất từ 1 đến 3 với 1,099',
                       'Phần đất từ 1 đến x của hai thửa ruộng: đường của 1/x đi qua 1 tại e, khoảng 2,718, đường của 1/x bình phương luôn dưới 1',
                       'Đường cong 1/x từ 1/8 đến 2 với bốn phần: 1/8 đến 1/4, 1/4 đến 1/2, 1/2 đến 1 và 1 đến 2',
                       'Bản đồ: phần đất từ 1 đến x rẽ thành độ dốc và phép kéo dài. Phép kéo dài cho nhân thành cộng, rồi không có điểm dừng. Hai nhánh gặp nhau ở chỗ e'],
               x='x, trăm bước dọc theo con đường', depth='bề rộng 1/x', bank='bờ sông', heirs=['con cả', 'con thứ', 'con út'], units='mỗi phần trong bốn phần: {}', land='đất từ 1 đến x', one='1/x: không dừng', two='1/x²: luôn dưới 1', stretch='kéo dài gấp 2',
               road=[('Phần đất từ 1 đến x', 'gọi là ℓ(x)'), ('Có độ dốc 1/x', 'nên là trang còn thiếu'), ('Kéo dài', 'dài gấp đôi, rộng bằng nửa'), ('Nhân thành cộng', 'ℓ(ab) = ℓ(a) + ℓ(b)'), ('Không có điểm dừng', 'gấp đôi thì thêm 0,693'), ('Mỗi diện tích một chỗ', 'diện tích 1 tại e')]),
}


def bank(x):
    return 1 / x


def field(t, num):
    s = Sheet(700, 318)
    g = Graph(s, 66, 252, 74, 180, (0, 8), (0, 1), ('', t['depth']), num, range(9), (0, .5, 1))
    for (a, b), who, shade in zip(((1, 2), (2, 4), (4, 8)), t['heirs'], (.4, .26, .16), strict=False):
        g.land(bank, a, b, BLUE, shade)
        s.line(*g.at(a, 0), *g.at(a, 1 / a), BLUE, 1.6)
        x = g.at((a + b) / 2, 0)[0]
        s.text(x, 246 if a > 1 else 236, who, size=14, bold=True)
    s.line(*g.at(8, 0), *g.at(8, 1 / 8), BLUE, 1.6)
    g.curve(bank, 1, 8, BLUE)
    s.line(*g.at(3.35, .5), *g.at(3.05, .345), INK, 1.4)
    s.text(*g.at(3.4, .52), t['bank'], at='start', size=15)
    s.text(g.at(4, 0)[0], 300, t['x'], size=15)
    return s


def boards(t, num):
    s = Sheet(700, 318)
    g = Graph(s, 66, 252, 146, 180, (0, 4), (0, 1), ('', t['depth']), num, range(5), (0, .5, 1))
    for a, shade in ((1, .36), (2, .2)):
        for k in range(4):
            l, r = a * (1 + k / 4), a * (1 + (k + 1) / 4)
            x, y = g.at(l, 1 / r)
            s.rect(x, y, (r - l) * g.ux, 252 - y, BLUE, opacity=shade)
            s.rect(x, y, (r - l) * g.ux, 252 - y, 'none', BLUE, width=1.6)
            s.text(x + (r - l) * g.ux / 2, 246, str(k + 1), bold=True)
    g.curve(bank, 1, 4, BLUE)
    s.text(g.at(2, 0)[0], 300, t['x'], size=15)
    return s


def product(t, num):
    s = Sheet(700, 318)
    g = Graph(s, 48, 252, 62, 180, (0, 6), (0, 1), ('', t['depth']), num, range(7), (0, .5, 1))
    h = Graph(s, 474, 252, 62, 180, (0, 3), (0, 1), ('', ''), num, range(4), ())
    g.land(bank, 1, 2, BLUE, .4)
    g.land(bank, 2, 6, ORANGE, .3)
    h.land(bank, 1, 3, ORANGE, .3)
    g.curve(bank, 1, 6, BLUE)
    h.curve(bank, 1, 3, BLUE)
    s.text(g.at(1.5, 0)[0], 230, num(.693, 3), bold=True, size=15)
    s.text(g.at(3.4, 0)[0], 236, num(1.099, 3), bold=True, size=15)
    s.text(h.at(1.8, 0)[0], 230, num(1.099, 3), bold=True, size=15)
    s.arrow(h.at(1, 0)[0] - 18, 150, g.at(4.4, 0)[0], 150, INK, 2)
    s.text((h.at(1, 0)[0] + g.at(4.4, 0)[0]) / 2 - 8, 138, t['stretch'], size=14)
    s.text(g.at(3, 0)[0], 300, 'x', size=15)
    s.text(h.at(1.5, 0)[0], 300, 'x', size=15)
    return s


def growing(t, num):
    s = Sheet(700, 344)
    g = Graph(s, 66, 286, 70, 100, (1, 8), (0, 2.2), ('x', t['land']), num, range(1, 9), (0, 1, 2))
    s.line(*g.at(1, 1), *g.at(8, 1), GREY, 1.6, '6 5')
    s.line(*g.at(e, 0), *g.at(e, 1), GREY, 1.4, '4 4')
    g.curve(log, 1, 8, ORANGE)
    g.curve(lambda x: 1 - 1 / x, 1, 8, GREY)
    g.dot(e, 1, ORANGE)
    s.text(g.at(e, 0)[0], 325, 'e', bold=True)
    s.text(g.at(5, 0)[0], g.at(0, 1.86)[1], t['one'], at='end', bold=True, size=15)
    s.text(g.at(6, 0)[0], g.at(0, .62)[1], t['two'], bold=True, size=15)
    return s


def landing(t, num):
    s = Sheet(700, 372)
    g = Graph(s, 80, 316, 270, 34, (0, 2), (0, 8), ('', t['depth']), num, (0, 1, 2), (0, 1, 2, 4, 8))
    for a, shade in ((1 / 8, .5), (1 / 4, .38), (1 / 2, .28), (1, .18)):
        g.land(bank, a, 2 * a, BLUE, shade)
        s.line(*g.at(a, 0), *g.at(a, 1 / a), BLUE, 1.6)
    s.line(*g.at(2, 0), *g.at(2, .5), BLUE, 1.6)
    g.curve(bank, 1 / 8, 2, BLUE)
    for x, words, shift in ((1 / 2, '1/2', 0), (1 / 4, '1/4', 4), (1 / 8, '1/8', -5)):
        s.text(g.at(x, 0)[0] + shift, 337, words, SOFT, size=14)
    s.text(*g.at(.75, 3), t['units'].format(num(.693, 3)), at='start', bold=True)
    s.text(g.at(1, 0)[0], 362, 'x', size=15)
    return s


def road(t, num):
    s = Sheet(700, 424)
    boxes = [(350, 14, *t['road'][0]), (176, 122, *t['road'][1]), (524, 122, *t['road'][2]), (524, 230, *t['road'][3]), (524, 342, *t['road'][4]), (176, 342, *t['road'][5])]
    forked(s, boxes, [(0, 1), (0, 2), (2, 3), (3, 4), (1, 5), (4, 5)], w=264)
    return s


PICTURES = [field, boards, product, growing, landing, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
