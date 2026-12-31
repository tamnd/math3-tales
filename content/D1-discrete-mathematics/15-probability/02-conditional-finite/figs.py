"""The six pictures of D1 15.2, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEFORE_DRY, BEFORE_RAIN, BOOK, FALLEN, PLACES, RAIN, after_fall

TEXT = {
    'en': dict(rain='rain', dry='dry', fallen='needle had fallen', ten='each square: 10 mornings', all='1000 mornings', left='what is left: 0.27', gone='crossed out: 0.73', whole='the new whole: 1',
               third='1/3', two='2/3', q1='mornings with rain', q2='mornings after a fall', a1='90 of 100', a2='90 of 270', start='all', fell='fallen', up='stayed up',
               before='before the news', after='after the needle has fallen', places=['desert', 'our city', 'by the sea'],
               road=[('New fact', 'cross out what cannot be'), ('What is left', 'divide by its own total'), ('Two questions', 'the plate and the letters'),
                     ('A road', 'multiply at each fork'), ('All the roads', 'add the ends'), ('Bayes', 'one end of those that agree')],
               titles=['A hundred squares: ten with rain, nine of them framed, and ninety dry ones, eighteen of them framed', 'A bar of weight 1 with a part of 0.27, and the same part stretched to the whole length',
                       'Two groups of squares: nine of ten, and nine of twenty-seven', 'A tree with two forks and four ends: 0.09, 0.01, 0.18 and 0.72',
                       'Three pairs of bars: 0.01 and 0.04, 0.1 and 0.33, 0.5 and 0.82', 'Six boxes with arrows: new fact, what is left, two questions, a road, all the roads, Bayes']),
    'vi': dict(rain='mưa', dry='tạnh', fallen='kim đã tụt', ten='mỗi ô: 10 buổi sáng', all='1000 buổi sáng', left='phần còn lại: 0,27', gone='bị gạch: 0,73', whole='toàn thể mới: 1',
               third='1/3', two='2/3', q1='các buổi sáng mưa', q2='các buổi sau khi kim tụt', a1='90 trên 100', a2='90 trên 270', start='tất cả', fell='tụt', up='vẫn cao',
               before='khi chưa có tin', after='sau khi kim đã tụt', places=['sa mạc', 'thành phố', 'bờ biển'],
               road=[('Tin mới', 'gạch điều không khớp'), ('Phần còn lại', 'chia cho tổng của nó'), ('Hai câu hỏi', 'tấm biển và những lá thư'),
                     ('Một con đường', 'nhân ở mỗi ngã rẽ'), ('Mọi con đường', 'cộng các điểm cuối'), ('Bayes', 'một điểm trên các điểm khớp')],
               titles=['Một trăm ô: mười ô mưa có chín ô đóng khung, và chín mươi ô tạnh có mười tám ô đóng khung', 'Một thanh nặng 1 có phần 0,27, và chính phần ấy được kéo giãn ra hết chiều dài',
                       'Hai nhóm ô: chín trên mười, và chín trên hai mươi bảy', 'Con đường có hai ngã rẽ và bốn điểm cuối: 0,09, 0,01, 0,18 và 0,72',
                       'Ba cặp thanh: 0,01 và 0,04, 0,1 và 0,33, 0,5 và 0,82', 'Sáu ô nối bằng mũi tên: tin mới, phần còn lại, hai câu hỏi, một con đường, mọi con đường, Bayes']),
}
WET, DRY = (BLUE, .6), (SAND, 1)


def square(s, x, y, kind, frame, a=28):
    s.rect(x, y, a, a, kind[0], GREY, .8, r=3, opacity=kind[1])
    if frame:
        s.rect(x + 1.5, y + 1.5, a - 3, a - 3, 'none', ORANGE, 3.5, r=3)


def hundred(t, num):
    s = Sheet(700, 350)
    for k in range(100):
        row, col = divmod(k, 10)
        square(s, 60 + col * 32, 16 + row * 32, WET if row == 0 else DRY, col < (BOOK['rain', 'fallen'] // 10 if row == 0 else BOOK['dry', 'fallen'] // 90))
    for y, kind, frame, words in ((60, WET, False, t['rain']), (110, DRY, False, t['dry']), (160, (SAND, 0), True, t['fallen'])):
        square(s, 440, y, kind, frame)
        s.text(482, y + 20, words, at='start')
    s.text(440, 236, t['ten'], at='start', size=15)
    s.text(440, 262, f"{t['fallen']}: 9 + 18 = 27", at='start', size=15)
    return s


def stretch(t, num):
    s = Sheet(700, 270)
    x, w = 40, 620
    a, b = BOOK['rain', 'fallen'] / 1000 * w, FALLEN / 1000 * w
    s.rect(x, 50, a, 50, BLUE, INK, 1.2, opacity=.6)
    s.rect(x + a, 50, b - a, 50, SAND, INK, 1.2)
    s.rect(x + b, 50, w - b, 50, PALE, GREY, 1.2)
    for k in range(18):
        s.line(x + b + 8 + k * 25, 96, x + b + 28 + k * 25, 54, GREY, 1)
    s.text(x + b / 2, 34, t['left'], at='middle', bold=True)
    s.text(x + (b + w) / 2, 34, t['gone'])
    s.text(x + a / 2, 81, num(.09), size=15)
    s.text(x + (a + b) / 2, 81, num(.18), size=15)
    s.line(x, 104, x, 172, ORANGE, 2, '6 5')
    s.line(x + b, 104, x + w, 172, ORANGE, 2, '6 5')
    s.line(x + a, 104, x + w / 3, 172, ORANGE, 2, '6 5')
    s.rect(x, 176, w / 3, 50, BLUE, INK, 1.2, opacity=.6)
    s.rect(x + w / 3, 176, w * 2 / 3, 50, SAND, INK, 1.2)
    s.text(x + w / 6, 207, f"{t['rain']}: {t['third']}", bold=True)
    s.text(x + w * 2 / 3, 207, f"{t['dry']}: {t['two']}", bold=True)
    s.text(x + w / 2, 252, t['whole'])
    return s


def crowds(t, num):
    s = Sheet(700, 210)
    for k in range(10):
        square(s, 60 + k % 5 * 36, 70 + k // 5 * 36, WET, k < 9, 32)
    for k in range(27):
        square(s, 330 + k % 9 * 36, 52 + k // 9 * 36, WET if k < 9 else DRY, True, 32)
    s.text(148, 30, t['q1'], bold=True)
    s.text(490, 30, t['q2'], bold=True)
    s.text(148, 192, f"{t['a1']} = {num(.9)}")
    s.text(490, 192, f"{t['a2']} = 1/3")
    return s


def tree(t, num):
    s = Sheet(700, 330)
    rain, wet, dry = float(RAIN), float(BEFORE_RAIN), float(BEFORE_DRY)
    def branch(x1, y1, x2, y2, part, label, up):
        s.line(x1, y1, x2, y2, INK, 2)
        s.text((x1 + x2) / 2, (y1 + y2) / 2 + (-12 if up else 24), label, size=15)
    branch(92, 165, 236, 85, rain, num(rain), True)
    branch(92, 165, 236, 245, 1 - rain, num(1 - rain), False)
    for y0, first, part, colour in ((85, rain, wet, BLUE), (245, 1 - rain, dry, GREY)):
        branch(336, y0, 450, y0 - 45, part, num(part), True)
        branch(336, y0, 450, y0 + 45, 1 - part, num(1 - part), False)
        for y, p, words, fallen in ((y0 - 45, part, t['fell'], True), (y0 + 45, 1 - part, t['up'], False)):
            s.rect(452, y - 21, 98, 42, ORANGE if fallen else SAND, INK, 1.2, r=6, opacity=.35 if fallen else 1)
            s.text(501, y + 5, words)
            s.text(564, y + 5, f'{num(first * p)}', at='start', bold=fallen)
    s.rect(14, 144, 78, 42, SAND, INK, 1.2, r=6)
    s.text(53, 170, t['start'])
    for y, words, (colour, opacity) in ((85, t['rain'], WET), (245, t['dry'], DRY)):
        s.rect(238, y - 21, 98, 42, colour, INK, 1.2, r=6, opacity=opacity)
        s.text(287, y + 5, words, bold=True)
    s.path('M612 40H640V200H612', stroke=ORANGE, width=2.5)
    s.text(650, 125, num(.27), at='start', bold=True)
    return s


def places(t, num):
    s = Sheet(700, 290)
    x, w = 130, 500
    for k, (name, p) in enumerate(zip(t['places'], PLACES.values(), strict=True)):
        y = 52 + k * 76
        after = float(after_fall(p))
        s.text(x - 14, y + 30, name, at='end', bold=True)
        s.bar(x, y, float(p) * w, 20, GREY)
        s.bar(x, y + 24, after * w, 20, BLUE)
        s.text(x + max(float(p) * w, 3) + 8, y + 16, num(float(p)), at='start', size=15)
        s.text(x + after * w + 8, y + 40, num(round(after, 2)), at='start', size=15)
    s.line(x, 44, x, 256, INK, 1.5)
    s.rect(x, 14, 18, 14, GREY)
    s.text(x + 26, 27, t['before'], at='start', size=15)
    s.rect(x + 220, 14, 18, 14, BLUE)
    s.text(x + 246, 27, t['after'], at='start', size=15)
    s.line(x + w, 44, x + w, 256, PALE, 1.5)
    s.text(x, 278, '0', size=14)
    s.text(x + w, 278, '1', size=14)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((hundred, stretch, crowds, tree, places, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
