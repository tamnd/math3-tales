"""The pictures of T1 1.6."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CANDIDATES, CHILDREN, FOUR, LEVELS, THREE, digits


def wheel(s, x, y, w, h, digit, colour=SAND, words=INK, size=26):
    """One wheel of the lock with its digit, and a piece of the digits before and after it."""
    s.rect(x, y, w, h, colour, INK, 2, 7)
    s.line(x + 5, y + 13, x + w - 5, y + 13, GREY, 1.4)
    s.line(x + 5, y + h - 13, x + w - 5, y + h - 13, GREY, 1.4)
    s.text(x + w / 2, y + h / 2 + size * .36, digit, words, bold=True, size=size)


TEXT = {
    'en': dict(t1='Seven numbers that end in 3', number='number', square='leaves at 49', t2='Two strips and a corner', zero='multiple of 49', strip='strip', t3='Two ways to open the lock', wheels='wheels',
               t4='The answers of the question about the cake', chairs='{} chairs', none='no child', t6='The lock of the professor', more='and on', old='the four wheels of the pantry',
               t5='The road of this tale', road=[('A lock of 2401', 'wheel by wheel'), ('Lift from 7 to 49', 'one of seven is right'), ('Two strips', 'the corner falls away'), ('No strips', 'all children or none'),
                                                 ('The tray', '1000 = 8 · 125'), ('No last wheel', 'a 7-adic number')]),
    'vi': dict(t1='Bảy số có chữ số cuối là 3', number='số', square='dư khi chia 49', t2='Hai dải và một góc', zero='bội của 49', strip='dải', t3='Hai cách mở ổ khóa', wheels='số vòng',
               t4='Các nghiệm của câu hỏi chia bánh', chairs='{} ghế', none='không con', t6='Ổ khóa của giáo sư', more='còn nữa', old='bốn vòng của kho thức ăn',
               t5='Con đường của truyện này', road=[('Ổ khóa 2401 số', 'vặn từng vòng một'), ('Nâng từ 7 lên 49', 'trong bảy số đúng một'), ('Hai dải', 'góc bỏ đi được'), ('Không có dải', 'đủ con hoặc không con'),
                                                    ('Khay bánh', '1000 = 8 · 125'), ('Không vòng cuối', 'số 7-adic')]),
}


def draw(lang, t, num):
    s = Sheet(700, 236)
    s.dot(394, 32, BLUE, 20, 3)
    s.text(118, 122, t['number'], at='end', size=15)
    s.text(118, 192, t['square'], at='end', size=15)
    for i, (x, q) in enumerate(CANDIDATES):
        cx, good = 160 + 78 * i, q == 2
        s.line(394, 53, cx, 94, ORANGE if good else GREY, 3 if good else 1.6)
        s.dot(cx, 116, ORANGE if good else '#fff', 20)
        s.ring(cx, 116, 20, 20, INK if good else GREY, 2, dash=None)
        s.text(cx, 122, x, '#fff' if good else INK, bold=True)
        s.arrow(cx, 140, cx, 166, INK, 1.8, head=8)
        if good:
            s.rect(cx - 22, 170, 44, 34, '#fff', ORANGE, 3, 6)
        s.text(cx, 193, q, bold=good, size=18 if good else 16)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 330)
    x0, y0, a, b = 200, 34, 96, 160
    s.rect(x0, y0, a, a, BLUE, INK, 2, opacity=.3)
    s.rect(x0 + a, y0, b, a, ORANGE, INK, 2, opacity=.3)
    s.rect(x0, y0 + a, a, b, ORANGE, INK, 2, opacity=.3)
    s.rect(x0 + a, y0 + a, b, b, '#fff', GREY, 2)
    s.line(x0 + a, y0 + a, x0 + a + b, y0 + a + b, GREY, 1.4, '5 5')
    s.text(x0 + a / 2, y0 + a / 2 + 7, '9', bold=True, size=20)
    s.text(x0 + a + b / 2, y0 + a / 2 + 7, '3 · 7t', bold=True, size=20)
    s.text(x0 + a / 2, y0 + a + b / 2 + 7, '3 · 7t', bold=True, size=20)
    s.text(x0 + a + b * .68, y0 + a + b * .36, '49t²', bold=True, size=20)
    s.text(x0 + a / 2, y0 - 10, '3')
    s.text(x0 + a + b / 2, y0 - 10, '7t')
    s.text(x0 - 14, y0 + a / 2 + 6, '3', at='end')
    s.text(x0 - 14, y0 + a + b / 2 + 6, '7t', at='end')
    s.arrow(530, 210, x0 + a + b + 6, 210, INK, 2)
    s.text(540, 215, t['zero'], at='start', bold=True)
    s.text(476, y0 + a / 2 + 6, t['strip'], at='start', bold=True)
    s.text(x0 + a / 2, y0 + a + b + 24, t['strip'], bold=True)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 268)
    s.text(12, 32, t['wheels'], at='start', size=15)
    for k in range(4):
        s.text(600 - 150 * k, 32, k + 1, bold=True)
    for row, (ways, colour) in enumerate(((THREE, ORANGE), (FOUR, BLUE))):
        y = 52 + 108 * row
        d = digits(ways[3], 7, 4)
        for k in range(4):
            x = 566 - 150 * k
            wheel(s, x, y, 68, 58, d[3 - k], colour, '#fff')
            s.text(x + 34, y + 80, ways[k], bold=k == 3, size=18 if k == 3 else 16)
            if k:
                s.arrow(x + 146, y + 29, x + 74, y + 29, INK, 2.4)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 330)
    where = {(2, 1): 370, (4, 1): 235, (4, 3): 535, (8, 1): 165, (8, 5): 305, (8, 3): 465, (8, 7): 605, (16, 1): 130, (16, 9): 200, (16, 7): 570, (16, 15): 640}
    for i, m in enumerate((2, 4, 8, 16)):
        y = 38 + 82 * i
        s.text(12, y + 6, t['chairs'].format(m), at='start', bold=True, size=15)
        for x in LEVELS[m]:
            if m < 16:
                for z in CHILDREN[m, x]:
                    s.line(where[m, x], y, where[2 * m, z], y + 82, INK, 2)
                if not CHILDREN[m, x]:
                    s.line(where[m, x], y, where[m, x], y + 40, GREY, 2, '4 5')
                    s.text(where[m, x], y + 60, t['none'], size=14)
        for x in LEVELS[m]:
            alive = m == 16 or CHILDREN[m, x]
            s.dot(where[m, x], y, ORANGE if alive else '#fff', 19)
            s.ring(where[m, x], y, 19, 19, INK, 2, dash=None)
            s.text(where[m, x], y + 6, x, '#fff' if alive else INK, bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('05', lang, t['t5'])

    s = Sheet(700, 176)
    d = digits(THREE[8], 7, 9)
    for i, v in enumerate(d):
        old = i > 4
        wheel(s, 106 + 64 * i, 34, 56, 74, v, ORANGE if old else SAND, '#fff' if old else INK)
    s.arrow(94, 71, 22, 71, INK, 2.6, dash='7 6')
    s.text(56, 100, t['more'], size=15)
    s.size(106 + 64 * 5, 126, 106 + 64 * 8 + 56, 126, t['old'], gap=12)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
