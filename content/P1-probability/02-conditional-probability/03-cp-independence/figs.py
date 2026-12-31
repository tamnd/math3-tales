"""The pictures of P1 2.3: a book of a hundred evenings, two squares, two coins and three lamps. All numbers come from sums.py."""
from kit import cat as cat_glyph
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COINS, EVENTS, SUMMER, WINTER, cat, lamp, lamp_if

GOLD, NIGHT = '#f7d774', '#4a5568'
TEXT = {
    'en': dict(
        cat='with the cat: 30 pages', nocat='without her: 70 pages', on='lamp on', off='lamp off', count='{} of {}', summer='summer', winter='winter', c='cat: 0.3', n='no cat: 0.7',
        rows=[('the lamp is on', 'news: the cat is there'), ('the lamp is on', 'news: no cat'), ('the lamp is off', 'news: the lamp is on')], before='before', after='after',
        events=dict(alice='Alice has heads', oliver='Oliver has heads', agree='they agree'), h='H', t='T', each='each two: 1/4', all='all three: 1/4, and not 1/8', heads='H: heads, T: tails',
        own='a pipe for each lamp', one='one pipe for all', out='all out: 0.001', out1='all out: 0.1', tap='tap',
        road=[('A book', 'four fields, 100 evenings'), ('Empty news', '18 of 30 is 60 of 100'), ('The product rule', 'no division needed'), ('Exclude each other', 'the opposite'), ('Pairs', 'are not enough for three'), ('One pipe', 'why may I multiply?')],
        titles=['A hundred small windows. In the upper thirty, eighteen are light. In the lower seventy, forty-two are light', 'Two squares with a cat column of width 0.3. In summer the lamp is on up to the height 0.6 in both columns. In winter up to 0.93 and 0.46',
                'Three pairs of bars. The first two pairs stay at 0.6. The third one falls from 0.4 to 0', 'Three squares with the four cases of two coins. Each event covers two fields, and all three cover the field with two heads',
                'Left three lamps that hang on three pipes. Right three lamps that hang on one pipe with one tap', 'Six steps: a book, empty news, the product rule, exclude each other, pairs, one pipe']),
    'vi': dict(
        cat='có mèo: 30 trang', nocat='vắng mèo: 70 trang', on='đèn sáng', off='đèn tắt', count='{} trên {}', summer='mùa hè', winter='mùa đông', c='có mèo: 0,3', n='vắng mèo: 0,7',
        rows=[('đèn sáng', 'tin: có mèo'), ('đèn sáng', 'tin: vắng mèo'), ('đèn tắt', 'tin: đèn sáng')], before='trước', after='sau',
        events=dict(alice='Alice ngửa', oliver='Oliver ngửa', agree='giống nhau'), h='N', t='S', each='từng đôi: 1/4', all='cả ba: 1/4, không phải 1/8', heads='N: ngửa, S: sấp',
        own='mỗi ngọn một ống', one='chung một ống', out='cả ba tắt: 0,001', out1='cả ba tắt: 0,1', tap='vòi',
        road=[('Cuốn sổ', 'bốn ô, 100 tối'), ('Tin rỗng', '18 trên 30, 60 trên 100'), ('Quy tắc tích', 'không cần chia'), ('Xung khắc', 'thì ngược lại'), ('Từng đôi một', 'chưa đủ cho ba'), ('Chung một ống', 'sao lại được nhân?')],
        titles=['Một trăm ô cửa nhỏ. Trong ba mươi ô bên trên có mười tám ô sáng. Trong bảy mươi ô bên dưới có bốn mươi hai ô sáng', 'Hai hình vuông có cột con mèo rộng 0,3. Mùa hè, đèn sáng đến độ cao 0,6 ở cả hai cột. Mùa đông, đến 0,93 và 0,46',
                'Ba cặp thanh. Hai cặp đầu vẫn ở 0,6. Cặp thứ ba rơi từ 0,4 xuống 0', 'Ba hình vuông gồm bốn trường hợp của hai đồng xu. Mỗi biến cố phủ hai ô, và cả ba cùng phủ ô có hai mặt ngửa',
                'Bên trái, ba ngọn đèn treo trên ba ống. Bên phải, ba ngọn đèn treo trên một ống có một cái vòi', 'Sáu bước: cuốn sổ, tin rỗng, quy tắc tích, xung khắc, từng đôi một, chung một ống']),
}


def pages(t, num):
    s = Sheet(700, 400)
    for y, c, name in ((44, 1, t['cat']), (208, 0, t['nocat'])):
        s.text(20, y - 14, name, at='start', bold=True)
        on, both_ = SUMMER[c, 1], SUMMER[c, 1] + SUMMER[c, 0]
        cols = both_ // (3 if c else 5)
        for i in range(both_):
            row, col = i % (3 if c else 5), i // (3 if c else 5)
            x, y1 = 20 + 30 * col, y + 32 * row
            s.rect(x, y1, 25, 27, GOLD if i < on else NIGHT, INK, 1, 3)
        s.text(20 + 30 * cols + 22, y + (52 if c else 84), t['on'] + ': ' + t['count'].format(on, both_), at='start', bold=True)
    s.add(cat_glyph(630, 134, 1.3, INK, -1))
    return s


def squares(t, num):
    s = Sheet(700, 344)
    w = 250
    for x0, book, name in ((70, SUMMER, t['summer']), (400, WINTER, t['winter'])):
        s.text(x0 + w * .65, 28, name, bold=True)
        a = w * float(cat(book))
        for x, wide, c in ((x0, a, 1), (x0 + a, w - a, 0)):
            h = w * float(lamp_if(book, c))
            s.rect(x, 42, wide, w - h, NIGHT, INK, 1.5)
            s.rect(x, 42 + w - h, wide, h, GOLD, INK, 1.5)
            s.text(x + wide / 2, 42 + w - h / 2 + 6, num(book[c, 1] / 100, 2), bold=True)
            if w - h > 24:
                s.text(x + wide / 2, 42 + (w - h) / 2 + 6, num(book[c, 0] / 100, 2), '#fff', bold=True)
            else:
                s.text(x + wide / 2, 34, num(book[c, 0] / 100, 2), bold=True)
        s.text(x0 + a / 2 - 6, 314, t['c'], size=14)
        s.text(x0 + a + (w - a) / 2 + 6, 314, t['n'], size=14)
    s.size(56, 42 + w * .4, 56, 42 + w)
    s.text(42, 42 + w * .7 + 5, num(.6), at='end', size=15)
    s.rect(210, 326, 16, 14, GOLD, INK, 1)
    s.text(234, 339, t['on'], at='start', size=15)
    s.rect(380, 326, 16, 14, NIGHT, INK, 1)
    s.text(404, 339, t['off'], at='start', size=15)
    return s


def news(t, num):
    s = Sheet(700, 288)
    x0, w = 250, 380
    values = ((lamp(SUMMER), lamp_if(SUMMER, 1)), (lamp(SUMMER), lamp_if(SUMMER, 0)), (1 - lamp(SUMMER), 0))
    s.line(x0, 14, x0, 244, GREY, 1.5)
    for i, ((what, told), (a, b)) in enumerate(zip(t['rows'], values, strict=True)):
        y = 22 + 78 * i
        s.text(236, y + 20, what, at='end', bold=True)
        s.text(236, y + 44, told, at='end', size=15)
        s.bar(x0, y, w * a, 22, '#b5b5b5')
        s.text(x0 + w * float(a) + 10, y + 17, num(float(a)), at='start')
        if b:
            s.bar(x0, y + 28, w * b, 26, ORANGE)
        s.text(x0 + w * float(b) + 10, y + 47, num(float(b)), at='start', bold=True)
    s.rect(280, 262, 20, 14, '#b5b5b5')
    s.text(308, 275, t['before'], at='start', size=15)
    s.rect(420, 262, 20, 14, ORANGE)
    s.text(448, 275, t['after'], at='start', size=15)
    return s


def coins(t, num):
    s = Sheet(700, 300)
    w = 82
    for k, (name, event) in enumerate(EVENTS.items()):
        x0 = 28 + 232 * k
        s.text(x0 + w, 30, t['events'][name], bold=True)
        for i, c in enumerate(COINS):
            row, col = divmod(i, 2)
            x, y = x0 + (w + 6) * col, 46 + (w + 6) * row
            s.rect(x, y, w, w, '#fbe3cc' if c in event else PALE, ORANGE if c == 'HH' else GREY, 3.5 if c == 'HH' else 1.2, 8)
            for j, side in enumerate(c):
                s.dot(x + 24 + 34 * j, y + 42, (BLUE if side == 'H' else '#767676'), 14, t['h'] if side == 'H' else t['t'])
    s.text(28, 254, t['each'], at='start', bold=True)
    s.text(672, 254, t['all'], at='end', bold=True)
    s.text(350, 286, t['heads'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 270)

    def light(x, y, on=True):
        s.path(f'M{x - 13} {y + 34}L{x - 18} {y + 8}H{x + 18}L{x + 13} {y + 34}z', GOLD if on else NIGHT, INK, 1.8)
        s.path(f'M{x - 20} {y + 8}L{x} {y - 6}L{x + 20} {y + 8}z', INK)
    for x0, name, chance, joined in ((30, t['own'], t['out'], False), (370, t['one'], t['out1'], True)):
        s.rect(x0, 44, 300, 176, SAND, GREY, 1.2, 10)
        s.text(x0 + 150, 28, name, bold=True)
        if joined:
            s.line(x0 + 14, 74, x0 + 250, 74, GREY, 6)
            s.line(x0 + 36, 60, x0 + 36, 74, INK, 5)
            s.line(x0 + 26, 60, x0 + 46, 60, INK, 5)
            s.text(x0 + 56, 64, t['tap'], at='start', size=14)
        for i in range(3):
            x, y = x0 + 90 + 80 * i - (0 if joined else 40), 112 + 24 * i
            if joined:
                s.line(x, 74, x, y - 4, GREY, 5)
            else:
                s.line(x, 60, x, y - 4, GREY, 5)
                s.line(x - 9, 60, x + 9, 60, INK, 5)
            light(x, y, not joined)
        s.text(x0 + 150, 250, chance, bold=True)
    return s


def draw(lang, t, num):
    made = [f(t, num) for f in (pages, squares, news, coins, stairs)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*made, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
