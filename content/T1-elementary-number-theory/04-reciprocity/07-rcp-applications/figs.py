"""The six pictures of T1 4.7: the door and the cake, two dials, four times seven squares, the dial of three, the third door, the road."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import comes, cube, first, primes

SHE = ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
STONE, GRASS, SKY, PEACH, WOOD = '#efece4', '#d5e2c4', '#cfe0f2', '#f6d3b0', '#c99a5f'
FOUR = ('#8fb4dc', '#e9a15f', '#a9bd76', '#d9c04f')
TEXT = {
    'en': dict(
        book='2, 5, 10, 17 ...', marks=['11 marks', '13 marks'], stops='values n² + 1 stop here', empty='0 stays empty', full='n = 5 gives 26', left='three left over',
        at=['only 3 itself', 'they come', 'they never come'], come='comes', stay='never comes', more='and so on',
        road=[('Try one round', 'n = 0 up to p − 1'), ('−1 a square?', 'p leaves 1 by four'), ('Make a square', '4 times, and 3 is left'),
              ('Turn −3 over', 'one dial, three marks'), ('Use the list', 'always one more prime'), ('A cube', 'no dial at all')],
        titles=['A wall with a door under the words n squared plus 1. Quennadom stands beside it with her book. Eleven chairs stand in a row, Oliver beside one of them, a cake on another, and the cat lies in front',
                'Two dials with 11 and 13 marks. On the dial of 11 the marks 1, 2, 4, 5, 6 and 10 are blue and 0 is empty. On the dial of 13 the mark 0 is orange',
                'Four pieces of seven little squares in four colours make a square of five by five. Three little squares are left over',
                'A dial with three marks. At 1 stand 7, 13, 19, 31, 37 and 43, at 2 stand 2, 5, 11, 17, 23 and 29, at 0 stands only 3',
                'Seventeen primes in two rows. 31, 43, 109, 127 and 157 are blue, the other twelve are orange',
                'Six steps: one round, minus 1 as a square, make a square, turn minus 3 over, use the list, a cube']),
    'vi': dict(
        book='2, 5, 10, 17 ...', marks=['11 vạch', '13 vạch'], stops='n² + 1 dừng ở đây', empty='vạch 0 bỏ trống', full='n = 5 cho 26', left='thừa ba ô',
        at=['chỉ có số 3', 'có đến', 'không bao giờ đến'], come='có đến', stay='không bao giờ đến', more='và cứ thế',
        road=[('Thử một vòng', 'n = 0 đến p − 1'), ('Hỏi về −1', 'p chia bốn dư 1'), ('Ghép hình vuông', 'bốn lần, thừa 3'),
              ('Lật ngược −3', 'một mặt, ba vạch'), ('Dùng danh sách', 'luôn có thêm một số'), ('Số lập phương', 'chẳng có mặt nào')],
        titles=['Bức tường có cái cửa, phía trên ghi n bình phương cộng 1. Bà Quennadom cầm sổ đứng cạnh. Mười một cái ghế xếp thành hàng, Oliver đứng cạnh một cái, trên một cái khác có đĩa bánh, con mèo nằm phía trước',
                'Hai mặt đồng hồ 11 và 13 vạch. Trên mặt 11 vạch, các vạch 1, 2, 4, 5, 6 và 10 màu xanh, vạch 0 trống. Trên mặt 13 vạch, vạch 0 màu cam',
                'Bốn mảnh bảy ô vuông với bốn màu ghép thành hình vuông năm nhân năm. Còn thừa ba ô',
                'Mặt đồng hồ ba vạch. Ở vạch 1 có 7, 13, 19, 31, 37 và 43, ở vạch 2 có 2, 5, 11, 17, 23 và 29, ở vạch 0 chỉ có 3',
                'Mười bảy số nguyên tố xếp hai hàng. 31, 43, 109, 127 và 157 màu xanh, mười hai số kia màu cam',
                'Sáu bước: thử một vòng, hỏi về trừ một, ghép hình vuông, lật ngược trừ ba, dùng danh sách, số lập phương']),
}


def at(x, y, r, k, n):
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def chair(s, x, y):
    s.line(x, y - 58, x, y, WOOD, 4)
    s.line(x + 24, y - 28, x + 24, y, WOOD, 4)
    s.rect(x - 3, y - 31, 30, 6, WOOD, '#7a5a3c', 1, 2)
    s.rect(x - 3, y - 60, 7, 14, WOOD, '#7a5a3c', 1, 2)


def door(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 270, '#e3e8ea', 'none')
    s.rect(0, 60, 700, 210, '#d6cdbd', 'none')
    for r in range(7):
        s.line(0, 60 + 30 * r, 700, 60 + 30 * r, '#bfb39f', 1.2)
        for c in range(9):
            x = 80 * c + (40 if r % 2 else 0)
            s.line(x, 60 + 30 * r, x, 90 + 30 * r, '#bfb39f', 1.2)
    s.rect(0, 268, 700, 82, GRASS, 'none')
    s.path('M66 270V140Q66 92 114 92Q162 92 162 140V270Z', '#7a5a3c', INK, 2)
    s.line(114, 93, 114, 270, INK, 1.5)
    s.dot(150, 192, '#e3c65a', 5)
    s.rect(52, 40, 124, 42, '#fff', INK, 2, 6)
    s.text(114, 69, 'n² + 1', size=22, bold=True)
    s.add(kit.person(SHE, 208, 316, .98, 1, 20))
    s.rect(228, 218, 34, 26, '#8c2f39', INK, 1.4, 2)
    s.rect(236, 118, 132, 34, '#fff', INK, 1.4, 8)
    s.text(302, 141, t['book'], size=15)
    s.line(246, 214, 262, 154, INK, 1.2, '3 3')
    for k in range(11):
        chair(s, 290 + 36 * k, 292)
    s.rect(436, 254, 24, 8, '#fff', INK, 1.2, 3)
    s.path('M438 254V242Q448 232 458 242V254Z', '#c98a4b', INK, 1.2)
    s.text(448, 228, '11', ORANGE, size=20, bold=True)
    s.add(kit.person('oliver', 416, 338, .9, 1, 20))
    s.add(kit.cat(520, 336, .85))
    return s


def dials(t, num):
    s = Sheet(700, 350)
    for i, (x, n) in enumerate(((175, 11), (525, 13))):
        y, r = 158, 116
        hit = {first(k) % n for k in range(n)}
        s.add(f'<circle cx="{x}" cy="{y}" r="{r + 26}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
        for k in range(n):
            cx, cy = at(x, y, r, k, n)
            fill = ORANGE if k == 0 and 0 in hit else BLUE if k in hit else '#fff'
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="18" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>')
            s.text(cx, cy + 6, k, '#fff' if k in hit else INK, bold=True)
        assert (0 in hit) == (n == 13)
        s.text(x, y - 4, t['marks'][i], size=18, bold=True)
        s.text(x, y + 22, t['full'] if n == 13 else t['empty'], '#b5521b', size=16)
    s.dot(262, 330, BLUE, 9)
    s.text(280, 336, t['stops'], at='start')
    return s


def squares(t, num):
    s = Sheet(700, 270)
    u = 34

    def cells(x, y, w, h, colour):
        for i in range(w):
            for j in range(h):
                s.rect(x + u * i, y + u * j, u, u, colour, '#fff', 1.5)
        s.rect(x, y, u * w, u * h, 'none', INK, 2)
    x0, y0 = 300, 34
    for (i, j, w, h), colour in zip(((0, 0, 3, 2), (3, 0, 2, 3), (2, 3, 3, 2), (0, 2, 2, 3)), FOUR, strict=True):
        cells(x0 + u * i, y0 + u * j, w, h, colour)
    cells(x0 + 2 * u, y0 + 2 * u, 1, 1, FOUR[0])
    s.text(x0 + 2.5 * u, y0 + 5 * u + 34, '4 · 7 = 5 · 5 + 3', size=18, bold=True)
    cells(70, 70, 3, 2, FOUR[0])
    cells(70 + 3 * u + 12, 70 + u, 1, 1, FOUR[0])
    s.text(70 + 2 * u, 70 + 2 * u + 34, '7 = 2 · 3 + 1', size=18, bold=True)
    s.arrow(236, 118, 284, 118, INK, 2.5)
    for k in range(3):
        cells(540 + 46 * k, 90, 1, 1, FOUR[k + 1])
    s.text(603, 160, t['left'], size=17)
    return s


def three(t, num):
    s = Sheet(700, 350)
    x, y, r = 350, 168, 92
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 30}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
    colour = {0: '#6b7f52', 1: BLUE, 2: ORANGE}
    for k in range(3):
        cx, cy = at(x, y, r, k, 3)
        s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="22" fill="{colour[k]}" stroke="{INK}" stroke-width="1.6"/>')
        s.text(cx, cy + 7, k, '#fff', size=20, bold=True)
    s.text(500, 52, '3', '#4f6138', size=20, bold=True)
    s.text(500, 78, t['at'][0], size=16)
    s.line(376, 71, 480, 50, GREY, 1.5)
    for k, x0 in ((1, 588), (2, 112)):
        ps = [p for p in primes(44) if p % 3 == k][:6]
        for i, p in enumerate(ps):
            s.text(x0 + (i % 3 - 1) * 48, 214 + 32 * (i // 3), p, BLUE if k == 1 else '#b5521b', size=20, bold=True)
        s.text(x0, 280, t['more'], size=15, italic=True)
        s.text(x0, 310, t['at'][k], size=17, bold=True)
        s.line(x + (106 if k == 1 else -106), 214, x0 + (-72 if k == 1 else 72), 214, GREY, 1.5)
    return s


def third(t, num):
    s = Sheet(700, 210)
    ps = [p for p in primes(160) if p % 3 == 1]
    for i, p in enumerate(ps):
        row, col = divmod(i, 9)
        x, y = 62 + 72 * col + 36 * row, 46 + 66 * row
        yes = comes(p, cube)
        s.add(f'<circle cx="{x}" cy="{y}" r="26" fill="{BLUE if yes else PEACH}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x, y + 6, p, '#fff' if yes else INK, size=17, bold=True)
    for x, c, words in ((190, BLUE, t['come']), (370, PEACH, t['stay'])):
        s.add(f'<circle cx="{x}" cy="178" r="10" fill="{c}" stroke="{INK}" stroke-width="1.3"/>')
        s.text(x + 20, 184, words, at='start')
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((door, dials, squares, three, third, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
