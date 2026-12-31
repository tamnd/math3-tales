"""The pictures of P1 2.6: three doors, the mornings of three hosts, 400 families and the shoes that fit. All numbers come from sums.py."""
from sheet import GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import boys, change, guilty, mornings

GOLD, LIGHT, SOFT = '#f0c02a', '#fbe3cc', '#b5b5b5'
TEXT = {
    'en': dict(
        door='door', mine='your finger', ask='keep or change?', empty='empty', behind='breakfast behind', o2='opens door 2', o3='opens door 3', left='door 3 is open and empty:', of='{} of {}', seen='egg seen, not counted',
        hosts=['Bodmur', 'new waiter', 'mean host'], wins='chance that changing wins', never='never',
        ways=['at least one boy', 'the older one is a boy', 'a boy at the desk'], b='boy', g='girl', older='older child', younger='younger child', two='two boys: {}',
        town='5000 innocent adults', about='about 5 of them have the shoe', fits='the shoe fits: about 6', pick='black: the one in the pantry', mixed='a boy and a girl', both='two boys',
        road=[('Who opens?', 'Bodmur or the waiter'), ('What can happen?', '300 mornings'), ('Cross out', 'what one does not see'), ('Two children', 'who has asked?'), ('A rare shoe', 'and how many people?'), ('The model', 'comes before the sum')],
        titles=['Three doors. A finger points at door 1, door 2 is shut, door 3 is open and an empty table stands behind it', 'Three strips of 100 mornings. Behind door 1: 50 and 50. Behind door 2: always door 3. Behind door 3: always door 2. Below, 50 against 100',
                'Three strips of 100 mornings, each cut in halves. The half on which the breakfast is seen is crossed out. Below, 50 against 50', 'Three hosts with the bars 2/3 and 1/2 and with the word never',
                'Three squares with four fields for the orders of two children. The orange parts are left: three fields, two fields, one field and two halves', '5000 small dots, of which 5 are larger and orange, and beside them six people whose shoe fits. One of them is black: he was in the pantry',
                'Six steps: who opens, what can happen, cross out, two children, a rare shoe, the model']),
    'vi': dict(
        door='cửa', mine='bạn chỉ cửa này', ask='giữ hay đổi?', empty='trống', behind='bữa sáng sau', o2='mở cửa 2', o3='mở cửa 3', left='cửa 3 mở và trống:', of='{} trên {}', seen='lộ trứng, không tính',
        hosts=['Bodmur', 'anh bồi mới', 'người dẫn trò xấu tính'], wins='xác suất trúng khi đổi', never='không bao giờ',
        ways=['ít nhất một con trai', 'đứa lớn là con trai', 'con trai ra quầy'], b='trai', g='gái', older='đứa lớn', younger='đứa nhỏ', two='hai con trai: {}',
        town='5000 người lớn vô tội', about='khoảng 5 người trong số đó có đôi giày ấy', fits='giày khớp: khoảng 6 người', pick='màu đen: người đã vào kho', mixed='một trai một gái', both='hai con trai',
        road=[('Ai mở cửa?', 'Bodmur hay anh bồi'), ('Có thể xảy ra gì?', '300 buổi sáng'), ('Gạch đi', 'những gì không thấy'), ('Hai đứa con', 'ai đã hỏi, hỏi gì?'), ('Đôi giày hiếm', 'giữa bao nhiêu người?'), ('Mô hình trước', 'phép tính sau')],
        titles=['Ba cánh cửa. Ngón tay chỉ cửa 1, cửa 2 đóng, cửa 3 mở và sau đó là một cái bàn trống', 'Ba dải, mỗi dải 100 buổi sáng. Sau cửa 1: 50 và 50. Sau cửa 2: luôn mở cửa 3. Sau cửa 3: luôn mở cửa 2. Bên dưới là 50 và 100',
                'Ba dải, mỗi dải 100 buổi sáng, đều cắt đôi. Nửa dải lộ bữa sáng bị gạch. Bên dưới là 50 và 50', 'Ba người dẫn trò với các thanh 2/3 và 1/2 và chữ không bao giờ',
                'Ba hình vuông, mỗi hình bốn ô cho thứ tự của hai đứa con. Phần màu cam còn lại: ba ô, hai ô, một ô và hai nửa ô', '5000 chấm nhỏ, trong đó 5 chấm to hơn và màu cam, bên cạnh là sáu người có giày khớp. Một người màu đen: người đã vào kho',
                'Sáu bước: ai mở cửa, có thể xảy ra gì, gạch đi, hai đứa con, đôi giày hiếm, mô hình trước']),
}


def doors(t, num):
    s = Sheet(700, 300)
    for i in range(3):
        x = 80 + 210 * i
        s.rect(x - 6, 50, 132, 200, SAND, INK, 2)
        s.text(x + 60, 36, f"{t['door']} {i + 1}", bold=True)
        if i < 2:
            s.rect(x, 56, 120, 194, '#8fb1dc', INK, 2)
            s.rect(x + 18, 72, 84, 66, 'none', INK, 1.3)
            s.rect(x + 18, 160, 84, 74, 'none', INK, 1.3)
            s.dot(x + 108, 150, GOLD, 5)
        else:
            s.rect(x, 56, 120, 194, 'white', INK, 2)
            s.poly([(x, 56), (x - 34, 72), (x - 34, 262), (x, 250)], '#8fb1dc', INK, 2)
            s.line(x + 28, 186, x + 100, 186, INK, 5)
            for u in (38, 90):
                s.line(x + u, 186, x + u, 236, INK, 3)
            s.text(x + 62, 130, t['empty'], italic=True, size=15)
    s.line(30, 250, 670, 250, INK, 2)
    s.arrow(140, 288, 140, 258, ORANGE, 4, head=11)
    s.text(156, 284, t['mine'], ORANGE, 'start', bold=True, size=15)
    s.text(350, 284, t['ask'], at='middle' if t['door'] == 'door' else 'start', bold=True)
    return s


def strips(kind):
    def page(t, num):
        s = Sheet(700, 306)
        x0, u = 190, 4.6
        s.text(24, 28, t['behind'], at='start', bold=True, size=15)
        s.rect(x0, 14, 18, 18, SOFT, 'none')
        s.text(x0 + 26, 28, t['o2'], at='start', size=15)
        s.rect(x0 + 230, 14, 18, 18, ORANGE, 'none')
        s.text(x0 + 256, 28, t['o3'], at='start', size=15)
        for d in (1, 2, 3):
            y, x = 48 + 48 * (d - 1), x0
            s.text(24, y + 23, f"{t['door']} {d}", at='start')
            for opened, colour in ((2, SOFT), (3, ORANGE)):
                n = int(mornings(kind, d, opened))
                if not n:
                    continue
                gone = d == opened
                s.rect(x, y, u * n, 34, 'white' if gone else colour, INK, 1.2)
                if gone:
                    s.line(x + 12, y + 9, x + 28, y + 25, GREY, 2.5)
                    s.line(x + 12, y + 25, x + 28, y + 9, GREY, 2.5)
                    s.text(x + 42, y + 22, n, bold=True, size=15, at='start')
                    s.text(x + 68, y + 22, t['seen'], at='start', size=14)
                else:
                    s.text(x + u * n / 2, y + 23, n, 'white' if colour == ORANGE else INK, bold=True, size=16)
                x += u * n
        s.line(24, 204, 676, 204, PALE, 2)
        s.text(24, 228, t['left'], at='start', bold=True, size=15)
        total = int(sum(mornings(kind, d, 3) for d in (1, 2)))
        x = x0
        for d in (1, 2):
            n = int(mornings(kind, d, 3))
            s.rect(x, 242, 460 * n / total, 34, ORANGE, INK, 1.2)
            s.text(x + 230 * n / total, 265, t['of'].format(n, total), 'white', bold=True)
            s.text(x + 230 * n / total, 295, f"{t['behind']} {t['door']} {d}", size=14)
            x += 460 * n / total
        return s
    return page


def hosts(t, num):
    s = Sheet(700, 190)
    x0, w = 190, 460
    s.text(x0, 26, t['wins'], at='start', bold=True)
    for i, kind in enumerate(('knows', 'waiter', 'meek')):
        y, v = 42 + 46 * i, change(kind)
        s.text(x0 - 14, y + 23, t['hosts'][i], at='end', bold=True, size=15)
        if v:
            s.bar(x0, y, w * v, 34, ORANGE)
        s.text(x0 + w * float(v) + 12, y + 23, v if v else t['never'], at='start', bold=True)
    s.line(x0, 36, x0, 176, GREY, 1.5)
    return s


def families(t, num):
    s = Sheet(700, 324)
    a = 74
    for i, way in enumerate(('one', 'older', 'met')):
        x0, y0 = 70 + 220 * i, 76
        s.text(x0 + a, 24, t['ways'][i], bold=True, size=15)
        for r, one in enumerate('BG'):
            s.text(x0 - 8, y0 + a * r + a / 2 + 5, t[one.lower()], at='end', size=14)
            s.text(x0 + a * r + a / 2, y0 - 8, t[one.lower()], size=14)
            for c, two in enumerate('BG'):
                x, y = x0 + a * c, y0 + a * r
                n = (one + two).count('B')
                part = {'one': 1 if n else 0, 'older': 1 if one == 'B' else 0, 'met': n / 2}[way]
                s.rect(x, y, a, a, 'white', INK, 1.2)
                if part:
                    s.rect(x, y, a * part, a, ORANGE if n == 2 else LIGHT, INK, 1.2)
                s.text(x + (a / 2 if part != .5 else a / 4), y + a / 2 + 6, int(100 * part) if part else '', 'white' if n == 2 else INK, bold=True, size=15)
        s.text(x0 + a, y0 + 2 * a + 28, t['two'].format(boys(way)), bold=True, size=15)
    s.text(26, 52, t['younger'] + ' →', at='start', size=13)
    s.text(26, 276, t['older'] + ' ↓', at='start', size=13)
    for x, colour, words in ((250, ORANGE, t['both']), (420, LIGHT, t['mixed'])):
        s.rect(x, 296, 18, 18, colour, INK, 1)
        s.text(x + 26, 310, words, at='start', size=14)
    return s


def shoes(t, num):
    s = Sheet(700, 270)
    s.text(24, 26, t['town'], at='start', bold=True, size=15)
    for r in range(50):
        s.line(26, 44 + 3.6 * r, 26 + 3.2 * 99 + .1, 44 + 3.6 * r, '#a9a9a9', 1.8, '0.1 3.1')
    for r, c in ((7, 19), (20, 58), (32, 30), (42, 83), (47, 11)):
        s.dot(26 + 3.2 * c, 44 + 3.6 * r, ORANGE, 4.5)
    s.text(24, 250, t['about'], at='start', size=15)
    s.arrow(358, 130, 412, 130, INK, 2)
    s.rect(420, 40, 256, 186, SAND, GREY, 1.2, 8)
    s.text(548, 66, t['fits'], bold=True, size=15)
    for k in range(6):
        x, y = 470 + 78 * (k % 3), 104 + 74 * (k // 3)
        colour = INK if k == 0 else ORANGE
        s.dot(x, y, colour, 9)
        s.path(f'M{x - 15} {y + 36} Q{x - 15} {y + 13} {x} {y + 13} Q{x + 15} {y + 13} {x + 15} {y + 36} Z', colour)
    s.text(548, 250, t['pick'], size=15)
    assert guilty(5001, 1 / 1000) - 1 / 6 < 1e-9
    return s


def draw(lang, t, num):
    made = [f(t, num) for f in (doors, strips('knows'), strips('waiter'), hosts, families, shoes)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*made, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
