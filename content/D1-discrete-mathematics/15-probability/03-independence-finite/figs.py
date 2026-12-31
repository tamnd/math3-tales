"""The six pictures of D1 15.3, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LINE, MONDAY, SPARE, THURSDAY, WEEKS

TEXT = {
    'en': dict(monday='Monday', thursday='Thursday', west='west', other='other wind', friday='west wind on Friday', heads='H', tails='T', after='after five heads: 2 rows of 64', sixth='sixth throw', half='weight 1/2 each',
               red='red is heads', blue='blue is heads', same='both the same', pair='any two: 1/4 = 1/2 · 1/2', three='all three: 1/4, and not 1/8', yes='yes', no='no',
               words=['sun', 'cloud', 'fog', 'rain'], before='before the news', news='after the news "sun"', zero='rain: 0', one='one machine in each station', two='two machines in each station', house='hill', sea='sea', line='line works:',
               road=[('Independent', 'news without effect'), ('Test', 'multiply the two chances'), ('Never together', 'that is not independent'),
                     ('The coin', 'has no memory'), ('Three facts', 'to test pairs is not enough'), ('A long line', 'multiply, unless one storm')],
               titles=['Two rectangles of 120 weeks: on the left one quarter of both columns is blue, on the right two thirds of the first and one fourteenth of the second', 'Two bars: before the news rain has 0.1, after the news that there is sun rain has nothing', 'Two rows of six letters: five heads and a head, five heads and a tail',
                       'A table of four cases and three facts, with a mark for each yes', 'Four boxes in a row with one machine each, and four boxes with two machines each', 'Six boxes with arrows: independent, test, never together, the coin, three facts, a long line']),
    'vi': dict(monday='Thứ Hai', thursday='Thứ Năm', west='gió tây', other='gió khác', friday='thứ Sáu có gió tây', heads='N', tails='S', after='sau năm mặt ngửa: 2 trong 64 dãy', sixth='lần thứ sáu', half='mỗi dãy nặng 1/2',
               red='đỏ ngửa', blue='xanh ngửa', same='cùng mặt', pair='hai điều bất kỳ: 1/4 = 1/2 · 1/2', three='cả ba điều: 1/4, khác 1/8', yes='có', no='không',
               words=['nắng', 'mây', 'sương', 'mưa'], before='khi chưa có tin', news='sau tin "nắng"', zero='mưa: 0', one='mỗi trạm một máy', two='mỗi trạm hai máy', house='đồi', sea='biển', line='cả đường dây chạy:',
               road=[('Độc lập', 'tin không gây ảnh hưởng'), ('Cách thử', 'nhân hai xác suất'), ('Chẳng gặp nhau', 'thì không độc lập'),
                     ('Đồng xu', 'không có trí nhớ'), ('Ba điều', 'thử từng cặp chưa đủ'), ('Đường dây dài', 'nhân, trừ khi có bão')],
               titles=['Hai hình chữ nhật 120 tuần: bên trái, một phần tư của cả hai cột màu xanh, bên phải là hai phần ba của cột đầu và một phần mười bốn của cột sau', 'Hai thanh: khi chưa có tin mưa có 0,1, sau tin nắng thì mưa không còn gì', 'Hai dãy sáu chữ: năm ngửa rồi ngửa, năm ngửa rồi sấp',
                       'Bảng bốn trường hợp và ba điều, có dấu ở mỗi ô "có"', 'Bốn ô nối tiếp nhau mỗi ô một máy, và bốn ô mỗi ô hai máy', 'Sáu ô nối bằng mũi tên: độc lập, cách thử, chẳng gặp nhau, đồng xu, ba điều, đường dây dài']),
}


def weeks(t, num):
    s = Sheet(700, 330)
    w, h = 270, 200
    for x, day, book in ((45, t['monday'], MONDAY), (385, t['thursday'], THURSDAY)):
        a = book['first'] / WEEKS * w
        up, down = book['both'] / book['first'] * h, (book['friday'] - book['both']) / (WEEKS - book['first']) * h
        s.rect(x, 60, w, h, SAND, INK, 1.2)
        s.rect(x, 60 + h - up, a, up, BLUE, INK, 1.2, opacity=.6)
        s.rect(x + a, 60 + h - down, w - a, down, BLUE, INK, 1.2, opacity=.6)
        s.line(x + a, 60, x + a, 60 + h, INK, 2)
        s.text(x + w / 2, 24, day, bold=True)
        s.text(x + a / 2, 50, t['west'], size=15)
        s.text(x + (a + w) / 2, 50, t['other'], size=15)
        s.text(x + a / 2, 60 + h - up / 2 + 5, f"{book['both']} / {book['first']}", size=15)
        n, m = book['friday'] - book['both'], WEEKS - book['first']
        s.text(x + (a + w) / 2, 60 + h - (down / 2 - 5 if down > 24 else down + 8), f'{n} / {m}', size=15)
    s.rect(245, 290, 18, 18, BLUE, INK, 1, opacity=.6)
    s.text(272, 305, t['friday'], at='start', size=15)
    return s


def exclusive(t, num):
    s = Sheet(700, 230)
    x = 40
    s.text(40, 30, t['before'], at='start', bold=True)
    for name, p, (colour, opacity) in zip(t['words'], (.4, .3, .2, .1), ((ORANGE, .3), (GREY, .25), (BLUE, .22), (BLUE, .65)), strict=True):
        s.rect(x, 44, 600 * p, 50, colour, INK, 1.2, opacity=opacity)
        s.text(x + 300 * p, 66, name, bold=True, size=15)
        s.text(x + 300 * p, 85, num(p), size=14)
        x += 600 * p
    s.line(40, 98, 40, 156, ORANGE, 2, '6 5')
    s.line(280, 98, 640, 156, ORANGE, 2, '6 5')
    s.rect(40, 160, 600, 50, ORANGE, INK, 1.2, opacity=.3)
    s.text(340, 191, f"{t['words'][0]}: 1", bold=True)
    s.text(54, 148, t['news'], at='start', bold=True)
    s.text(650, 130, t['zero'], at='end', bold=True)
    return s


def rows(t, num):
    s = Sheet(700, 210)
    s.text(40, 28, t['after'], at='start', bold=True)
    s.text(364, 58, t['sixth'], size=15)
    for y, last in ((72, t['heads']), (136, t['tails'])):
        for k in range(6):
            s.cell(40 + k * 60, y, 48, 46, t['heads'] if k < 5 else last, SAND if k < 5 else (BLUE if last == t['heads'] else ORANGE), 1 if k < 5 else .35, bold=k == 5)
        s.text(420, y + 29, '1/2', at='start', bold=True)
    s.path('M462 78H478V176H462', stroke=GREY, width=2)
    s.text(490, 132, t['half'], at='start', size=15)
    return s


def facts(t, num):
    s = Sheet(700, 290)
    for k, name in enumerate((t['red'], t['blue'], t['same'])):
        s.text(300 + k * 150, 28, name, bold=True)
    for i, (r, b) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
        y = 44 + i * 46
        for x, side, colour in ((60, r, ORANGE), (120, b, BLUE)):
            s.dot(x, y + 20, colour, 17)
            s.dot(x, y + 20, '#ffffff', 13)
            s.text(x, y + 26, t['heads'] if side else t['tails'], bold=True)
        for k, yes in enumerate((r, b, r == b)):
            s.cell(230 + k * 150, y, 140, 40, t['yes'] if yes else t['no'], BLUE if yes else SAND, .35 if yes else 1, bold=bool(yes))
    s.text(40, 262, t['pair'], at='start')
    s.text(660, 262, t['three'], at='end', bold=True)
    return s


def line(t, num):
    s = Sheet(700, 320)
    for y, words, machines, result in ((30, t['one'], 1, LINE), (180, t['two'], 2, SPARE)):
        s.text(30, y, words, at='start', bold=True)
        s.text(670, y, f"{t['line']} {num(float(result), 3)}", at='end')
        s.text(42, y + 65, t['house'], size=15)
        s.text(662, y + 65, t['sea'], size=15)
        s.line(66, y + 60, 636, y + 60, INK, 2.5)
        for k in range(4):
            x = 100 + k * 136
            s.rect(x, y + 18, 92, 84, '#ffffff', INK, 2, r=8)
            for m in range(machines):
                top = y + (44 if machines == 1 else 26 + m * 36)
                s.rect(x + 14, top, 64, 32, BLUE, None, r=5, opacity=.3)
                s.text(x + 46, top + 22, num(.95), size=15)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((weeks, exclusive, rows, facts, line, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
