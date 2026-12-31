"""The pictures of P1 2.2: a hundred evenings, a tree, a square and two witnesses. All numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAKER, FALSE, FOUND, ILL, LAMPLIGHTER, PEOPLE, SHARES, TOWN, table, town

GOLD = '#f0c02a'
TEXT = {
    'en': dict(
        frame='he says yellow: 8 + 18 = 26', yellow='yellow', blue='blue', yes='yellow cab: 8 evenings', no='blue cab: 18 evenings', evening='one evening', says_y='says yellow', says_b='says blue',
        before='before', after='after', cabs='yellow cabs: {}', baker='the baker', lamp='the lamplighter', really='it is yellow', isblue='it is blue',
        people='1,000 people', ill='20 are ill', well='980 are healthy', report='report', none='no report', total='68 get a report, 19 of them are ill',
        road=[('Count cabs', '10 yellow, 90 blue'), ('His word', 'it leaves 8 and 18'), ('A tree', 'multiply, then add'), ('Turn round', '8 of 26'), ('Another town', 'another answer'), ('Four steps', 'for every witness')],
        titles=['A hundred small cabs. Eight of the ten yellow ones and eighteen of the ninety blue ones have an orange frame', 'Twenty-six cabs are left, eight yellow and eighteen blue', 'A tree with two branches 1/10 and 9/10, and four ends with the chances 0.08, 0.02, 0.18 and 0.72',
                'A square with a narrow yellow column and a wide blue one. The lower parts have the areas 0.08 and 0.18', 'Four towns with 1, 10, 20 and 50 yellow cabs. The chance grows to 0.04, 0.31, 0.50 and 0.80', 'Two bars. The baker: 8 yellow and 18 blue. The lamplighter: 9 yellow and 27 blue',
                'From 1,000 people to 20 ill and 980 healthy ones, and from there to 19 and 49 with a report', 'Six steps: count cabs, his word, a tree, turn round, another town, four steps']),
    'vi': dict(
        frame='bác nói vàng: 8 + 18 = 26', yellow='xe vàng', blue='xe xanh', yes='xe vàng: 8 tối', no='xe xanh: 18 tối', evening='một buổi tối', says_y='nói vàng', says_b='nói xanh',
        before='trước', after='sau', cabs='xe vàng: {}', baker='bác làm bánh', lamp='anh thắp đèn', really='xe vàng thật', isblue='thật ra xe xanh',
        people='1000 người', ill='20 người bệnh', well='980 người khỏe', report='có giấy báo', none='không có', total='68 người có giấy báo, 19 người trong số đó mắc bệnh',
        road=[('Đếm xe', '10 vàng, 90 xanh'), ('Lời nhân chứng', 'giữ lại 8 và 18'), ('Cái cây', 'nhân, rồi cộng'), ('Đảo câu hỏi', '8 trên 26'), ('Thị trấn khác', 'đáp số khác'), ('Bốn bước', 'cho mọi nhân chứng')],
        titles=['Một trăm chiếc taxi nhỏ. Tám trong mười xe vàng và mười tám trong chín mươi xe xanh được đóng khung màu cam', 'Còn hai mươi sáu xe, tám xe vàng và mười tám xe xanh', 'Cái cây có hai nhánh 1/10 và 9/10, bốn đầu nhánh mang xác suất 0,08, 0,02, 0,18 và 0,72',
                'Hình vuông có một cột vàng hẹp và một cột xanh rộng. Hai phần dưới có diện tích 0,08 và 0,18', 'Bốn thị trấn có 1, 10, 20 và 50 xe vàng. Xác suất tăng lên 0,04, 0,31, 0,50 và 0,80', 'Hai thanh. Bác làm bánh: 8 vàng và 18 xanh. Anh thắp đèn: 9 vàng và 27 xanh',
                'Từ 1000 người đến 20 người bệnh và 980 người khỏe, rồi đến 19 và 49 người có giấy báo', 'Sáu bước: đếm xe, lời nhân chứng, cái cây, đảo câu hỏi, thị trấn khác, bốn bước']),
}


def cab(s, x, y, colour):
    """A small cab. (x, y) is the middle of the ground under it."""
    s.path(f'M{x - 22} {y - 4}v-9q0 -3 4 -3h4l5 -8h14l6 8h6q5 0 5 5v7z', GOLD if colour == 'yellow' else BLUE, INK, 1.2)
    for dx in (-13, 12):
        s.add(f'<circle cx="{x + dx}" cy="{y - 4}" r="4" fill="{INK}"/>')


def hundred(t, num):
    s = Sheet(700, 444)
    said = {k: int(v) for k, v in table(TOWN, BAKER)[0].items()}
    for i in range(100):
        x, y = 44 + 68 * (i % 10), 44 + 38 * (i // 10)
        colour, k = ('yellow', i) if i < 10 else ('blue', i - 10)
        if k < said[colour]:
            s.rect(x - 30, y - 30, 60, 33, '#fbe3cc', ORANGE, 2.5, 5)
        cab(s, x, y, colour)
    s.rect(196, 414, 30, 20, '#fbe3cc', ORANGE, 2.5, 4)
    s.text(238, 430, t['frame'], at='start', bold=True)
    return s


def kept(t, num):
    s = Sheet(700, 190)
    for i in range(26):
        x = 44 + (54 * (i % 4) if i < 8 else 270 + 60 * ((i - 8) % 6))
        y = (76 + 42 * (i // 4)) if i < 8 else 62 + 42 * ((i - 8) // 6)
        cab(s, x, y, 'yellow' if i < 8 else 'blue')
    s.line(252, 20, 252, 172, GREY, 1.5, '5 5')
    s.text(125, 172, t['yes'], bold=True)
    s.text(464, 172, t['no'], bold=True)
    return s


def tree(t, num):
    s = Sheet(700, 340)
    s.dot(60, 170, INK, 6)
    s.text(16, 204, t['evening'], at='start', size=15)
    for y, share, colour, says, name in ((85, '1/10', GOLD, ('4/5', '1/5'), t['yellow']), (255, '9/10', BLUE, ('1/5', '4/5'), t['blue'])):
        s.line(66, 170, 246, y, colour, 5)
        s.text(140, 112 if y < 170 else 240, share, at='end', bold=True)
        cab(s, 276, y + 12, 'yellow' if y < 170 else 'blue')
        s.text(276, y + 34, name, size=15)
        key = 'yellow' if y < 170 else 'blue'
        for dy, chance, word, take in ((-38, says[0], t['says_y'], True), (38, says[1], t['says_b'], False)):
            value = float(TOWN[key] / 100 * (BAKER[key] if take else 1 - BAKER[key]))
            s.line(306, y, 440, y + dy, colour, 4)
            s.text(372, y - 28 if take else y + 42, chance, bold=True, size=15)
            s.rect(446, y + dy - 17, 236, 34, '#fbe3cc' if take else SAND, ORANGE if take else GREY, 2 if take else 1.2, 6)
            s.text(456, y + dy + 6, word, at='start', size=15)
            s.text(672, y + dy + 6, num(value, 2), at='end', bold=True)
    return s


def square(t, num):
    s = Sheet(700, 350)
    x0, y0, w = 150, 30, 280
    a = w * TOWN['yellow'] / 100
    for x, wide, key, c in ((x0, a, 'yellow', GOLD), (x0 + a, w - a, 'blue', BLUE)):
        h = w * float(BAKER[key])
        s.rect(x, y0, wide, w - h, c, INK, 1.5, opacity=.13)
        s.rect(x, y0 + w - h, wide, h, c, INK, 1.5, opacity=.85)
    s.text(x0 + a / 2, 336, num(.1), size=15)
    s.text(x0 + (w + a) / 2, 336, num(.9), size=15)
    s.text(x0 + (w + a) / 2, y0 + 44, t['says_b'], at='middle')
    s.size(x0 - 14, y0 + w * .2, x0 - 14, y0 + w)
    s.text(x0 - 30, y0 + w * .6 + 5, num(.8), at='end')
    s.size(x0 + w + 14, y0 + w * .8, x0 + w + 14, y0 + w, num(.2))
    s.text(x0 + (w + a) / 2, y0 + w * .9 + 5, num(.18, 2), '#fff', bold=True)
    s.arrow(x0 + a + 44, y0 + 110, x0 + a / 2 + 4, y0 + 160, INK, 1.5, head=8)
    s.text(x0 + a + 50, y0 + 112, num(.08, 2), at='start', bold=True)
    for y, c, w1 in ((100, GOLD, t['yellow']), (140, BLUE, t['blue'])):
        s.rect(500, y - 14, 18, 18, c, INK, 1)
        s.text(528, y, w1, at='start', bold=True)
    s.text(500, 200, f'{num(.1)} · {num(.8)} = {num(.08, 2)}', at='start')
    s.text(500, 228, f'{num(.9)} · {num(.2)} = {num(.18, 2)}', at='start')
    s.line(500, 238, 640, 238, INK, 1.2)
    s.text(500, 262, t['says_y'] + ': ' + num(.26, 2), at='start', bold=True)
    return s


def towns(t, num):
    s = Sheet(700, 320)
    x0, w = 150, 480
    for k in range(6):
        x = x0 + w * k / 5
        s.line(x, 16, x, 270, PALE if k else GREY, 1.5)
        s.text(x, 290, num(k / 5, 1), size=14)
    for i, n in enumerate(SHARES):
        y = 24 + 62 * i
        after = float(table(town(n), BAKER)[2]['yellow'])
        s.text(138, y + 28, t['cabs'].format(n), at='end')
        s.bar(x0, y, w * n / 100, 10, GREY)
        s.bar(x0, y + 14, w * after, 26, ORANGE)
        s.text(x0 + w * after + 10, y + 33, num(after, 2), at='start', bold=True)
    s.bar(200, 302, 24, 10, GREY)
    s.text(232, 312, t['before'], at='start', size=15)
    s.bar(360, 299, 24, 16, ORANGE)
    s.text(392, 312, t['after'], at='start', size=15)
    return s


def witnesses(t, num):
    s = Sheet(700, 220)
    x0, unit = 160, 13.5
    for y, name, who, share in ((40, t['baker'], BAKER, '8/26 = 4/13'), (120, t['lamp'], LAMPLIGHTER, '9/36 = 1/4')):
        p = table(TOWN, who)[0]
        a, b = float(p['yellow']) * unit, float(p['blue']) * unit
        s.text(148, y + 28, name, at='end', bold=True, size=15)
        s.rect(x0, y, a, 42, GOLD, INK)
        s.rect(x0 + a, y, b, 42, BLUE, INK)
        s.text(x0 + a / 2, y + 27, int(p['yellow']), bold=True)
        s.text(x0 + a + b / 2, y + 27, int(p['blue']), '#fff', bold=True)
        s.text(x0, y - 9, share, at='start', size=15, bold=True)
    for x, c, w in ((220, GOLD, t['really']), (400, BLUE, t['isblue'])):
        s.rect(x, 186, 18, 18, c, INK, 1)
        s.text(x + 26, 200, w, at='start', size=15)
    return s


def test(t, num):
    s = Sheet(700, 330)
    ill, well = int(ILL * FOUND), int((PEOPLE - ILL) * FALSE)

    def box(x, y, w, big, small, fill=SAND, edge=INK):
        s.rect(x - w / 2, y, w, 58, fill, edge, 2 if edge == ORANGE else 1.5, 9)
        s.text(x, y + 25, big, bold=True)
        s.text(x, y + 46, small, size=14)
    s.rect(270, 12, 160, 40, SAND, INK, r=9)
    s.text(350, 38, t['people'], bold=True)
    for x, w in ((180, t['ill']), (520, t['well'])):
        s.arrow(350, 56, x, 92, INK, 2)
        s.rect(x - 85, 96, 170, 40, SAND, INK, r=9)
        s.text(x, 122, w, bold=True)
    for x, a, b, e in ((180, ill, ILL - ill, '95/100'), (520, well, PEOPLE - ILL - well, '5/100')):
        s.arrow(x, 140, x - 76, 186, ORANGE, 2)
        s.arrow(x, 140, x + 76, 186, INK, 2)
        s.text(x - 56, 166, e, at='end', size=15)
        box(x - 80, 190, 136, a, t['report'], '#fbe3cc', ORANGE)
        box(x + 80, 190, 136, b, t['none'])
    s.text(350, 300, t['total'], bold=True)
    return s


def draw(lang, t, num):
    pages = [f(t, num) for f in (hundred, kept, tree, square, towns, witnesses, test)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*pages, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
