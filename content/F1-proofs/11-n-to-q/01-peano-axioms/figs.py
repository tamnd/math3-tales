"""The seven pictures of F1 11.1: boxes, streets, arrows and bread."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import bread

TEXT = {
    'en': dict(box='box', empty='empty', streets=['the ring', 'the loop', 'the street with a row behind'], behind='the row behind', to='arrow to ?',
               starts='four arrows start here', ends='and end here', no='rule 2', where='where?', plates=['plates 0, 1, 2, 3 ...', 'plates 0, 2, 4, 6 ...', 'plates 1, 2, 3, 4 ...'], nxt='next',
               good='the good street', ring='the ring', loaves='loaves', also='and also 8',
               planks=[[(150, 400, 'Recursion', 'two lines, one answer for each house')], [(60, 180, 'Rule 1', 'no shared next house'), (260, 180, 'Rule 2', '0 comes after nothing'), (460, 180, 'Rule 3', 'no other houses')],
                       [(60, 580, 'One endless street', 'a first house, and always a next one')],
                       [(60, 180, 'The empty box', 'our zero'), (260, 180, '"Next"', 'one step'), (460, 180, 'On trust', 'all houses at once')]],
               titles=['Four boxes with the numbers 0, 1, 2 and 3. Each of them holds all the boxes before it', 'Three wrong streets: a ring of three houses, a loop that comes back to house 1, and a street with a second row behind it',
                       'Four houses with the plates 0, 1, 2 and 3, and an arrow with a question mark under each', 'Four arrows start at four houses, and only three houses are free as ends',
                       'The same street three times, with the plates 0, 1, 2, 3, then 0, 2, 4, 6, then 1, 2, 3, 4', 'Bread on the good street: 1, 2, 4, 8, 16. On the ring house 0 gets 1 and also 8',
                       'Planks that lie on planks: the box and next, the street, the three rules, and recursion on top']),
    'vi': dict(box='hộp', empty='rỗng', streets=['phố vòng tròn', 'phố thòng lọng', 'phố có dãy phía sau'], behind='dãy phía sau', to='mũi tên đến ?',
               starts='bốn mũi tên đi từ đây', ends='và dừng ở đây', no='quy tắc 2', where='đi đâu?', plates=['biển 0, 1, 2, 3 ...', 'biển 0, 2, 4, 6 ...', 'biển 1, 2, 3, 4 ...'], nxt='kế tiếp',
               good='con phố tốt', ring='phố vòng tròn', loaves='ổ bánh', also='và cả 8',
               planks=[[(150, 400, 'Định nghĩa đệ quy', 'hai dòng, mỗi nhà một câu trả lời')], [(60, 180, 'Quy tắc 1', 'không chung nhà kế tiếp'), (260, 180, 'Quy tắc 2', '0 không đứng sau ai'), (460, 180, 'Quy tắc 3', 'không còn nhà nào khác')],
                       [(60, 580, 'Một con phố vô tận', 'một nhà đầu, và luôn có nhà kế tiếp')],
                       [(60, 180, 'Chiếc hộp rỗng', 'số 0 của ta'), (260, 180, '"Kế tiếp"', 'một bước'), (460, 180, 'Nhận trước', 'có đủ mọi nhà cùng lúc')]],
               titles=['Bốn chiếc hộp mang số 0, 1, 2, 3. Hộp nào cũng chứa mọi hộp đứng trước', 'Ba con phố hỏng: phố vòng tròn ba nhà, phố thòng lọng quay về nhà 1, và phố có thêm một dãy phía sau',
                       'Bốn ngôi nhà mang biển 0, 1, 2, 3, dưới mỗi nhà là một mũi tên có dấu hỏi', 'Bốn mũi tên đi từ bốn nhà, mà chỉ có ba nhà được làm chỗ dừng',
                       'Cùng một con phố vẽ ba lần, với biển 0, 1, 2, 3, rồi 0, 2, 4, 6, rồi 1, 2, 3, 4', 'Chia bánh trên con phố tốt: 1, 2, 4, 8, 16. Trên phố vòng tròn, nhà 0 nhận 1 ổ và cả 8 ổ',
                       'Những tấm ván nằm trên nhau: hộp rỗng và kế tiếp, con phố, ba quy tắc, và định nghĩa đệ quy ở trên cùng']),
}
HUES = ['#fff', SAND, '#cfe0ee', '#f3d3b8']


def house(s, x, y, label, w=46, fill=SAND):
    """A house whose floor has its middle at (x, y)."""
    h = w * .72
    s.rect(x - w / 2, y - h, w, h, fill, INK, 1.8)
    s.poly([(x - w * .62, y - h), (x, y - h - w * .48), (x + w * .62, y - h)], ORANGE, INK, 1.8, .55)
    s.text(x, y - h / 2 + 7, label, size=18, bold=True)


def back(s, x1, x2, y, deep, colour=ORANGE):
    """An arrow under the houses that goes back from x1 to x2."""
    s.path(f'M{x1} {y}C{x1} {y + deep} {x2} {y + deep} {x2} {y + 12}', stroke=colour, width=2.5)
    s.poly([(x2, y + 2), (x2 - 6, y + 14), (x2 + 6, y + 14)], colour)


def step(s, x1, x2, y, w=46, colour=INK):
    s.arrow(x1 + w * .62 + 2, y - w * .36, x2 - w * .62 - 2, y - w * .36, colour, 2.2)


def wide(n):
    return 34 if n == 0 else sum(wide(k) for k in range(n)) + 10 * (n + 1)


def nest(s, x, y, n):
    """Box n with its floor at y and its left side at x."""
    h = 34 + 20 * n
    s.rect(x, y - h, wide(n), h, HUES[n], INK, 1.8, r=3)
    x += 10
    for k in range(n):
        nest(s, x, y - 10, k)
        x += wide(k) + 10


def four_boxes(t, num):
    s = Sheet(700, 190)
    x = (700 - sum(wide(n) for n in range(4)) - 3 * 46) / 2
    for n in range(4):
        nest(s, x, 130, n)
        s.text(x + wide(n) / 2, 158, f"{t['box']} {n}", bold=True)
        if n == 0:
            s.text(x + 17, 180, t['empty'], '#666', size=14)
        x += wide(n) + 46
    return s


def wrong_streets(t, num):
    s = Sheet(700, 470)
    for row, (name, n) in enumerate(zip(t['streets'], (3, 4), strict=False)):
        y = 90 + row * 140
        s.text(20, y - 62, name, at='start', bold=True)
        for k in range(n):
            house(s, 200 + k * 110, y, k)
            if k:
                step(s, 90 + k * 110, 200 + k * 110, y)
        back(s, 200 + (n - 1) * 110, 200 + (n - 3) * 110, y, 58)
    y = 430
    s.text(20, 318, t['streets'][2], at='start', bold=True)
    for k in range(4):
        house(s, 200 + k * 110, y, k)
        step(s, 200 + k * 110, 310 + k * 110, y)
        house(s, 255 + k * 100, y - 65, '', 30, '#cfe0ee')
        step(s, 255 + k * 100, 355 + k * 100, y - 65, 30, GREY)
    step(s, 155, 255, y - 65, 30, GREY)
    s.text(135, y - 72, t['behind'], '#666', at='end', size=15)
    s.text(652, y - 10, '...', bold=True)
    s.text(666, y - 72, '...', '#666', bold=True)
    return s


def four_houses(t, num):
    s = Sheet(700, 160)
    for k in range(4):
        house(s, 110 + k * 160, 90, k, 56)
        s.text(110 + k * 160, 124, t['to'], size=16)
    return s


def three_places(t, num):
    s = Sheet(700, 330)
    s.text(350, 26, t['starts'], size=15)
    s.text(350, 322, t['ends'], size=15)
    for k in range(4):
        house(s, 110 + k * 150, 100, k)
        house(s, 110 + k * 150, 284, k, fill='#eee' if k == 0 else SAND)
        if k < 3:
            s.arrow(110 + k * 150, 108, 252 + k * 150, 220, BLUE, 2.5)
    s.line(84, 292, 136, 224, ORANGE, 4)
    s.line(84, 224, 136, 292, ORANGE, 4)
    s.text(72, 262, t['no'], ORANGE, at='end', size=14, bold=True)
    s.arrow(560, 108, 618, 190, ORANGE, 2.5, '7 6')
    s.text(626, 212, t['where'], ORANGE, bold=True)
    return s


def three_plates(t, num):
    s = Sheet(700, 330)
    for row, plates in enumerate(((0, 1, 2, 3), (0, 2, 4, 6), (1, 2, 3, 4))):
        y = 76 + row * 104
        s.text(14, y - 10, t['plates'][row], at='start', size=15)
        for k, p in enumerate(plates):
            house(s, 235 + k * 118, y, p, fill=('#fff', SAND, '#cfe0ee')[row])
            step(s, 235 + k * 118, 353 + k * 118, y)
        s.text(690, y - 12, '...', bold=True, at='end')
        if row:
            for k in range(4):
                s.line(235 + k * 118, y - 76, 235 + k * 118, y - 98, GREY, 1.5, '4 4')
    return s


def loaves(t, num):
    s = Sheet(700, 370)
    s.text(20, 26, t['good'], at='start', bold=True)
    s.text(20, 206, t['ring'], at='start', bold=True)
    for k in range(5):
        house(s, 180 + k * 100, 96, k)
        s.text(180 + k * 100, 126, bread(k), BLUE, size=20, bold=True)
        step(s, 180 + k * 100, 280 + k * 100, 96)
    s.text(682, 90, '...', bold=True, at='end')
    s.text(134, 126, t['loaves'], BLUE, at='end', size=15)
    s.line(20, 164, 680, 164, GREY, 1, '5 6')
    for k in range(3):
        house(s, 180 + k * 100, 262, k)
        s.text(180 + k * 100, 292, bread(k), BLUE, size=20, bold=True)
        if k:
            step(s, 80 + k * 100, 180 + k * 100, 262)
    s.text(134, 292, t['loaves'], BLUE, at='end', size=15)
    back(s, 380, 180, 300, 60)
    s.text(280, 364, t['also'], ORANGE, size=17, bold=True)
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    pictures = (four_boxes, wrong_streets, four_houses, three_places, three_plates, loaves, planks)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
