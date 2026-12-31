"""The pictures of tale 10.5: the meadow with two cuts, the extra post, three heaps, the slanting path, opposite ends, the garden below the road, two accounts, the road."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GRASS, INK, ORANGE, RUST, Field, depth, equal, flow, garden, key
from sheet import Sheet, both
from sums import PIECES, ROW, far, near

RYE, SAGE, ROSE = '#f1dfae', '#cfe0c0', '#edd2cf'
TEXT = {
    'en': dict(titles=['The meadow with cuts at 30 and 60 and the names of the three buyers', 'The strip from 20 to 40 without and with a post at 30', 'Boards and sheets of the three pieces, moved apart',
                       'The piece from 60 to 100 with a path that runs slantwise to the road', 'Three drawings of one strip: the first part, the second part and the undivided land', 'The meadow above the road and the garden below it',
                       'Two sums: the account 5333 1/3 minus 360 and the mowing 5333 1/3 plus 360', 'The road of the tale: three cuts that lead to one rule'],
               river='the Long River', who=['the baker', 'the professor', 'the sisters'], road='metres from the gate', before='before: 480 and 720', after='after: 530 and 650', board='boards inside', sheet='sheets outside',
               elder='the elder', younger='the younger', path='path', least='least depth', undivided='undivided', have='what one has', owe='what one owes', posts='{} m', account='the account', mow='the mower', meadow='meadow', garden='garden',
               flow=[('Cut across', 'at a post'), ('Cut along', 'by a path'), ('Below the road', 'with a minus'), ('Boards add up', 'and sheets too'), ('Boards squeeze', 'and sheets too'), ('Boards and sheets', 'change places'),
                     ('The areas add up', 'a debt counts as minus')]),
    'vi': dict(titles=['Cánh đồng có nhát cắt ở 30 và 60, với tên ba người mua', 'Dải từ 20 đến 40 khi không có và khi có cọc ở 30', 'Ván và vải của ba mảnh, tách rời nhau ra',
                       'Mảnh từ 60 đến 100 với con đường mòn chạy xiên về phía con đường', 'Ba hình của cùng một dải: phần thứ nhất, phần thứ hai và mảnh đất không chia', 'Cánh đồng ở trên đường và khu vườn ở dưới đường',
                       'Hai phép tính: sổ sách 5333 1/3 trừ 360, và cỏ phải cắt 5333 1/3 cộng 360', 'Đường đi của câu chuyện: ba cách cắt dẫn đến một quy tắc'],
               river='sông Dài', who=['ông thợ làm bánh', 'giáo sư', 'hai chị em'], road='số mét tính từ cổng', before='trước: 480 và 720', after='sau: 530 và 650', board='ván ở trong', sheet='vải ở ngoài',
               elder='người chị', younger='người em', path='đường mòn', least='sâu ít nhất', undivided='không chia', have='đất mình có', owe='đất mình nợ', posts='{} m', account='sổ sách', mow='người cắt cỏ', meadow='cánh đồng', garden='khu vườn',
               flow=[('Cắt ngang', 'ở chỗ có cọc'), ('Cắt dọc', 'theo đường mòn'), ('Phía dưới đường', 'kèm dấu trừ'), ('Ván cộng khớp', 'vải cũng thế'), ('Ván bị kẹp', 'vải cũng thế'), ('Ván và vải', 'đổi chỗ cho nhau'),
                     ('Diện tích cộng khớp', 'nợ thì tính là trừ')]),
}


def cuts(s, lang, t, num):
    m = Field(s, 50, 300, 6, 2.1, top=132)
    for (a, b), c, name, area in zip(PIECES, (RYE, SAGE, ROSE), t['who'], ('690', '1230', '3413⅓'), strict=False):
        s.poly([m.at(a, 0), *m.shore(a, b, 40), m.at(b, 0)], fill=c)
        x = m.at((a + b) / 2, 0)[0]
        s.text(x, 344, name, bold=True)
        s.text(x, 288, f'{area} m²', size=15)
    for x in (30, 60):
        s.line(*m.at(x, 0), *m.at(x, depth(x)), RUST, 3)
    m.edge()
    m.road()
    m.marks([0, 30, 60, 100])
    s.text(190, 110, t['river'], DARK, italic=True)
    s.text(350, 368, t['road'], size=15)


def post(s, lang, t, num):
    for i, p in enumerate(([20, 40], [20, 30, 40])):
        m = Field(s, 60 + 330 * i, 240, 11, 5, a=20, b=40, river=False)
        m.sheets(p)
        m.boards(p)
        m.edge()
        m.road()
        m.marks(p)
        for a, b in zip(p, p[1:], strict=False):
            x = m.at((a + b) / 2, 0)[0]
            s.text(x, 215, num(depth(a)), RUST, bold=True)
            s.text(x, m.at(0, depth(b))[1] - 8, num(depth(b)), DARK, bold=True)
        s.text(170 + 330 * i, 292, (t['before'], t['after'])[i], bold=True)


def heaps(s, lang, t, num):
    for i, ((a, b), name) in enumerate(zip(PIECES, t['who'], strict=False)):
        m = Field(s, 40 + 45 * i + a * 5.3, 280, 5.3, 1.9, a=a, b=b, river=False)
        p = [x for x in ROW if a <= x <= b]
        m.sheets(p)
        m.boards(p)
        m.edge()
        m.road()
        m.marks(p)
        s.text(m.at((a + b) / 2, 0)[0], 326, name, bold=True)
    key(s, 50, 50, t['board'], t['sheet'])


def path(s, lang, t, num):
    m = Field(s, 120, 300, 10, 2.1, a=60, b=100, top=130, colour=ROSE)
    s.poly([m.at(60, 0), m.at(60, 40), m.at(100, 0)], fill=RYE)
    s.line(*m.at(60, 40), *m.at(100, 0), RUST, 4)
    m.edge()
    m.road()
    m.marks([60, 70, 80, 90, 100])
    x = 80
    s.line(*m.at(x, 0), *m.at(x, near(x)), INK, 2.5)
    s.line(*m.at(x, near(x)), *m.at(x, depth(x)), INK, 2.5, '5 4')
    s.text(m.at(x, 0)[0] + 10, 286, '20', at='start', bold=True)
    s.text(m.at(x, 0)[0] + 10, 190, '64', at='start', bold=True)
    s.text(m.at(x, 0)[0] - 6, 108, '20 + 64 = 84', at='end', bold=True)
    s.text(178, 280, t['elder'], bold=True)
    s.text(m.at(91, 0)[0], 180, t['younger'], bold=True)
    s.text(m.at(66, 0)[0] - 4, 206, t['path'], RUST, at='start', italic=True)
    s.text(190, 60, t['river'], DARK, italic=True)
    s.text(320, 346, t['road'], size=15)


def ends(s, lang, t, num):
    for i, (f, lo, at, name) in enumerate(((near, 0, 100, t['elder']), (far, 16, 60, t['younger']), (depth, 56, 60, t['undivided']))):
        m = Field(s, 40 + 226 * i, 250, 4.2, 1.6, f=f, a=60, b=100, river=False, colour=(RYE, ROSE, SAGE)[i])
        if lo:
            m.box(60, 100, lo, 'board')
        m.edge()
        m.road()
        m.marks([60, 100])
        s.dot(*m.at(at, lo), RUST, 7)
        s.text(m.at(80, 0)[0], 298, name, bold=True)
        s.text(m.at(80, 0)[0], 322, f'{t["least"]}: {lo}', RUST, size=15)


def debt(s, lang, t, num):
    m = Field(s, 50, 230, 6, 1.6)
    p = equal(6, 0, 60)
    k = 6.8
    pts = [(m.at(x, 0)[0], 230 + float(garden(x)) * k) for x in range(61)]
    s.poly([*pts], fill=ROSE)
    for a, b in zip(p, p[1:], strict=False):
        lo, hi = sorted((garden(a), garden(b)))
        x, w = m.at(a, 0)[0], 60
        s.path(f'M{x} 230V{230 + float(hi) * k:.1f}H{x + w}V230', stroke=BLUE, width=2, extra='stroke-dasharray="6 4"')
        if lo:
            s.rect(x, 230, w, float(lo) * k, ORANGE, RUST, 1.5, opacity=.42)
    s.curve(pts, DARK, 3)
    m.edge()
    m.road()
    s.text(500, 190, t['have'], bold=True)
    s.text(530, 268, t['owe'], bold=True)
    s.dot(*(230, 230 + 9 * k), DARK, 5)
    s.text(230, 316, num(-9), DARK, bold=True)
    key(s, 440, 300, t['board'], t['sheet'])
    s.arrow(612, 222, 612, 180, INK, 2)
    s.text(630, 206, '+', bold=True, size=20)
    s.arrow(632, 244, 632, 286, INK, 2)
    s.text(650, 274, '\u2212', bold=True, size=20)


def accounts(s, lang, t, num):
    unit, x0 = .095, 60
    a, g = 5333.33 * unit, 360 * unit
    for y, name, sign in ((32, t['account'], '\u2212'), (172, t['mow'], '+')):
        s.text(x0, y, name, at='start', bold=True)
        s.line(x0, y + 24, x0 + a, y + 24, INK, 1.5)
        for x in (x0, x0 + a):
            s.line(x, y + 18, x, y + 30, INK, 1.5)
        s.text(x0 + a / 2, y + 16, f'{t["meadow"]} 5333⅓', size=15)
        s.rect(x0, y + 36, a, 36, GRASS, DARK, 1.5)
        x = x0 + a - g if sign != '+' else x0 + a
        s.rect(x, y + 36, g, 36, ROSE, RUST, 1.5)
        s.text(x0 + a + 8 if sign != '+' else x + g + 6, y + 60, f'{sign}360', RUST, at='start', bold=True, size=15)
    s.size(x0, 118, x0 + a - g, 118, '4973⅓')
    s.size(x0, 258, x0 + a + g, 258, '5693⅓')


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'a': (120, 14, *b[0]), 'b': (350, 14, *b[1]), 'c': (580, 14, *b[2]), 'd': (120, 124, *b[3]), 'e': (350, 124, *b[4]), 'f': (580, 124, *b[5]), 'z': (350, 236, *b[6])},
         [('a', 'd'), ('b', 'e'), ('c', 'f'), ('d', 'z'), ('e', 'z'), ('f', 'z')], w=208)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((cuts, 384), (post, 310), (heaps, 344), (path, 360), (ends, 338), (debt, 356), (accounts, 290), (road, 316))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
