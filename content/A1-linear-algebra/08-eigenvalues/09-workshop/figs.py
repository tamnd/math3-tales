"""Pictures of the workshop of A1 chapter 8: the still of the play, a stocking, three pots of beans, the map of the chapter and three squares."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MACHINES, POTS, STOCKING, P, go, passes

TEXT = {
    'en': dict(goes='goes in', comes='comes out', stay='a line that stays', name='the rubber map', sep=', ', before='before the pull', after='pulled', length='{} cm', beans='beans', round='round',
               pots=['first pot, times 1.2', 'second pot, times 1', 'third pot, times 0.8'], half='half', hour='hour',
               squares=['square 1', 'square 2', 'square 3'], people='people in the squares 1, 2 and 3',
               road=[('8.1 Eigenvector', 'an arrow keeps its line'), ('8.2 Polynomial', 'find the numbers'), ('8.3 Eigenspace', 'all arrows of a number'),
                     ('8.4 Diagonalization', 'one multiplication each'), ('8.5 Multiplicities', 'the Jordan form helps'), ('8.6 Complex numbers', 'stretch and turn'),
                     ('8.7 Recurrences', 'month 100 in one step'), ('8.8 Power method', 'the strongest line wins')],
               ask='Are there enough independent eigenvectors?', cases=['yes', 'too few', 'none is real'], use='Use it again and again',
               titles=['A blue arrow goes into the rubber map and an orange one comes out', 'A circle with eight arrows on a stocking becomes long',
                       'Three rows of dots that grow, stay and die out', 'Eight boxes, one for each tale, and between them a question with three answers', 'Three squares in a ring and a table of six hours']),
    'vi': dict(goes='đi vào', comes='đi ra', stay='đường được giữ nguyên', name='bản đồ cao su', sep='; ', before='trước khi kéo', after='đang kéo', length='{} cm', beans='số hạt', round='lượt',
               pots=['chậu thứ nhất, nhân 1,2', 'chậu thứ hai, nhân 1', 'chậu thứ ba, nhân 0,8'], half='một nửa', hour='giờ',
               squares=['quảng trường 1', 'quảng trường 2', 'quảng trường 3'], people='số người ở quảng trường 1, 2 và 3',
               road=[('8.1 Vector riêng', 'mũi tên giữ đường thẳng'), ('8.2 Đa thức đặc trưng', 'tìm các trị riêng'), ('8.3 Không gian riêng', 'mọi vector riêng của một số'),
                     ('8.4 Chéo hóa', 'mỗi phương một phép nhân'), ('8.5 Các bội', 'cần đến dạng Jordan'), ('8.6 Trị riêng phức', 'kéo giãn và quay'),
                     ('8.7 Hệ thức truy hồi', 'đi thẳng đến tháng 100'), ('8.8 Phương pháp lũy thừa', 'đường mạnh nhất thắng')],
               ask='Có đủ vector riêng độc lập không?', cases=['đủ', 'thiếu', 'không có số thực'], use='Cho máy chạy nhiều lượt',
               titles=['Mũi tên xanh đi vào bản đồ cao su và mũi tên cam đi ra', 'Vòng tròn có tám mũi tên trên chiếc tất dài ra',
                       'Ba đường gồm các chấm: tăng lên, giữ nguyên và lụi dần', 'Tám ô, mỗi ô một mục, và ở giữa là một câu hỏi có ba câu trả lời', 'Ba quảng trường nối thành vòng và bảng của sáu giờ']),
}


def still(t, num):
    s = Sheet(700, 360)
    m, x0, y0, u = MACHINES['rubber'][0], 350, 180, 62

    def p(x, y):
        return x0 + u * x, y0 - u * y

    s.add('<clipPath id="frame"><rect x="4" y="4" width="692" height="352"/></clipPath><g clip-path="url(#frame)">')
    for i in range(-5, 6):
        for a, b in (((i, -5), (i, 5)), ((-5, i), (5, i))):
            s.line(*p(*go(m, a)), *p(*go(m, b)), '#e3dcc9', 1.3)
    s.line(*p(-3, -3), *p(3, 3), INK, 1.5, '6 5')
    s.add('</g>')
    v = 1, .5
    w = go(m, v)
    s.arrow(*p(0, 0), *p(*w), ORANGE, 6, head=16)
    s.arrow(*p(0, 0), *p(*v), BLUE, 4)
    for x, y, words, at in ((w[0] + .15, w[1] - .1, f'{t["comes"]}: ({num(2.5)}{t["sep"]}2)', 'start'), (v[0] + .1, v[1] - .35, f'{t["goes"]}: (1{t["sep"]}{num(.5)})', 'start')):
        s.text(*p(x, y), words, at=at, bold=True)
    s.text(16, 34, t['name'], at='start', bold=True)
    s.line(16, 58, 60, 58, INK, 1.5, '6 5')
    s.text(70, 63, t['stay'], at='start')
    return s


def stocking(t, num):
    s = Sheet(700, 330)
    for x0, m, half, high, word in ((160, ((1, 0), (0, 1)), 140, 76, 'before'), (500, STOCKING, 190, 61, 'after')):
        y0, r = 150, 62
        s.rect(x0 - half, y0 - high - 8, 2 * half, 2 * high + 16, SAND, GREY, 1.5, r=26)
        for i in range(1, 5):
            s.line(x0 - half + 6 + 3 * i, y0 - high + 14, x0 - half + 6 + 3 * i, y0 + high - 14, '#d9cfb8', 1.2)
        s.poly([(x0 + r * x, y0 - r * y) for x, y in (go(m, (cos(k * pi / 40), sin(k * pi / 40))) for k in range(80))], stroke=GREY, width=1.5)
        for k in range(8):
            v = cos(k * pi / 4), sin(k * pi / 4)
            x, y = go(m, v)
            stays = k % 2 == 0
            if word == 'after' and not stays:
                s.line(x0, y0, x0 + 58 * v[0], y0 - 58 * v[1], GREY, 1.5, '4 4')
            s.arrow(x0, y0, x0 + r * x, y0 - r * y, ORANGE if stays else BLUE, 3, head=10)
        s.text(x0, 268, t[word], bold=True)
        across, along = (8, 8) if word == 'before' else (6.4, 12)
        s.text(x0, 292, '→ ' + t['length'].format(num(along)) + '     ↑ ' + t['length'].format(num(across)))
    return s


def beans(t, num):
    s = Sheet(700, 350)
    x0, y0, u, v = 80, 290, 62, 3.1
    for j in range(0, 76, 25):
        s.line(x0, y0 - v * j, x0 + 6.3 * u, y0 - v * j, '#e6e6e6' if j else GREY, 1.3)
        s.text(x0 - 10, y0 - v * j + 5, num(j), GREY, at='end', size=14)
    s.line(x0, y0, x0, y0 - 242, GREY, 1.3)
    s.text(x0, 32, t['beans'])
    for k in range(7):
        s.text(x0 + u * k, y0 + 21, num(k), GREY, size=14)
    s.text(x0 + 6.3 * u, y0 + 44, t['round'], at='end')
    for pot, colour, words in zip(POTS, (ORANGE, GREY, BLUE), t['pots'], strict=True):
        pts = [(x0 + u * k, y0 - v * n) for k, n in enumerate(pot)]
        s.curve(pts, colour, 2)
        for x, y in pts:
            s.dot(x, y, colour, 5)
        s.text(pts[-1][0] + 14, pts[-1][1] + 5, words, at='start', bold=True, size=15)
    return s


def road(t, num):
    s = Sheet(700, 448)
    x, w, h = (12, 252, 492), 196, 64
    for i, (title, line) in enumerate(t['road']):
        left, top = x[i % 3], (14, 224, 370)[i // 3]
        s.rect(left, top, w, h, SAND, INK, r=9)
        s.text(left + w / 2, top + 27, title, bold=True, size=15)
        s.text(left + w / 2, top + 49, line, size=14)
    for k in range(2):
        s.arrow(x[k] + w + 4, 46, x[k + 1] - 4, 46, INK, 2)
    s.arrow(590, 82, 590, 110, INK, 2)
    s.rect(12, 114, 676, 46, '#fff', BLUE, 2, r=9)
    s.text(350, 143, t['ask'], bold=True)
    for left, word in zip(x, t['cases'], strict=True):
        s.arrow(left + w / 2, 164, left + w / 2, 220, INK, 2)
        s.text(left + w / 2 + 12, 196, word, at='start', size=15)
    s.arrow(110, 292, 110, 366, INK, 2)
    s.arrow(150, 292, 300, 366, INK, 2)
    s.text(250, 325, t['use'], at='start', size=15)
    return s


def squares(t, num):
    s = Sheet(700, 330)
    centre = [(170, 74), (268, 236), (78, 236)]
    for (x, y), name in zip(centre, t['squares'], strict=True):
        s.rect(x - 44, y - 34, 88, 68, SAND, INK, r=8)
        s.line(x, y + 24, x, y - 6, INK, 3)
        s.dot(x, y - 13, '#f2b632', 9)
        s.text(x, y - 44 if y < 100 else y + 54, name, bold=True, size=15)
    s.arrow(200, 114, 246, 196, ORANGE, 3)
    s.arrow(218, 236, 130, 236, ORANGE, 3)
    s.arrow(100, 196, 142, 114, ORANGE, 3)
    s.text(240, 146, t['half'], at='start', size=15)
    s.text(174, 224, t['half'], size=15)
    s.text(104, 146, t['half'], at='end', size=15)
    s.text(390, 34, t['people'], at='start', size=15)
    for i, row in enumerate(passes(P, (800, 0, 0), 5)):
        y = 50 + 43 * i
        s.text(446, y + 24, f'{t["hour"]} {i}', at='end')
        for j, n in enumerate(row):
            s.cell(460 + 74 * j, y, 68, 36, num(n), ORANGE, n / 1000 + .05)
    return s


def draw(lang, t, num):
    names = 'play-still', '01', '02', '03', '04'
    for name, picture, title in zip(names, (still, stocking, beans, road, squares), t['titles'], strict=True):
        picture(t, num).save(name, lang, title)


both(draw, TEXT)
