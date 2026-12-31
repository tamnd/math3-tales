"""The six pictures of N1 13.3. The openings, the runs and the slopes come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FIXED, KEEPER, WILD, cube, level

WATER, STONE = '#9cc4e4', '#b9ae97'
TEXT = {
    'en': dict(
        early='just opened', late='one hour later', open='x = 0.8 m', deep=['0.8 m deep', '0.61 m deep'], gate='gate', opening='opening x (m)', depth='depth (m)', out='next number', diagonal='depth = opening', same='the same number', fixed='fixed point, about 0.68',
        rule='1/(1 + x²)', other='1 − x³', start='start', keeper="the keeper's rule", oliver="Oliver's rule", before='before', after='after', times=['slope −0.64: 0.64 times as long', 'slope −1.40: 1.40 times as long'],
        road=[('One equation', 'a number that stays'), ('x = 1/(1 + x²)', 'slope −0.64'), ('x = 1 − x³', 'slope −1.40'), ('It draws together', 'and settles at 0.68'), ('It pushes apart', 'and the gate bangs'), ('The last move', 'tells what is missing')],
        titles=['Two views of a square opening in a wall. Both times it is 0.8 metres wide. First the water is 0.8 metres deep, an hour later 0.61 metres',
                'A falling curve from 1 to one half and the rising diagonal. They cross once, near 0.68',
                'The same curve and diagonal. A square spiral starts at 0.5 and winds inwards to the crossing point',
                'The curve of 1 minus x cubed and the diagonal. A square spiral starts at 0.5 and winds outwards to the corners',
                'Two pairs of bars. The first rule makes a short bar shorter, the second makes it longer',
                'One box splits into two rows of boxes. The upper row settles, the lower one flies apart']),
    'vi': dict(
        early='vừa mở', late='một giờ sau', open='x = 0,8 m', deep=['sâu 0,8 m', 'sâu 0,61 m'], gate='cánh cống', opening='độ mở x (m)', depth='độ sâu (m)', out='số tiếp theo', diagonal='độ sâu = độ mở', same='đúng số cũ', fixed='điểm bất động, khoảng 0,68',
        rule='1/(1 + x²)', other='1 − x³', start='xuất phát', keeper='quy tắc của bác giữ cống', oliver='quy tắc của Oliver', before='trước', after='sau', times=['độ dốc −0,64: dài gấp 0,64 lần', 'độ dốc −1,40: dài gấp 1,40 lần'],
        road=[('Một phương trình', 'con số đứng yên'), ('x = 1/(1 + x²)', 'độ dốc −0,64'), ('x = 1 − x³', 'độ dốc −1,40'), ('Kéo lại gần', 'và dừng ở 0,68'), ('Đẩy ra xa', 'và cống đập rầm rầm'), ('Cú nhảy cuối', 'cho biết còn thiếu bao nhiêu')],
        titles=['Hai lần nhìn một cửa mở trên tường, lần nào cũng rộng 0,8 mét. Lúc đầu nước sâu 0,8 mét, một giờ sau sâu 0,61 mét',
                'Một đường cong đi xuống từ 1 đến một phần hai và đường chéo đi lên. Hai đường cắt nhau một lần, gần 0,68',
                'Vẫn đường cong và đường chéo ấy. Một đường xoắn ốc vuông góc xuất phát từ 0,5 và cuộn vào giao điểm',
                'Đường cong 1 trừ x mũ ba và đường chéo. Một đường xoắn ốc vuông góc xuất phát từ 0,5 và cuộn ra các góc',
                'Hai cặp thanh. Quy tắc thứ nhất làm thanh ngắn đi, quy tắc thứ hai làm thanh dài ra',
                'Một ô tách thành hai hàng. Hàng trên dừng lại, hàng dưới văng ra']),
}


def gate(t, num):
    s = Sheet(700, 310)
    for x0, name, h, words in ((50, t['early'], .8, t['deep'][0]), (390, t['late'], .61, t['deep'][1])):
        u, floor = 190, 262
        s.text(x0 + 130, 28, name, bold=True)
        s.rect(x0, 46, 260, 216, STONE, INK, 1.5)
        s.rect(x0 + 40, floor - u, u * .8, u, '#fff', INK, 1.5)
        s.rect(x0 + 40, floor - u * h, u * .8, u * h, WATER)
        s.line(x0 + 40, floor - u * h, x0 + 40 + u * .8, floor - u * h, BLUE, 2.5)
        s.rect(x0 + 40 + u * .8, floor - u, 58, u, '#6f7b80', INK, 1.5)
        s.arrow(x0 + 60, floor - 2, x0 + 60, floor - u * h + 2, INK, 1.6)
        s.arrow(x0 + 60, floor - u * h + 2, x0 + 60, floor - 2, INK, 1.6)
        s.text(x0 + 70, floor - 50, words, at='start', bold=True)
        s.arrow(x0 + 42, 282, x0 + 38 + u * .8, 282, ORANGE, 1.8)
        s.arrow(x0 + 38 + u * .8, 282, x0 + 42, 282, ORANGE, 1.8)
        s.text(x0 + 40 + u * .4, 302, t['open'], ORANGE, bold=True)
    s.text(334 + 16, 150, t['gate'], '#555', size=14)
    s.line(334, 160, 276, 176, GREY, 1.2)
    return s


def square(t, num, rule, name, diagonal, height=430):
    """The unit square with its diagonal and one curve."""
    s = Sheet(700, height)
    x0, y0, u = 180, height - 62, 340

    def at(x, y):
        return x0 + u * float(x), y0 - u * float(y)
    s.rect(x0, y0 - u, u, u, SAND)
    for k in range(6):
        v = k / 5
        s.line(*at(v, 0), *at(v, 1), PALE, 1)
        s.line(*at(0, v), *at(1, v), PALE, 1)
        s.text(at(v, 0)[0], y0 + 20, num(v, 0 if k in (0, 5) else 1), '#666', size=14)
        s.text(x0 - 10, at(0, v)[1] + 5, num(v, 0 if k in (0, 5) else 1), '#666', at='end', size=14)
    s.line(*at(0, 0), *at(1, 1), GREY, 2, '8 6')
    s.curve([at(k / 60, rule(k / 60)) for k in range(61)], BLUE, 3.5)
    s.text(at(1, 0)[0] + 10, at(0, rule(1))[1] + 5, name, BLUE, at='start', bold=True)
    s.text(at(1, 0)[0] + 10, at(0, 1)[1] + 8, diagonal, '#555', at='start', size=14)
    s.text(x0 + u / 2, y0 + 44, t['opening'], size=15)
    return s, at


def cross(t, num):
    s, at = square(t, num, level, t['rule'], t['diagonal'])
    s.text(20, 24, t['depth'], at='start', size=15)
    x, y = at(FIXED, FIXED)
    s.line(x, y, x, at(0, 0)[1], INK, 1.2, '4 4')
    s.line(x, y, at(0, 0)[0], y, INK, 1.2, '4 4')
    s.dot(x, y, ORANGE, 7)
    s.line(x + 2, y + 8, x - 20, y + 80, INK, 1.2)
    s.rect(x - 190, y + 82, 180, 26, SAND)
    s.text(x - 20, y + 100, t['fixed'], at='end', bold=True, size=15)
    return s


def web(s, at, runs, t):
    """Up or down to the curve, across to the diagonal."""
    path = [at(runs[0], 0)]
    for a, b in zip(runs, runs[1:], strict=False):
        path += [at(a, b), at(b, b)]
    s.curve(path, ORANGE, 2.2)
    for (x1, y1), (x2, y2) in zip(path, path[1:], strict=False):
        if abs(x2 - x1) + abs(y2 - y1) > 40:
            s.arrow(x1, y1, (x1 + x2) / 2, (y1 + y2) / 2, ORANGE, 2.2)
    s.dot(*path[0], ORANGE, 6)
    s.text(path[0][0] - 10, path[0][1] - 10, t['start'], ORANGE, at='end', bold=True, size=15)


def inwards(t, num):
    s, at = square(t, num, level, t['rule'], t['same'])
    s.text(20, 24, t['out'], at='start', size=15)
    web(s, at, KEEPER[:7], t)
    s.dot(*at(FIXED, FIXED), INK, 4)
    return s


def outwards(t, num):
    s, at = square(t, num, cube, t['other'], t['same'])
    s.text(20, 24, t['out'], at='start', size=15)
    web(s, at, WILD[:6], t)
    s.dot(*at(FIXED, FIXED), INK, 5)
    return s


def pieces(t, num):
    s = Sheet(700, 246)
    for x0, name, k in ((20, t['keeper'], .635), (370, t['oliver'], 1.397)):
        c = x0 + 180
        w = 130
        s.text(c - 20, 28, name, bold=True)
        s.text(x0, 82, t['before'], at='start', size=15)
        s.rect(c - w / 2, 64, w, 26, BLUE, opacity=.45)
        s.text(x0, 192, t['after'], at='start', size=15)
        s.rect(c - w * k / 2, 174, w * k, 26, ORANGE, opacity=.5)
        for e in (-1, 1):
            s.arrow(c + e * w / 2, 96, c - e * w * k / 2, 168, GREY, 1.6)
        s.dot(c, 77, INK, 4)
        s.dot(c, 187, INK, 4)
        s.text(c - 20, 226, t['times'][0 if k < 1 else 1], size=15, bold=True)
    s.line(350, 20, 350, 230, PALE, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 270)
    spots = ((8, 100, 156), (196, 32, 146), (196, 168, 146), (374, 32, 150), (374, 168, 150), (554, 32, 138))
    for i, ((title, line), (x, y, w)) in enumerate(zip(t['road'], spots, strict=False)):
        s.rect(x, y, w, 68, SAND if i == 0 else '#fff', INK if i != 4 else ORANGE, 1.5 if i != 4 else 2.2, r=9)
        s.text(x + w / 2, y + 29, title, bold=True, size=15)
        if len(line) > 20:
            cut = line.rfind(' ', 0, 18)
            s.text(x + w / 2, y + 47, line[:cut], size=14)
            s.text(x + w / 2, y + 62, line[cut + 1:], size=14)
        else:
            s.text(x + w / 2, y + 51, line, size=14)
    s.arrow(166, 122, 192, 82, INK, 2)
    s.arrow(166, 146, 192, 186, INK, 2)
    s.arrow(344, 66, 370, 66, INK, 2)
    s.arrow(344, 202, 370, 202, INK, 2)
    s.arrow(526, 66, 550, 66, INK, 2)
    return s


PICTURES = [gate, cross, inwards, outwards, pieces, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
