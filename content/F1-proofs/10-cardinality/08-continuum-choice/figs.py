"""Pictures for F1 10.8: the shelves, shoes and socks, the attempts, two hotels, the rules in two worlds, what rests on what."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import WORLDS

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets, door, WOOD, DARK = (H[k] for k in ('box', 'sheets', 'door', 'WOOD', 'DARK'))

TEXT = {
    'en': dict(
        shelves=[('clubs of drums', 'and more above'), ('the size of the drums', 'all numbers of the line'), None,
                 ('the size of the rooms', 'whole numbers, fractions'), ('0, 1, 2, 3, ...', 'the finite sizes')],
        nothing='nothing in between', open='?', shoes='shoes: always the left one', socks='socks: which one?',
        rooms='the size of the rooms', drums='the size of the drums', middle='in between',
        left=['even numbers', 'all fractions', 'numbers with names'], right=['numbers from 0 to 1', 'only digits 4 and 5'],
        hotel={'A': 'hotel A', 'B': 'hotel B'}, says={'A': 'somebody greets himself: yes', 'B': 'somebody greets himself: no'},
        rules=('the usual rules', 'they hold in both worlds'), empty='a world without a size in between', full='a world with a size in between',
        who=('Gödel 1938', 'Cohen 1963'),
        a=('a world, answer yes', 'all rules hold'), b=('a world, answer no', 'all rules hold'),
        c=('the rules do not settle it', 'neither yes nor no can be proved'), d=('axiom of choice', 'from the other usual rules'),
        e=('continuum hypothesis', 'from all the usual rules'),
        titles=['Five shelves with the sizes, the one between rooms and drums is empty', 'A corridor with pairs of shoes and pairs of socks',
                'The attempts of the porter, sorted to the left and to the right', 'Two hotels in which guests greet each other',
                'The usual rules and two worlds in which they hold', 'What rests on what: two worlds show that rules do not settle a question']),
    'vi': dict(
        shelves=[('câu lạc bộ các điệu trống', 'và còn nữa ở trên'), ('cỡ của các điệu trống', 'mọi số trên trục số'), None,
                 ('cỡ của các căn phòng', 'số tự nhiên, phân số'), ('0, 1, 2, 3, ...', 'các cỡ hữu hạn')],
        nothing='ở giữa không có gì', open='?', shoes='giày: luôn lấy chiếc trái', socks='tất: chiếc nào?',
        rooms='cỡ của các căn phòng', drums='cỡ của các điệu trống', middle='ở giữa',
        left=['số chẵn', 'mọi phân số', 'số có tên gọi'], right=['các số từ 0 đến 1', 'chỉ có chữ số 4 và 5'],
        hotel={'A': 'khách sạn A', 'B': 'khách sạn B'}, says={'A': 'có người tự chào mình: có', 'B': 'có người tự chào mình: không'},
        rules=('các quy tắc thông thường', 'đúng ở cả hai thế giới'), empty='thế giới không có cỡ nào ở giữa', full='thế giới có một cỡ ở giữa',
        who=('Gödel 1938', 'Cohen 1963'),
        a=('một thế giới, đáp án có', 'mọi quy tắc đều đúng'), b=('một thế giới, đáp án không', 'mọi quy tắc đều đúng'),
        c=('bộ quy tắc không giải quyết', 'không chứng minh, không bác bỏ được'), d=('tiên đề chọn', 'từ các quy tắc còn lại'),
        e=('giả thuyết continuum', 'từ mọi quy tắc thông thường'),
        titles=['Năm ngăn để các cỡ, ngăn giữa phòng và điệu trống còn trống', 'Hành lang có những đôi giày và những đôi tất',
                'Các lần thử của bác trực đêm, xếp về bên trái và bên phải', 'Hai khách sạn có những vị khách chào nhau',
                'Các quy tắc thông thường và hai thế giới trong đó các quy tắc ấy đều đúng', 'Cái gì dựa trên cái gì: hai thế giới cho thấy bộ quy tắc không giải quyết được']),
}


def shelves(t, num):
    s = Sheet(700, 400)
    s.rect(130, 14, 440, 372, WOOD, DARK, 2.4, r=6)
    for i, words in enumerate(t['shelves']):
        y = 26 + 71 * i
        s.rect(144, y, 412, 60, '#fffaf0', DARK, 1.6)
        if words is None:
            s.text(350, y + 40, t['open'], ORANGE, size=28, bold=True)
        else:
            s.text(350, y + 26, words[0], bold=True)
            s.text(350, y + 47, words[1], size=14)
    s.add(kit.cat(636, 372, 1))
    return s


def shoe(s, x, y, flip, colour, ring=False):
    w = -1 if flip else 1
    s.poly([(x, y), (x + 18 * w, y), (x + 18 * w, y - 6), (x + 9 * w, y - 10), (x + 6 * w, y - 20), (x, y - 20)], colour, INK, 1.6)
    if ring:
        s.ring(x + 9 * w, y - 9, 19, colour=ORANGE, width=2.6, dash='')


def sock(s, x, y):
    s.poly([(x, y - 30), (x + 10, y - 30), (x + 10, y - 9), (x + 20, y - 5), (x + 20, y), (x + 4, y), (x, y - 5)], '#c9d8e6', INK, 1.6)


def pairs(t, num):
    s = Sheet(700, 330)
    for row, (name, y) in enumerate((('shoes', 40), ('socks', 200))):
        s.text(30, y - 12, t[name], at='start', bold=True)
        for k in range(5):
            x = 34 + 122 * k
            door(s, x, y, k, w=44, h=74)
            if row == 0:
                shoe(s, x + 74, y + 106, True, '#8a6a3f', ring=True)
                shoe(s, x + 84, y + 106, False, '#8a6a3f')
            else:
                sock(s, x + 50, y + 108)
                sock(s, x + 78, y + 108)
        s.line(20, y + 74, 640, y + 74, GREY, 1.4)
        s.text(664, y + 44, '. . .', bold=True)
    return s


def attempts(t, num):
    s = Sheet(700, 270)
    for x, w, name, fill in ((16, 244, 'rooms', '#dfeaf6'), (274, 152, 'middle', '#fff'), (440, 244, 'drums', '#fdeedd')):
        s.rect(x, 44, w, 210, fill, GREY if name == 'middle' else INK, 1.8, r=10)
        s.text(x + w / 2, 30, t[name], bold=True)
    for x, words in ((138, t['left']), (562, t['right'])):
        for k, word in enumerate(words):
            y = 64 + 62 * k
            s.rect(x - 104, y, 208, 44, '#fff', INK, 1.5, r=6)
            s.text(x, y + 27, word)
    s.text(350, 164, '?', ORANGE, size=40, bold=True)
    return s


def hotels(t, num):
    s = Sheet(700, 290)
    for name, x0 in (('A', 20), ('B', 360)):
        n, greets = WORLDS[name]
        s.rect(x0, 46, 320, 184, '#fffaf0', DARK, 2.2, r=8)
        s.poly([(x0 - 8, 46), (x0 + 160, 8), (x0 + 328, 46)], WOOD, DARK, 2)
        s.text(x0 + 160, 38, t['hotel'][name], bold=True)
        xs = [x0 + 100] if n == 1 else [x0 + 74, x0 + 246]
        for x, who in zip(xs, (('officer', dict(coat='#4f7f52', hair='#5b4636')), ('officer', dict(coat='#2a6fbb', hair='#9b978f'))), strict=False):
            s.add(kit.person(who, x, 218, .84, 1 if x == xs[0] else -1))
        if (0, 0) in greets:
            s.rect(x0 + 206, 84, 66, 134, '#e4eef5', DARK, 3, r=20)
            s.add(kit.person(('officer', dict(coat='#4f7f52', hair='#5b4636')), x0 + 239, 212, .66, -1))
            s.line(x0 + 136, 128, x0 + 200, 128, INK, 2.2)
            s.line(x0 + 200, 128, x0 + 200, 156, INK, 2.2)
            s.arrow(x0 + 200, 156, x0 + 136, 156, INK, 2.2)
        else:
            s.arrow(x0 + 110, 128, x0 + 210, 128, INK, 2.2)
            s.arrow(x0 + 210, 156, x0 + 110, 156, INK, 2.2)
        s.text(x0 + 160, 262, t['says'][name], bold=True)
    return s


def two(t, num):
    s = Sheet(700, 330)
    box(s, 215, 14, 270, 64, *t['rules'], fill='#fdeedd', stroke=ORANGE)
    s.arrow(270, 80, 190, 118, GREY, 2)
    s.arrow(430, 80, 510, 118, GREY, 2)
    for x, name, who, full in ((20, 'empty', 0, False), (360, 'full', 1, True)):
        s.rect(x, 122, 320, 192, '#fff', BLUE, 2, r=12)
        s.text(x + 160, 146, t[name], bold=True, size=15)
        s.text(x + 160, 300, t['who'][who], size=15)
        s.rect(x + 36, 162, 248, 34, '#fdeedd', DARK, 1.5)
        s.text(x + 160, 184, t['drums'], size=14)
        s.rect(x + 36, 202, 248, 34, '#fff', DARK, 1.5)
        if full:
            s.dot(x + 160, 219, INK, 9)
        s.rect(x + 36, 242, 248, 34, '#dfeaf6', DARK, 1.5)
        s.text(x + 160, 264, t['rooms'], size=14)
    return s


def rests(t, num):
    s = Sheet(700, 340)
    s.arrow(150, 254, 230, 206, GREY, 2)
    s.arrow(550, 254, 470, 206, GREY, 2)
    s.arrow(230, 136, 150, 96, GREY, 2)
    s.arrow(470, 136, 550, 96, GREY, 2)
    box(s, 20, 258, 270, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 410, 258, 270, 66, *t['b'], fill='#fdeedd', stroke=ORANGE)
    box(s, 215, 138, 270, 66, *t['c'])
    box(s, 20, 26, 270, 66, *t['d'], fill='#dfeaf6', stroke=BLUE)
    box(s, 410, 26, 270, 66, *t['e'], fill='#dfeaf6', stroke=BLUE)
    s.add(kit.cat(610, 208, .8))
    return s


both(lambda lang, t, num: sheets((shelves, pairs, attempts, hotels, two, rests), t, num, lang), TEXT)
