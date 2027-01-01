"""The six pictures of the workshop of A2 13: the table, the loudest push, two sticks, the ring of orders, a shuffle and the window."""
from math import asin, cos, degrees, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ORDERS, PUSH, TRIES, A, act, coin, travel, walk

COAT = ('clara', dict(coat='#5b6f7a', hair='#8d8d8d'))  # Dunmirra
STICK = '#d9a53a'
TEXT = {
    'en': dict(
        push='push', answer='answer', opening='opening {} mm', travel='{} mm', first='first stick', second='second stick, pushed', old='before the push',
        upper='upper two', lower='lower two', start='start', chance='chance', paper='on paper', window='in the machine',
        titles=['Dunmirra, Alice, Oliver and the cat at a table with two crossed sticks of spaghetti, three cards, squared paper, a pencil, a ruler, six slips, beans, a die and two coins',
                'On the left a circle of radius 1 with the push 0.6, 0.8. On the right the answer -2, 2',
                'Two pairs of crossed sticks. With the opening 50 mm the crossing moves 4 mm, with the opening 10 mm it moves 20 mm',
                'Six slips in a ring: ABC, BAC, BCA, CBA, CAB, ACB. Orange and blue lines take turns. A bean lies on ABC',
                'Six bars for the six orders. BAC and ACB have the height one half, the other four are 0. A line at one sixth',
                'On paper the rows 1, 1 and 1, 1.001. The small machine shows 1.00 and has kept 1.00 four times']),
    'vi': dict(
        push='cú đẩy', answer='câu trả lời', opening='độ mở {} mm', travel='{} mm', first='sợi thứ nhất', second='sợi thứ hai, sau khi đẩy', old='trước khi đẩy',
        upper='hai lá trên', lower='hai lá dưới', start='xuất phát', chance='xác suất', paper='trên giấy', window='trong máy',
        titles=['Bà Dunmirra, Alice, Oliver và con mèo bên một cái bàn có hai sợi mì bắt chéo, ba lá bài, giấy kẻ ô, bút chì, thước, sáu mẩu giấy, đậu khô, một con xúc xắc và hai đồng xu',
                'Bên trái là đường tròn bán kính 1 với cú đẩy 0,6; 0,8. Bên phải là câu trả lời -2; 2',
                'Hai cặp sợi mì bắt chéo. Với độ mở 50 mm chỗ cắt chạy đi 4 mm, với độ mở 10 mm chỗ cắt chạy đi 20 mm',
                'Sáu mẩu giấy xếp thành vòng: ABC, BAC, BCA, CBA, CAB, ACB. Đường màu cam và màu xanh xen kẽ nhau. Một hạt đậu nằm trên ABC',
                'Sáu cột cho sáu thứ tự. BAC và ACB cao một phần hai, bốn cột kia bằng 0. Một đường kẻ ở mức một phần sáu',
                'Trên giấy là hai hàng 1, 1 và 1, 1,001. Chiếc máy nhỏ hiện số 1,00 và giữ lại bốn số 1,00']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def table(t, num):
    s = Sheet(700, 330)
    s.add(kit.person(COAT, 150, 246, 1.25), kit.person('alice', 310, 246, 1.2), kit.person('oliver', 470, 246, 1.15))
    s.poly([(70, 190), (600, 190), (660, 286), (20, 286)], '#e3c982', INK, 2)
    s.rect(20, 286, 640, 16, '#cdb06a', INK, 2)
    s.poly([(80, 216), (180, 216), (166, 268), (50, 268)], '#fff', GREY, 1.5)
    for k in range(1, 6):
        s.line(80 + 100 * k / 6, 216, 50 + 116 * k / 6, 268, PALE, 1)
    for k in range(1, 4):
        s.line(80 - 7.5 * k, 216 + 13 * k, 180 - 3.5 * k, 216 + 13 * k, PALE, 1)
    s.line(92, 262, 150, 226, INK, 7)
    s.line(92, 262, 150, 226, ORANGE, 4)
    s.poly([(86, 266), (90, 259), (94, 265)], INK)
    s.rect(196, 264, 160, 16, '#fff', INK, 1.5, 2)
    for k in range(1, 16):
        s.line(196 + 10 * k, 264, 196 + 10 * k, 272 if k % 5 == 0 else 269, INK, 1)
    for k in range(6):
        s.rect(376 + 23 * k, 264, 18, 14, '#fff', INK, 1.2, 1)
    for x, y in ((540, 276), (556, 272), (572, 278), (588, 274), (604, 279), (620, 273), (564, 264)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="4" fill="#f6ead0" stroke="{INK}" stroke-width="1.3"/>')
    for a, b in (((204, 242), (352, 212)), ((206, 214), (350, 250))):
        s.line(*a, *b, INK, 6)
        s.line(*a, *b, '#fbe7a8', 3.5)
    for k, c in enumerate('ABC'):
        s.rect(378 + 42 * k, 206, 34, 48, '#fff', INK, 1.5, 4)
        s.text(395 + 42 * k, 236, c, size=18, bold=True)
    s.rect(520, 224, 28, 28, '#fff', INK, 1.5, 5)
    for x, y in ((527, 231), (541, 231), (534, 238), (527, 245), (541, 245)):
        s.dot(x, y, INK, 2.4)
    for x, y in ((574, 226), (604, 244)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="8" fill="#e8b93c" stroke="{INK}" stroke-width="1.5"/>')
    s.add(kit.cat(610, 192, .9))
    return s


def loudest(t, num):
    s, push = Sheet(700, 312), TRIES[1][1]
    p = s.plane(150, 160, 86, (-1, 1), (-1, 1), numbers=False)
    s.text(246, 178, '1', GREY, size=14)
    s.text(138, 66, '1', GREY, size=14)
    s.ring(150, 160, 86, colour=BLUE, width=2, dash='')
    s.arrow(150, 160, *p(*map(float, push)), ORANGE, 4)
    s.text(p(.6, .8)[0] + 10, p(.6, .8)[1] - 8, pair(push, num), at='start', bold=True)
    s.text(150, 302, t['push'], bold=True)
    q = s.plane(480, 160, 26, (-6, 6), (-4, 4), step=2, num=num)
    s.arrow(480, 160, *q(*map(float, act(A, push))), ORANGE, 4)
    s.text(q(-2, 2)[0] - 6, q(-2, 2)[1] - 10, pair(act(A, push), num), at='end', bold=True)
    s.text(480, 302, t['answer'], bold=True)
    return s


def sticks(t, num):
    s, u = Sheet(700, 290), 2.5
    for x0, w in ((50, 50), (390, 10)):
        y0, a, go = 200, asin(w / 100), float(travel(w))

        def at(x, y, x0=x0, y0=y0):
            return x0 + u * x, y0 - u * y

        def along(start, r, a=a, at=at):
            return at(start + r * cos(a), r * sin(a))

        s.line(*at(-12, 0), *at(112, 0), STICK, 4)
        s.line(*along(0, -12), *along(0, 104), GREY, 2, '6 5')
        s.line(*along(go, -14), *along(go, 104 - go), ORANGE, 4)
        s.line(*at(100, 0), *along(0, 100 * cos(a)), BLUE, 2)
        s.dot(*at(100, 0), BLUE, 4)
        s.dot(*at(0, 0), INK, 4)
        s.dot(*at(go, 0), INK, 4)
        s.line(*at(0, -7), *at(go, -7), INK, 2)
        for x in (0, go):
            s.line(*at(x, -5), *at(x, -9), INK, 2)
        s.text(at(go / 2, 0)[0], at(0, -17)[1], t['travel'].format(num(go)), bold=True)
        s.text(at(50, 0)[0], 270, t['opening'].format(num(w)), BLUE, size=17, bold=True)
    for k, (word, colour, dash) in enumerate(((t['first'], STICK, ''), (t['second'], ORANGE, ''), (t['old'], GREY, '6 5'))):
        s.line(396, 30 + 24 * k, 430, 30 + 24 * k, colour, 4 if not dash else 2, dash)
        s.text(440, 35 + 24 * k, word, at='start', size=15)
    assert PUSH == 2 and round(degrees(asin(.5))) == 30
    return s


def ring(t, num):
    s, x, y, rx, ry = Sheet(700, 330), 350, 166, 210, 122
    at = [(x + rx * sin(2 * pi * k / 6), y - ry * cos(2 * pi * k / 6)) for k in range(6)]
    for k in range(6):
        s.line(*at[k], *at[(k + 1) % 6], BLUE if k % 2 else ORANGE, 5)
    for (a, b), o in zip(at, ORDERS, strict=True):
        s.rect(a - 42, b - 21, 84, 42, '#fff', INK, 2, 6)
        s.text(a, b + 7, o, size=20, bold=True)
    s.add(f'<ellipse cx="{at[0][0] + 62}" cy="{at[0][1]}" rx="12" ry="8" fill="#f6ead0" stroke="{INK}" stroke-width="2"/>')
    for k, (word, colour) in enumerate(((t['upper'], ORANGE), (t['lower'], BLUE))):
        s.line(276, 154 + 28 * k, 310, 154 + 28 * k, colour, 5)
        s.text(322, 159 + 28 * k, word, at='start', size=16)
    return s


def shuffle(t, num):
    s, x0, y0, u, v = Sheet(700, 290), 90, 236, 96, 360
    for p, word in ((0, '0'), (1 / 6, '1/6'), (1 / 2, '1/2')):
        s.line(x0, y0 - p * v, x0 + 6 * u, y0 - p * v, GREY if not p else PALE, 1.5)
        s.text(x0 - 12, y0 - p * v + 5, word, GREY, 'end', 15)
    for k, o in enumerate(ORDERS):
        p = float(walk(coin, 1)[1][o])
        if p:
            s.rect(x0 + k * u + 16, y0 - p * v, u - 32, p * v, BLUE, opacity=.85)
        s.text(x0 + (k + .5) * u, y0 + 26, o, size=17, bold=True)
    s.line(x0, y0 - v / 6, x0 + 6 * u, y0 - v / 6, ORANGE, 2.5, '7 5')
    s.text(x0 - 60, 26, t['chance'], at='start', size=15)
    return s


def window(t, num):
    s = Sheet(700, 262)
    s.rect(50, 46, 230, 150, '#fff', GREY, 2, 4)
    s.matrix(85, 78, [['1', '1'], ['1', num(1.001, 3)]], 80, 42)
    s.text(165, 232, t['paper'], bold=True)
    s.arrow(304, 120, 366, 120, INK, 3)
    s.rect(390, 30, 236, 176, SAND, INK, 2.5, 12)
    s.rect(452, 44, 112, 44, '#2f3a40', INK, 2, 5)
    s.text(508, 74, num(1.0, 2), '#ffd98a', size=24, bold=True)
    s.matrix(438, 106, [[num(1.0, 2)] * 2] * 2, 70, 38, lambda i, j: ('#fff', .9))
    s.path('M626 130 h22 v-46', stroke=INK, width=5)
    s.dot(648, 80, ORANGE, 9)
    s.text(508, 232, t['window'], bold=True)
    return s


def draw(lang, t, num):
    pictures = (table, loudest, sticks, ring, shuffle, window)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
