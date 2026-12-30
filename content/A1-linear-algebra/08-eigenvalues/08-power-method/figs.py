"""Pictures of A1 8.8: a sealed crate, slips as arrows, a race of two parts, a perpendicular, three speeds and three failures."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import SWAP, TURN, A, left, slips

TEXT = {
    'en': dict(slot_in='IN', slot_out='OUT', seal='sealed', sep=', ', line='line of (1, 1)', start='start', passes='pass', strong='part along (1, 1)', weak='part along (1, −1)',
               x='x', ax='Ax', foot='2.8 x', of='line of x', share='share of the wrong part', number='number of passes',
               speeds=['1.01 and 0.99', '5 and 4', '3 and 1'], fails=['no strong part', '1 and −1', 'i and −i'],
               notes=['the arrow stands still', 'it jumps to and fro', 'it goes round'], strongest='the strongest line',
               road=[('Put in any arrow', 'by dice'), ('Out and in again', 'the strongest part wins'), ('Cut the slip', 'only the line counts'),
                     ('Rayleigh quotient', 'one fair number'), ('Has it stopped?', 'if not, once more'), ('A second start', 'does it agree?')],
               titles=['A crate with two slots, a slip that goes in and a slip that comes out', 'Arrows of the slips that turn towards the diagonal',
                       'Bars for the two parts of the slip in the passes 0 to 4', 'A perpendicular from the tip of Ax to the line of x',
                       'Three curves for the share of the wrong part', 'Three machines for which the method fails', 'The road to the strongest eigenvalue']),
    'vi': dict(slot_in='VÀO', slot_out='RA', seal='niêm phong', sep='; ', line='đường thẳng của (1; 1)', start='phiếu đầu', passes='lượt', strong='phần dọc theo (1; 1)',
               weak='phần dọc theo (1; −1)', x='x', ax='Ax', foot='2,8 x', of='đường thẳng của x', share='tỷ lệ của phần sai', number='số lượt',
               speeds=['1,01 và 0,99', '5 và 4', '3 và 1'], fails=['không có phần mạnh', '1 và −1', 'i và −i'],
               notes=['mũi tên đứng yên', 'nhảy qua nhảy lại', 'đi vòng tròn'], strongest='đường thẳng mạnh nhất',
               road=[('Chọn một mũi tên', 'gieo xúc xắc'), ('Ra thì cho vào lại', 'phần mạnh nhất thắng'), ('Cắt phiếu', 'chỉ cần phương'),
                     ('Thương Rayleigh', 'một số công bằng'), ('Đã dừng chưa?', 'chưa thì làm tiếp'), ('Thử phiếu khác', 'kết quả có như cũ?')],
               titles=['Cái thùng có hai khe, một tờ phiếu đi vào và một tờ phiếu đi ra', 'Các mũi tên của những tờ phiếu ngả về đường chéo',
                       'Độ dài hai phần của tờ phiếu từ lượt 0 đến lượt 4', 'Đường vuông góc từ đầu mũi tên Ax xuống đường thẳng của x',
                       'Ba đường cong cho tỷ lệ của phần sai', 'Ba cỗ máy làm phương pháp thất bại', 'Con đường đến trị riêng mạnh nhất']),
}


def slip(s, x, y, words):
    s.rect(x, y, 76, 38, '#fff', INK, 1.5)
    s.text(x + 38, y + 25, words, bold=True)


def crate(t, num):
    s = Sheet(700, 270)
    for k in range(5):
        s.rect(220, 42 + 38 * k, 260, 38, '#dfc08f', '#8a6a3a', 1.5)
    s.line(300, 42, 300, 232, GREY, 2.5)
    s.line(400, 42, 400, 232, GREY, 2.5)
    for x, y in ((234, 54), (466, 54), (234, 220), (466, 220), (350, 54), (234, 137 - 38), (466, 137 - 38)):
        s.dot(x, y, INK, 3)
    s.dot(350, 100, '#b3261e', 22)
    s.ring(350, 100, 15, None, '#7d1a14', 1.5, dash='')
    s.text(350, 145, t['seal'], size=14)
    for x, word in ((226, 'slot_in'), (422, 'slot_out')):
        s.rect(x, 164, 52, 12, INK, r=3)
        s.text(x + 26, 193, t[word], bold=True, size=15)
    slip(s, 24, 151, f'(1{t["sep"]}0)')
    slip(s, 600, 151, f'(2{t["sep"]}1)')
    s.arrow(110, 170, 212, 170, BLUE, 4, head=14)
    s.arrow(488, 170, 590, 170, ORANGE, 4, head=14)
    return s


def fan(t, num):
    s, x0, y0, r = Sheet(700, 390), 130, 340, 300
    s.line(x0, y0, x0 + 450, y0, GREY, 1.2)
    s.line(x0, y0, x0, 60, GREY, 1.2)
    s.line(x0, y0, x0 + 292, y0 - 292, GREY, 2, '7 5')
    s.text(x0 + 278, y0 - 306, t['line'], at='end')
    for k, (a, b) in enumerate(slips(A, (1, 0), 4)):
        n = hypot(a, b)
        x, y = x0 + r * a / n, y0 - r * b / n
        s.arrow(x0, y0, x, y, BLUE if k == 0 else ORANGE, 3)
        if k < 3:
            s.text(x + 14, y + (22 if k == 0 else 5), f'{t["start"] if k == 0 else k}: ({a}{t["sep"]}{b})', at='start', bold=True)
        else:
            ly = y0 - 222 if k == 3 else y0 - 248
            s.line(x + 5, y - 2, x + 92, ly - 4, GREY, 1)
            s.text(x + 98, ly, f'{k}: ({a}{t["sep"]}{b})', at='start', bold=True)
    return s


def race(t, num):
    s = Sheet(700, 370)
    s.rect(60, 16, 26, 14, BLUE)
    s.text(94, 29, t['strong'], at='start')
    s.rect(360, 16, 26, 14, ORANGE)
    s.text(394, 29, t['weak'], at='start')
    u = 6.4
    for k in range(5):
        y = 56 + 62 * k
        s.text(74, y + 24, f'{t["passes"]} {k}', at='end', bold=True)
        s.line(88, y - 4, 88, y + 40, GREY, 1.2)
        s.bar(88, y, u * 3 ** k, 16, BLUE)
        s.bar(88, y + 20, u, 16, ORANGE)
        s.text(88 + u * 3 ** k + 9, y + 14, num(3 ** k / 2), at='start', size=15)
        s.text(88 + u + 9, y + 34, num(.5), at='start', size=15)
    return s


def foot(t, num):
    s = Sheet(700, 370)
    x0, y0, u = 90, 330, 66

    def p(x, y):
        return x0 + u * x, y0 - u * y

    s.line(*p(-.4, 0), *p(7.6, 0), GREY, 1.2)
    s.line(*p(0, -.3), *p(0, 4.6), GREY, 1.2)
    s.line(*p(0, 0), *p(7.4, 3.7), GREY, 1.5, '6 5')
    s.text(p(7.3, 0)[0], p(0, 4.05)[1], t['of'], at='middle', size=15)
    s.line(*p(5, 4), *p(5.6, 2.8), INK, 2, '4 4')
    a, b, c = p(5.6 - .22, 2.8 - .11), p(5.6 - .33, 2.8 + .11), p(5.6 - .11, 2.8 + .22)
    s.curve([a, b, c], INK, 1.5)
    s.arrow(*p(0, 0), *p(5, 4), ORANGE, 4)
    s.arrow(*p(0, 0), *p(2, 1), BLUE, 5)
    s.dot(*p(5.6, 2.8), INK, 5)
    s.text(p(2, 0)[0] - 6, p(0, .62)[1], f'{t["x"]} = (2{t["sep"]}1)', at='start', bold=True)
    s.text(p(4.8, 0)[0], p(0, 4.2)[1], f'{t["ax"]} = (5{t["sep"]}4)', at='end', bold=True)
    s.text(p(5.6, 0)[0] + 4, p(0, 2.35)[1], f'{t["foot"]} = ({num(5.6)}{t["sep"]}{num(2.8)})', at='start', bold=True)
    return s


def speeds(t, num):
    s = Sheet(700, 350)
    x0, y0, u, v = 80, 290, 21, 230
    for q in (0, .5, 1):
        s.line(x0, y0 - v * q, x0 + 25 * u, y0 - v * q, '#e6e6e6' if q else GREY, 1.3)
        s.text(x0 - 10, y0 - v * q + 5, f'{round(100 * q)} %', GREY, at='end', size=14)
    s.line(x0, y0, x0, y0 - v - 8, GREY, 1.3)
    s.text(20, 28, t['share'], at='start')
    for k in range(5, 26, 5):
        s.line(x0 + u * k, y0, x0 + u * k, y0 + 5, GREY, 1.3)
        s.text(x0 + u * k, y0 + 22, num(k), GREY, size=14)
    s.text(x0 + 25 * u, y0 + 46, t['number'], at='end')
    for (small, large), word, colour, at in zip(((.99, 1.01), (4, 5), (1, 3)), t['speeds'], (GREY, BLUE, ORANGE), ((13, -22), (6, -4), (3, -3)), strict=True):
        pts = [(x0 + u * k, y0 - v * left(small, large, k)) for k in range(26)]
        s.curve(pts, colour, 1.8)
        for x, y in pts:
            s.dot(x, y, colour, 3.5)
        k = at[0]
        s.text(pts[k][0] + (0 if k == 13 else 12), pts[k][1] + at[1], word, at='middle' if k == 13 else 'start', bold=True)
    return s


def failures(t, num):
    s = Sheet(700, 310)
    for i in range(3):
        x0, y0, r = 118 + 232 * i, 130, 88
        s.line(x0 - 104, y0, x0 + 104, y0, '#d8d8d8', 1.2)
        s.line(x0, y0 - 104, x0, y0 + 104, '#d8d8d8', 1.2)
        if i == 0:
            s.line(x0 - 84, y0 + 84, x0 + 84, y0 - 84, GREY, 2, '7 5')
            s.arrow(x0, y0, x0 + 62, y0 + 62, ORANGE, 4)
            s.text(x0 - 102, y0 - 112, t['strongest'], at='start', size=14)
            s.text(x0 + 66, y0 + 80, f'(1{t["sep"]}−1)', size=15)
        else:
            path = slips(SWAP if i == 1 else TURN, (1, 0), 1 if i == 1 else 3)
            for k, (a, b) in enumerate(path):
                s.arrow(x0, y0, x0 + r * a, y0 - r * b, BLUE if k == 0 else ORANGE, 4)
        if i == 1:
            s.arc(x0, y0, 74, 16, 68, INK, 1.8)
            s.arrow(x0 + 33, y0 - 66, x0 + 23, y0 - 70, INK, 1.8, head=11)
            s.arc(x0, y0, 44, 22, 74, INK, 1.8)
            s.arrow(x0 + 40, y0 - 21, x0 + 43, y0 - 11, INK, 1.8, head=11)
        if i == 2:
            for q in range(4):
                s.arc(x0, y0, 58, 90 * q + 14, 90 * q + 72, INK, 1.8)
            for dx, dy, ex, ey in ((22, -54, 14, -57), (-54, -22, -57, -14), (-22, 54, -14, 57), (54, 22, 57, 14)):
                s.arrow(x0 + dx, y0 + dy, x0 + ex, y0 + ey, INK, 1.8, head=9)
        s.text(x0, 264, t['fails'][i], bold=True)
        s.text(x0, 288, t['notes'][i])
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = crate, fan, race, foot, speeds, failures, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
