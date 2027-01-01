"""The seven pictures of D11 12.2, drawn from the places of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CANDLE, FOOT, FOUR, GUEST, MIDDLE, SAUCER, SEVEN, TABLE, THREE, opposite

WOOD, BRASS, VISITOR = '#ead9bb', '#c9a24b', '#ffffff'   # the champion is blue in each picture, the visitor is white
TEXT = {
    'en': dict(
        window='window', door='door', over='over the edge', onto='on another coin', good='allowed', coins='{} coins',
        old='if the answer met an old coin', close='if the two coins met', champ='champion', answer='answer',
        second='second person', first='first person', none='copying says nothing',
        road=[('How many fit?', '7, 4 or 3: no fixed number'), ('The mirror', 'answer on the other side'), ('One exception', 'the middle'), ('Why it is free', 'edge, old coins, last coin'), ('The candle', 'the plan changes sides'), ('The sign', 'the same after half a turn')],
        titles=['A round table with seven coins: one hangs over the edge, one lies on another coin, and five lie as the rules say',
                'The same saucer three times, full with seven, four and three coins',
                'A full table with fifteen coins: one in the middle and seven pairs, each pair with the same number on opposite places',
                'Two pictures of what cannot happen: the answer on an old coin D, and two opposite coins that both cover the middle',
                'A full table with a candlestick in the middle and fourteen coins in seven opposite pairs',
                'Three boards with 4 by 4, 4 by 5 and 3 by 3 squares and a dot in the middle of each, in the second board a domino lies on the dot, and in the third two dominoes share the middle square',
                'The steps of the tale: how many fit, the mirror, one exception, why it is free, the candle, the sign']),
    'vi': dict(
        window='cửa sổ', door='cửa ra vào', over='thò ra mép bàn', onto='đè lên đồng khác', good='đúng luật', coins='{} đồng',
        old='nếu nước đáp đè lên đồng cũ', close='nếu hai đồng đè lên nhau', champ='nhà vô địch', answer='nước đáp',
        second='người đi sau', first='người đi trước', none='bắt chước cũng vô ích',
        road=[('Chứa mấy đồng?', '7, 4 hay 3: không cố định'), ('Tấm gương', 'đáp lại ở phía bên kia'), ('Một ngoại lệ', 'chính giữa bàn'), ('Vì sao còn trống', 'mép, xu cũ, xu vừa đặt'), ('Ngọn nến', 'kế hoạch đổi chủ'), ('Dấu hiệu', 'xoay nửa vòng vẫn như cũ')],
        titles=['Chiếc bàn tròn với bảy đồng xu: một đồng thò ra mép, một đồng đè lên đồng khác, năm đồng đúng luật',
                'Cùng một chiếc đĩa vẽ ba lần, đầy với bảy, bốn và ba đồng xu',
                'Chiếc bàn đầy với mười lăm đồng: một đồng ở giữa và bảy đôi, mỗi đôi cùng số nằm đối diện nhau',
                'Hai hình về điều không thể xảy ra: nước đáp đè lên đồng cũ D, và hai đồng đối diện cùng trùm lên chính giữa',
                'Chiếc bàn đầy có chân nến ở giữa và mười bốn đồng xu thành bảy đôi đối diện',
                'Ba bảng ô vuông 4 nhân 4, 4 nhân 5 và 3 nhân 3, có dấu chấm ở chính giữa, trên bảng thứ hai một quân domino nằm trên dấu chấm, trên bảng thứ ba hai quân tranh nhau ô giữa',
                'Các bước của truyện: chứa mấy đồng, tấm gương, một ngoại lệ, vì sao còn trống, ngọn nến, dấu hiệu']),
}


def disc(s, x, y, r, fill, stroke=INK, width=2, opacity=1):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" fill-opacity="{opacity}"/>')


def coin(s, x, y, r, fill=BRASS, words='', colour='#ffffff', opacity=1):
    disc(s, x, y, r, fill, INK, 1.6, opacity)
    if words != '':
        s.text(x, y + 6, words, colour, size=17, bold=True)


def place(cx, cy, r):
    return lambda c: (cx + r * c[0], cy - r * c[1])


def rules(t, num):
    s = Sheet(700, 320)
    cx, cy, r = 350, 160, 27
    p = place(cx, cy, r)
    disc(s, cx, cy, TABLE * r, WOOD)
    for c in ((-3.1, 1.6), (-1.2, -2.9), (0.4, 2.6), (2.9, -1.2), (-0.4, -0.3)):
        coin(s, *p(c), r)
    for c, words in (((4.5, 2.2), t['over']), ((1.9, -2.2), t['onto'])):
        coin(s, *p(c), r, ORANGE, opacity=.85)
        x, y = p(c)
        s.line(x + r + 3, y, 540, y, GREY, 1.5)
        s.text(546, y + 5, words, at='start', size=15, bold=True)
    x, y = p((-3.1, 1.6))
    s.line(x - r - 3, y, 150, y, GREY, 1.5)
    s.text(144, y + 5, t['good'], at='end', size=15, bold=True)
    return s


def saucers(t, num):
    s = Sheet(700, 246)
    r = 34
    for cx, coins in zip((118, 350, 582), (SEVEN, FOUR, THREE), strict=True):
        disc(s, cx, 110, SAUCER * r, SAND)
        for c in coins:
            coin(s, *place(cx, 110, r)(c), r)
        s.text(cx, 236, t['coins'].format(len(coins)), size=17, bold=True)
    return s


def game(s, t, moves, cx, cy, r, champion_first):
    p = place(cx, cy, r)
    disc(s, cx, cy, TABLE * r, WOOD)
    for n, c in enumerate(moves, 1):
        coin(s, *p(c), r, *((BLUE, n) if champion_first else (VISITOR, n, INK)))
        coin(s, *p(opposite(c)), r, *((VISITOR, n, INK) if champion_first else (BLUE, n)))
    s.text(cx - TABLE * r - 14, cy + 5, t['window'], GREY, at='end', size=15)
    s.text(cx + TABLE * r + 14, cy + 5, t['door'], GREY, at='start', size=15)


def whole_game(t, num):
    s = Sheet(700, 370)
    game(s, t, GUEST, 350, 185, 32.5, False)
    coin(s, 350, 185, 32.5, BLUE)
    return s


def reasons(t, num):
    s = Sheet(700, 330)
    r = 30
    p = place(178, 162, r)
    disc(s, 178, 162, 4.3 * r, WOOD)
    c, d = (2.3, 1.5), (-1.3, -2.5)
    for q, name in ((d, 'D'), (opposite(d), 'D′')):
        coin(s, *p(q), r, BRASS, name, INK)
    coin(s, *p(c), r, BLUE, opacity=.6)
    coin(s, *p(opposite(c)), r, VISITOR, opacity=.7)
    s.line(*p(c), *p(opposite(c)), INK, 1.6, dash='5 5')
    s.line(*p(d), *p(opposite(d)), GREY, 1.4, dash='3 5')
    for q, name in ((d, 'D'), (opposite(d), 'D′')):
        s.text(p(q)[0], p(q)[1] + 6, name, size=17, bold=True)
    s.dot(178, 162, INK, 4)
    s.text(178, 318, t['old'], size=15, bold=True)
    x, y = p(c)
    s.text(322, 74, t['champ'], BLUE, at='start', size=14, bold=True)
    s.line(x + 24, y - 20, 318, 72, BLUE, 1.3)
    x, y = p(opposite(c))
    s.text(6, 292, t['answer'], INK, at='start', size=14, bold=True)
    s.line(x - 20, y + 24, 48, 278, INK, 1.3)
    q = place(540, 162, 74)
    a = (.62, .36)
    coin(s, *q(a), 74, BLUE, opacity=.45)
    coin(s, *q(opposite(a)), 74, VISITOR, opacity=.55)
    s.line(*q(a), *q(opposite(a)), INK, 1.6, dash='5 5')
    s.dot(540, 162, INK, 6)
    s.dot(*q(a), BLUE, 4)
    s.dot(*q(opposite(a)), INK, 4)
    s.text(540, 318, t['close'], size=15, bold=True)
    return s


def candle(t, num):
    s = Sheet(700, 370)
    r = 32.5
    game(s, t, CANDLE, 350, 185, r, True)
    disc(s, 350, 185, FOOT * r, '#8c8f94')
    disc(s, 350, 185, 17, '#fffdf7', INK, 1.6)
    s.path('M350 172c9 10 7 20 0 21c-7 -1 -9 -11 0 -21z', '#f4b942', ORANGE, 1.5)
    return s


def boards(t, num):
    s = Sheet(700, 236)
    u = 36
    for cx, (rows, cols), words in zip((116, 350, 584), ((4, 4), (4, 5), (3, 3)), (t['second'], t['first'], t['none']), strict=True):
        x0, y0 = cx - cols * u / 2, 98 - rows * u / 2
        for i in range(rows):
            for j in range(cols):
                s.rect(x0 + j * u, y0 + i * u, u, u, SAND if (i + j) % 2 else '#ffffff', GREY, 1.2)
        if (rows, cols) == (4, 5):
            k = [b for b in range(20) if MIDDLE >> b & 1]
            i, j = divmod(k[0], cols)
            high = (k[1] - k[0]) // cols + 1
            s.rect(x0 + j * u + 4, y0 + i * u + 4, u - 8, high * u - 8, ORANGE, INK, 1.5, r=7, opacity=.75)
        if (rows, cols) == (3, 3):   # two dominoes, each the other one after half a turn, and both need the middle square
            s.rect(x0 + u + 4, y0 + u + 4, 2 * u - 8, u - 8, ORANGE, INK, 1.5, r=7, opacity=.75)
            s.add(f'<rect x="{x0 + 4}" y="{y0 + u + 8}" width="{2 * u - 8}" height="{u - 16}" rx="6" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>')
        s.dot(cx, 98, INK, 6)
        s.text(cx, 196, f'{rows} × {cols}', size=17, bold=True)
        s.text(cx, 220, words, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [rules, saucers, whole_game, reasons, candle, boards, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
