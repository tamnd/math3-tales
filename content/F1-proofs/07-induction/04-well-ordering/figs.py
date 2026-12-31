"""The pictures of tale 7.4."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LARGE, SMALL

LIGHT = '#f2c14e'
SET = (14, 9, 3, 10, 6, 5)
TEXT = {
    'en': dict(below='burns some day', culprit='the lowest culprit', works='the arm works', no='no', yes='yes', first='the smallest number', up='upwards: each one lights the next', down='downwards: which dark one is lowest?',
               twice='covered twice: 3 by 3', bare='bare: 2 by 2', mid='the middle', corner='a corner', task='the same task, smaller', a='The first lamp', a1='It is not the culprit.', b='The arm', b1='The culprit is lit after all.', c='The whole numbers', c1='There is a smallest one.', d='The claim holds for all n.', d1='No smallest culprit, so no culprit',
               t1='Three steps, a burning lamp, and above it a dark lamp with a question mark', t2='Steps 0 to 14 with the answers no and yes', t3='Two rows of lamps, one with arrows upwards and one with an arrow down to a dark lamp', t4='Two squares of 5 by 5 in opposite corners of a square of 7 by 7', t5='The middle square on one side, the two corner squares on the other', t6='The line from 0 to 1 with the points one half, one quarter, one eighth and so on', t7='Boxes that carry the result'),
    'vi': dict(below='có ngày sẽ cháy', culprit='thủ phạm thấp nhất', works='cánh tay vẫn tốt', no='không', yes='có', first='số nhỏ nhất', up='đi lên: ngọn nào cũng thắp ngọn kế', down='nhìn xuống: ngọn tối nào thấp nhất?',
               twice='phủ hai lần: 3 nhân 3', bare='còn trống: 2 nhân 2', mid='hình vuông ở giữa', corner='một góc', task='vẫn bài toán ấy, nhỏ hơn', a='Ngọn đèn đầu', a1='Đó không phải thủ phạm.', b='Cánh tay', b1='Thủ phạm rốt cuộc vẫn sáng.', c='Các số tự nhiên', c1='Có số nhỏ nhất.', d='Khẳng định đúng với mọi n.', d1='Không có thủ phạm nhỏ nhất, vậy không có thủ phạm',
               t1='Ba bậc thang, một ngọn đèn cháy, bên trên là ngọn đèn tối có dấu hỏi', t2='Các bậc từ 0 đến 14 với câu trả lời không và có', t3='Hai dãy đèn, một dãy có mũi tên đi lên, một dãy có mũi tên chỉ xuống ngọn tối', t4='Hai hình vuông 5 nhân 5 ở hai góc đối nhau của hình vuông 7 nhân 7', t5='Một bên là hình vuông ở giữa, một bên là hai hình vuông ở góc', t6='Đoạn từ 0 đến 1 với các điểm một nửa, một phần tư, một phần tám, cứ thế', t7='Các ô đỡ lấy kết luận'),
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


def arm(s, x1, y1, x2, y2, k=1.0, colour=ORANGE, up=26):
    """The arm from the lamp at (x1, y1) over to the lamp at (x2, y2)."""
    a, b, c, d = x1 + 9 * k, y1 - 58 * k, x2 - 4 * k, y2 - 66 * k
    s.path(f'M{a:.1f} {b:.1f}C{a + (c - a) * .3:.1f} {min(b, d) - up * k:.1f} {c - (c - a) * .2:.1f} {min(b, d) - up * k:.1f} {c:.1f} {d:.1f}', stroke=colour, width=3)


def stairs(s, x, y, n, w, h, base):
    """n steps to the right and upwards; the top of step i is y - i*h."""
    pts = [(x, base)]
    for i in range(n):
        pts += [(x + i * w, y - i * h), (x + (i + 1) * w, y - i * h)]
    s.poly(pts + [(x + n * w, base)], SAND, INK, 1.6)


def tiles(s, x, y, n, u, c, o=1):
    s.rect(x, y, n * u, n * u, c, opacity=o)
    for k in range(1, n):
        s.line(x + k * u, y, x + k * u, y + n * u, '#fff', 1.2)
        s.line(x, y + k * u, x + n * u, y + k * u, '#fff', 1.2)
    s.rect(x, y, n * u, n * u, stroke=INK, width=1.6)


def draw(lang, t, num):
    s = Sheet(700, 290)
    stairs(s, 40, 244, 3, 206, 46, 280)
    lamp(s, 390, 198, True, 1.5)
    lamp(s, 590, 152, False, 1.5)
    arm(s, 390, 198, 590, 152, 1.5, ORANGE, 12)
    s.text(590, 34, '?', ORANGE, bold=True, size=34)
    s.text(350, 224, t['below'], bold=True)
    s.text(556, 178, t['culprit'], bold=True)
    s.text(494, 96, t['works'], size=15)
    s.add(kit.person('oliver', 110, 244, 1.05, 1, 20))
    s.ring(172, 176, 17, colour=INK, width=4, dash='')
    s.line(160, 189, 146, 204, '#8a5a2b', 6)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 200)
    w = 45
    for n in range(15):
        x, now = 14 + n * w, n <= min(SET)
        s.rect(x, 74, w - 5, 44, '#f3bd8b' if n in SET else '#cfcfcf' if now else '#fff', INK if now else '#c9c9c9', 1.4, r=5)
        s.text(x + 20, 102, n, INK if now or n in SET else '#8c8c8c', bold=now)
        if now:
            s.text(x + 20, 142, t['yes'] if n in SET else t['no'], ORANGE if n in SET else INK, bold=n in SET, size=14 if lang == 'en' else 12)
            if n:
                s.arrow(x - 24, 64, x + 18, 64, INK, 1.8, head=8)
    x = 14 + min(SET) * w + 20
    s.arrow(x, 178, x, 150, ORANGE, 2, head=8)
    s.text(x + 12, 180, t['first'], at='start', bold=True)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 330)
    for y, words in ((130, t['up']), (294, t['down'])):
        s.line(14, y, 640, y, INK, 2)
        s.text(14, y - 100, words, at='start', bold=True)
        for n in range(9):
            x = 60 + 66 * n
            on = y == 130 or n < 5
            lamp(s, x, y, on, .9)
            s.text(x, y + 21, n)
            if n < 8 and (y == 130 or n == 4):
                arm(s, x, y, x + 66, y, .9, ORANGE, 12)
        s.text(664, y - 24, '...')
    s.arrow(590, 222, 412, 222, INK, 2)
    s.text(60 + 66 * 5, 204, '?', ORANGE, bold=True, size=26)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 300)
    u, x, y = 38, 217, 16
    n, m = SMALL, LARGE
    s.rect(x, y, m * u, m * u, '#fff', INK, 2.4)
    tiles(s, x, y, n, u, BLUE, .42)
    tiles(s, x + (m - n) * u, y + (m - n) * u, n, u, BLUE, .42)
    k = 2 * n - m
    tiles(s, x + (m - n) * u, y + (m - n) * u, k, u, '#1f4d7a', .9)
    s.size(x - 14, y, x - 14, y + n * u)
    s.text(x - 28, y + n * u / 2 + 6, n, at='end', bold=True)
    s.size(x + m * u + 14, y, x + m * u + 14, y + (m - n) * u)
    s.text(x + m * u + 28, y + 44, t['bare'], at='start', bold=True)
    s.line(x + (m - n + k) * u - 8, y + 4 * u, x + m * u + 24, y + 4 * u, INK, 1.5)
    s.text(x + m * u + 30, y + 4 * u + 6, t['twice'], at='start', bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 230)
    s.rect(110, 34, 141, 141, '#1f4d7a', INK, 1.6, opacity=.85)
    s.text(300, 112, '=', bold=True, size=30)
    s.rect(350, 54, 100, 100, SAND, INK, 1.6)
    s.text(474, 112, '+', bold=True, size=26)
    s.rect(498, 54, 100, 100, SAND, INK, 1.6)
    s.text(180, 200, t['mid'])
    s.text(400, 180, t['corner'])
    s.text(548, 180, t['corner'])
    s.text(474, 214, t['task'], bold=True)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 170)
    x0, u = 40, 620
    s.line(x0, 100, x0 + u, 100, INK, 2.5)
    for i, name in enumerate(('1', '½', '¼', '⅛', '1/16')):
        x = x0 + u / 2 ** i
        s.dot(x, 100, ORANGE if i else INK, 6)
        s.text(x, 130, name, bold=True)
        if i:
            far = x0 + u / 2 ** (i - 1)
            s.path(f'M{far - 4:.1f} 90Q{(x + far) / 2:.1f} {60 - 30 / i:.1f} {x + 5:.1f} 90', stroke=ORANGE, width=2)
            dx, dy = (x + 5) - (x + far) / 2, 90 - (60 - 30 / i)
            z = (dx * dx + dy * dy) ** .5
            dx, dy = dx / z, dy / z
            s.poly([(x + 5, 91), (x + 5 - 10 * dx - 4 * dy, 91 - 10 * dy + 4 * dx), (x + 5 - 10 * dx + 4 * dy, 91 - 10 * dy - 4 * dx)], ORANGE)
    s.dot(x0, 100, '#fff', 7)
    s.ring(x0, 100, 7, colour=INK, width=2, dash='')
    s.text(x0, 130, '0', bold=True)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 256)
    for i, k in enumerate('abc'):
        x = 8 + 230 * i
        s.rect(x, 168, 224, 72, SAND, INK, r=9)
        s.text(x + 112, 198, t[k], bold=True)
        s.text(x + 112, 222, t[k + '1'], size=15)
        s.arrow(x + 112, 164, 260 + 90 * i, 98, INK, 2)
    s.rect(130, 16, 440, 78, '#fff', ORANGE, 2.5, r=9)
    s.text(350, 48, t['d'], bold=True, size=18)
    s.text(350, 74, t['d1'], size=15)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
