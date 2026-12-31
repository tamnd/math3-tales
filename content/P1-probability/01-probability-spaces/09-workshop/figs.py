"""The five pictures of the workshop of P1 1. The first stands where the play is in the web book."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import JUG, pours

STEEL, WATER, GOLD, PAPER, RED = '#c9d1da', '#8fb8d8', '#e3bd62', '#fbf5e4', '#b8442f'
TEXT = {
    'en': dict(sure='How sure are you?', tin=['wrong', 'guesses'], first='first', helper='helper', left='left', right='right', pour=['halved', 'pour 1', 'pour 2'], cm='cm',
               across='lies across a line', free='lies free', keys='Add, key by key', ribbon='Measure the length', tray='Measure the area', box=['Some sets on the', 'round corridor'], ways=['a list', 'a ribbon', 'a tray', 'no number'],
               eyes='It is an even one.', titles=['A table with two coins, a die, a needle, a roll of paper, a tin and six slips, and a scale from 0 to 1 with a question mark',
                       'Four glasses three times. First the first glass and the helper stand equally high, then the first pour stands in the left glass, then the second in the right one', 'Two needles on paper with lines as far apart as the needle is long',
                       'Keys with weights, a ribbon, a square tray with a plate, and an empty box', 'A die under a tin that stands upside down, and a man who has looked under its edge']),
    'vi': dict(sure='Bạn chắc đến đâu?', tin=['đoán', 'sai'], first='thứ nhất', helper='cốc phụ', left='trái', right='phải', pour=['chia đôi', 'lần rót 1', 'lần rót 2'], cm='cm',
               across='vắt qua đường kẻ', free='không chạm', keys='Cộng từng chìa', ribbon='Đo độ dài', tray='Đo diện tích', box=['Vài tập hợp trên', 'hành lang tròn'], ways=['danh sách', 'dải ruy băng', 'khay trà', 'không có số'],
               eyes='Là số chẵn.', titles=['Chiếc bàn có hai đồng xu, con xúc xắc, cây kim, cuộn giấy, hộp thiếc và sáu mẩu giấy, bên dưới là thước từ 0 đến 1 có dấu hỏi',
                       'Bốn cái cốc vẽ ba lần. Trước hết cốc thứ nhất và cốc phụ cao bằng nhau, rồi lần rót thứ nhất nằm trong cốc trái, rồi lần thứ hai nằm trong cốc phải', 'Hai cây kim trên giấy kẻ, khoảng cách giữa hai đường bằng chiều dài cây kim',
                       'Những chìa khóa có phần nặng, dải ruy băng, khay vuông có cái đĩa, và một cái ô trống', 'Con xúc xắc dưới cái hộp thiếc úp ngược, và người đã nhìn vào dưới mép hộp']),
}


def tin(s, x, y, w, h, words, upside=False):
    """A tin whose upper left corner is (x, y)."""
    s.rect(x, y, w, h, STEEL, INK, 1.6, 4)
    s.ring(x + w / 2, y if not upside else y + h, w / 2, 9, INK, 1.6, dash=None)
    for k, word in enumerate(words):
        s.text(x + w / 2, y + h / 2 + 4 + 18 * k, word, INK, size=15)


def die(s, x, y, a, dots, words=None):
    s.rect(x, y, a, a, '#ffffff', INK, 1.6, 6)
    if words:
        s.text(x + a / 2, y + a / 2 + 9, words, INK, size=24, bold=True)
    for i, j in dots:
        s.dot(x + a * (.25 + .25 * i), y + a * (.25 + .25 * j), INK, a / 13)


def needle(s, x, y, size, turn, colour=INK):
    dx, dy = size / 2 * cos(radians(turn)), size / 2 * sin(radians(turn))
    s.line(x - dx, y - dy, x + dx, y + dy, colour, 3)
    s.dot(x - dx * .93, y - dy * .93, colour, 4)


def table(t, num):
    s = Sheet(700, 290)
    s.rect(20, 14, 660, 166, SAND, None, 0, 8)
    for x in (75, 128):
        s.ring(x, 70, 22, 22, INK, 2, dash=None)
        s.ring(x, 70, 16, 16, GREY, 1, dash=None)
    die(s, 175, 48, 44, ((0, 0), (2, 0), (1, 1), (0, 2), (2, 2)))
    needle(s, 290, 72, 70, -20)
    s.rect(375, 48, 90, 44, PAPER, INK, 1.5, 3)
    s.ring(375, 70, 9, 22, INK, 1.5, dash=None)
    s.ring(465, 70, 9, 22, INK, 1.5, dash=None)
    tin(s, 555, 50, 96, 112, t['tin'])
    for k in range(6):
        s.rect(44 + 82 * k, 118, 66, 44, PAPER, INK, 1.2, 2)
        s.text(77 + 82 * k, 147, str(k + 1), INK, size=20, bold=True)
    s.rect(100, 226, 500, 16, PALE, INK, 1.4, 3)
    for k, name in ((0, '0'), (1, num(.5)), (2, '1')):
        s.line(100 + 250 * k, 220, 100 + 250 * k, 248, INK, 1.6)
        s.text(100 + 250 * k, 270, name, INK, size=16)
    s.text(350, 212, t['sure'], INK, size=17, bold=True)
    return s


def glass(s, x, base, height, fill, k):
    w = 44
    if height:
        s.rect(x, base - k * height, w, k * height, fill, None, 0, 0)
    s.line(x, base - 13.4 * k, x, base, INK, 2)
    s.line(x + w, base - 13.4 * k, x + w, base, INK, 2)
    s.line(x, base, x + w, base, INK, 3)


def glasses(t, num):
    s, k, base = Sheet(700, 270), 11, 190
    (one, two), left, right, rest = pours(2)
    for block, (x0, levels) in enumerate(((14, (JUG / 2, JUG / 2, 0, 0)), (248, (JUG / 2, 0, one, 0)), (482, (rest, 0, left, right)))):
        s.text(x0 + 100, 24, t['pour'][block], INK, size=17, bold=True)
        for i, (level, name) in enumerate(zip(levels, (t['first'], t['helper'], t['left'], t['right']), strict=True)):
            x = x0 + 52 * i
            glass(s, x, base, float(level), (WATER, WATER, BLUE, ORANGE)[i], k)
            s.text(x + 22, base + (22 if i != 1 else 42), name, (INK, INK, BLUE, ORANGE)[i], size=14)
            if level:
                s.text(x + 22, base - k * float(level) - 7, f"{num(float(level))} {t['cm']}", INK, size=14)
    for x in (231, 465):
        s.line(x, 40, x, 240, GREY, 1)
    assert two == right
    return s


def lines(t, num):
    s, w = Sheet(700, 250), 76
    s.rect(30, 14, 640, 222, PAPER, GREY, 1.2, 4)
    for k in range(3):
        s.line(30, 48 + w * k, 670, 48 + w * k, INK, 1.6)
    s.arrow(80, 48 + w / 2, 80, 50, GREY, 1.6, head=8)
    s.arrow(80, 48 + w / 2, 80, 46 + w, GREY, 1.6, head=8)
    needle(s, 140, 48 + w / 2, w, 90, GREY)
    needle(s, 290, 48 + w + 14, w, 58, ORANGE)
    s.text(330, 48 + w + 36, t['across'], ORANGE, at='start', size=16)
    needle(s, 480, 48 + 42, w, -14, BLUE)
    s.text(530, 48 + 46, t['free'], BLUE, at='start', size=16)
    return s


def ways(t, num):
    s = Sheet(700, 260)
    for k, (name, below) in enumerate(zip(t['ways'], ([t['keys']], [t['ribbon']], [t['tray']], t['box']), strict=True)):
        x = 92 + 172 * k
        s.text(x, 28, name, INK, size=17, bold=True)
        for j, line in enumerate(below):
            s.text(x, 218 + 20 * j, line, INK, size=15)
    s.line(22, 66, 162, 66, INK, 3)
    for i in range(5):
        x, h = 36 + 28 * i, 84 / 2 ** i
        s.ring(x, 80, 6, 6, GOLD, 3, dash=None)
        s.line(x, 86, x, 104, GOLD, 3)
        s.rect(x - 9, 106, 18, max(h, 4), GREY, INK, 1, 2)
    s.rect(194, 110, 140, 22, PALE, INK, 1.4, 2)
    s.rect(222, 110, 42, 22, ORANGE, INK, 1, 0)
    s.text(194, 154, '0', INK, size=15)
    s.text(334, 154, '1', INK, size=15)
    s.rect(376, 60, 120, 120, SAND, INK, 1.6, 3)
    s.dot(436, 120, WATER, 36)
    s.ring(436, 120, 36, 36, INK, 1.6, dash=None)
    s.rect(568, 84, 80, 60, '#ffffff', RED, 2.4, 3)
    return s


def witness(t, num):
    s = Sheet(700, 270)
    s.line(30, 232, 670, 232, INK, 3)
    tin(s, 120, 86, 150, 142, (), upside=True)
    die(s, 166, 171, 58, (), '?')
    # The witness: a hat, a head, a coat, and an arrow to the tin.
    s.rect(436, 110, 60, 14, INK, None, 0, 3)
    s.rect(446, 78, 40, 34, INK, None, 0, 4)
    s.dot(466, 142, SAND, 21)
    s.ring(466, 142, 21, 21, INK, 1.6, dash=None)
    s.poly([(436, 230), (446, 166), (486, 166), (496, 230)], BLUE, INK, 1.4, .8)
    s.arrow(430, 150, 290, 210, GREY, 2, head=11)
    s.rect(520, 60, 160, 44, PAPER, INK, 1.3, 10)
    s.text(600, 88, t['eyes'], INK, size=16)
    s.line(500, 126, 530, 105, INK, 1.4)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, glasses, lines, ways, witness), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
