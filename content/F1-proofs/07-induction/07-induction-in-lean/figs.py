"""The pictures of tale 7.7."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BAD, GOOD

LIGHT = '#f2c14e'
PAPER = '#fbfaf5'
TEXT = {
    'en': dict(each='Each lamp burns?', every='for each n', know='given', show='to show', match='the match', arm='the arm', zero='zero', two='two times S(3)', new='one new column for each', right='the rule', slip="Oliver's copy", lamp='lamp', sum='together',
               c='The card in the drawer', c1='two ways to make a number', s='The two slips', s1='zero and succ, match and arm', y='The clerk says yes', y1='the claim follows as it is written', p='Somebody reads the claim', p1='Does it say what we mean?',
               l='Somebody goes up with a ladder', l1='Does the brass bend?', r='One can rely on the lamps',
               t1='A window with bars, the clerk behind it, and Oliver with a long roll', t2='A zero in three envelopes', t3='One claim above, two slips below it', t4='A rectangle of 3 by 4 squares grows into one of 4 by 5', t5='Two bar charts of the spoons for lamps 0 to 4', t6='Boxes that carry the result'),
    'vi': dict(each='Đèn nào cũng cháy?', every='với mọi n', know='cho biết', show='cần chứng minh', match='que diêm', arm='cánh tay đồng', zero='zero', two='hai lần S(3)', new='thêm mỗi bên một cột', right='quy tắc đúng', slip='bản chép của Oliver', lamp='đèn số', sum='tổng cộng',
               c='Tấm thẻ trong ngăn kéo', c1='hai cách làm ra một số', s='Hai mảnh giấy', s1='zero và succ, que diêm và cánh tay', y='Người thư ký nói được', y1='điều đã viết được suy ra đúng cách', p='Có người đọc lại điều đã viết', p1='Có phải là điều ta muốn nói?',
               l='Có người vác thang lên xem', l1='Cánh tay đồng có cong không?', r='Có thể tin vào các ngọn đèn',
               t1='Ô cửa có song sắt, người thư ký ngồi sau, Oliver cầm cuộn giấy dài', t2='Một số 0 trong ba lớp phong bì', t3='Điều cần chứng minh ở trên, hai mảnh giấy ở dưới', t4='Hình chữ nhật 3 nhân 4 ô lớn lên thành 4 nhân 5 ô', t5='Hai biểu đồ cột số thìa dầu cho các đèn từ 0 đến 4', t6='Các ô đỡ lấy kết luận'),
}


def lamp(s, x, y, on, k=1.0):
    """A lamp whose post stands at (x, y)."""
    s.line(x, y, x, y - 30 * k, INK, 3 * k)
    if on:
        s.dot(x, y - 43 * k, LIGHT, 21 * k)
        s.body[-1] = s.body[-1].replace('/>', ' fill-opacity="0.45"/>')
    s.rect(x - 8 * k, y - 54 * k, 16 * k, 23 * k, LIGHT if on else '#d5d5d5', INK, 1.6, r=2)
    s.poly([(x - 10 * k, y - 54 * k), (x + 10 * k, y - 54 * k), (x, y - 64 * k)], INK)
    if on:
        s.path(f'M{x} {y - 34 * k}q{-5 * k} {-6 * k} 0 {-14 * k}q{5 * k} {8 * k} 0 {14 * k}z', fill=ORANGE)


def box(s, x, y, w, h, a, b, stroke=INK, fill=SAND):
    s.rect(x, y, w, h, fill, stroke, 1.8 if stroke == INK else 2.5, r=9)
    s.text(x + w / 2, y + (30 if b else h / 2 + 6), a, bold=True)
    if b:
        s.text(x + w / 2, y + 54, b, size=15)


def draw(lang, t, num):
    s = Sheet(700, 326)
    s.rect(390, 10, 300, 296, '#e4ddcb', INK, 1.8)
    s.rect(442, 52, 196, 150, '#5b5346', INK, 2)
    s.add(kit.person(('bernard', dict(coat='#7c8288', hair='#4c4c4c')), 540, 268, 1.25, look=-1))
    s.rect(430, 202, 220, 20, '#a07a4a', INK, 1.8)
    s.rect(430, 222, 220, 84, '#e4ddcb', '#e4ddcb', 1)
    for i in range(1, 7):
        s.line(442 + 28 * i, 52, 442 + 28 * i, 190, '#2b2b2b', 3.4)
    s.rect(442, 52, 196, 150, 'none', INK, 2.4)
    s.rect(462, 20, 156, 24, PAPER, INK, 1.2, r=2)
    s.text(540, 37, t['each'], size=14, bold=True)
    s.path('M340 214L452 200V212L340 230Q318 232 316 248Q314 262 290 262H60V240H284Q296 240 298 230Q302 216 340 214z', PAPER, INK, 1.5)
    for i in range(8):
        lamp(s, 276 - 27 * i, 259, True, .26)
    s.path('M41 251a15 15 0 1 0 30 0a15 15 0 1 0 -30 0z', PAPER, INK, 1.6)
    s.path('M49 251a7 7 0 1 0 14 0a7 7 0 1 0 -14 0z', 'none', INK, 1.4)
    s.line(0, 306, 700, 306, INK, 2)
    s.add(kit.person('oliver', 352, 306, 1.0, look=1, arm=20))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 230)
    for i, (w, h, c) in enumerate(((560, 196, '#efe3c8'), (420, 142, '#f6edd8'), (280, 88, PAPER))):
        x, y = 90 + 62 * i, 16 + 34 * i
        s.rect(x, y, w, h, c, INK, 2, r=5)
        s.text(x + 34, y + 26, 'succ', BLUE, bold=True)
        s.text(x + w - 24, y + h - 14, 3 - i, ORANGE, bold=True, size=20)
    s.rect(300, 100, 92, 56, '#fff', INK, 2, r=5)
    s.text(346, 124, t['zero'], BLUE, bold=True)
    s.text(346, 147, 0, ORANGE, bold=True, size=20)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 330)
    s.rect(190, 14, 320, 74, '#fff', BLUE, 2.5, r=9)
    s.text(350, 44, '2 · S(n) = n(n + 1)', bold=True, size=19)
    s.text(350, 70, t['every'], size=15)
    s.arrow(270, 92, 180, 138, INK, 2.2)
    s.arrow(430, 92, 500, 138, INK, 2.2)
    s.rect(30, 142, 260, 176, PAPER, INK, 1.8)
    s.text(46, 168, 'zero', BLUE, at='start', bold=True)
    s.text(274, 168, t['match'], at='end', size=15)
    s.text(160, 228, t['show'], GREY, size=15)
    s.text(160, 254, '2 · S(0) = 0 · 1', bold=True, size=18)
    s.rect(330, 142, 340, 176, PAPER, INK, 1.8)
    s.text(346, 168, 'succ k ih', BLUE, at='start', bold=True)
    s.text(654, 168, t['arm'], at='end', size=15)
    s.text(500, 200, t['know'], GREY, size=15)
    s.text(500, 224, '2 · S(k) = k(k + 1)', bold=True, size=18)
    s.arrow(500, 234, 500, 258, ORANGE, 2.6)
    s.text(500, 278, t['show'], GREY, size=15)
    s.text(500, 302, '2 · S(k + 1) = (k + 1)(k + 2)', bold=True, size=18)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 262)
    u = 42
    for x0, cols, new in ((66, 3, False), (400, 5, True)):
        for c in range(cols):
            k = c if new else c + 1
            for r in range(4):
                a = r < k                     # the first staircase stands at the bottom, the second hangs from the top
                fresh = new and c in (0, 4)
                s.rect(x0 + c * u, 184 - r * u, u, u, (BLUE if a else '#9cc0e6') if not fresh else (ORANGE if a else '#f0b27a'), '#fff', 2)
        s.rect(x0, 184 - 3 * u, cols * u, 4 * u, 'none', INK, 2)
    s.arrow(232, 142, 352, 142, INK, 2.6)
    s.text(66 + 1.5 * u, 252, '3 · 4 = 12', bold=True, size=18)
    s.text(400 + 2.5 * u, 252, '4 · 5 = 20', bold=True, size=18)
    s.text(66 + 1.5 * u, 40, t['two'], BLUE, bold=True)
    s.text(400 + 2.5 * u, 40, t['new'], ORANGE, bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 290)
    for x0, sums, name in ((40, GOOD, 'right'), (390, BAD, 'slip')):
        s.text(x0 + 135, 30, t[name], bold=True)
        for n in range(5):
            x, many = x0 + 27 + 54 * n, sums[n] - (sums[n - 1] if n else 0)
            for j in range(many):
                s.rect(x - 18, 192 - 32 * j, 36, 28, ORANGE if n == 4 else LIGHT, INK, 1.2, r=4)
            s.text(x, 246, n, bold=True)
        s.line(x0 - 4, 222, x0 + 274, 222, INK, 2.2)
        s.text(x0 + 135, 278, f"{t['sum']}: {sums[4]}", bold=True)
    s.text(350, 246, t['lamp'], size=15)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 416)
    box(s, 14, 332, 320, 72, t['c'], t['c1'])
    box(s, 14, 230, 320, 72, t['s'], t['s1'])
    box(s, 14, 128, 320, 72, t['y'], t['y1'], BLUE, '#fff')
    box(s, 366, 230, 320, 72, t['l'], t['l1'])
    box(s, 366, 128, 320, 72, t['p'], t['p1'])
    box(s, 160, 14, 380, 64, t['r'], '', ORANGE, '#fff')
    s.arrow(174, 329, 174, 306, INK, 2)
    s.arrow(174, 227, 174, 204, INK, 2)
    s.arrow(174, 125, 250, 83, INK, 2)
    s.arrow(526, 125, 450, 83, INK, 2)
    s.path('M690 262h6V46H556', stroke=INK, width=2)
    s.poly([(544, 46), (557, 40), (557, 52)], INK)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
