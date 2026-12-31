"""The six pictures of P1 1.3: a weight below 0, the frame on the wall, two bells and sixteen drawers, and the judge."""
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ATOMS, REPAIRED

TEXT = {
    'en': dict(
        dishes=['porridge', 'pancakes', 'eggs', 'kippers', 'toast'], sums='eggs or toast: 0.4 − 0.6 = −0.2',
        frame=[['No event has a chance below 0.'], ['All that can happen has together the chance 1.'],
               ['If events are disjoint in pairs and stand in an endless list,', 'then the chance that one of them happens', 'is the endless sum of their chances.']],
        door='the door bell rings', kitchen='the kitchen bell rings', pieces=['only the door', 'both', 'only the kitchen', 'none'], key=['only the door', 'only the kitchen', 'both', 'none'], all_='all nights',
        rows=['no piece', 'one piece', 'two pieces', 'three pieces', 'all four'],
        room='room {}', whole='the whole hotel', long='by the long rule: 0 + 0 + 0 + ... = 0', judge='the verdict of the judge: 1',
        road=[('Outcomes', 'what can happen'), ('Events', 'a cabinet of questions'), ('Numbers', 'one for each event'), ('Three rules', 'they keep the peace'), ('Probability space', 'all of it together')],
        titles=['Five bars: porridge 0.5, pancakes 0.5, eggs 0.4 and kippers 0.2 stand above the zero line, toast hangs below it with minus 0.6',
                'A frame with three sentences, the third of them three lines long',
                'A box for all nights with two overlapping rings, one for the door bell and one for the kitchen bell. They make four pieces',
                'Sixteen small squares with four quarters each. In 1 no quarter is coloured, in 4 one, in 6 two, in 4 three, in 1 all four',
                'A row of doors with the verdict 0 on each of them, and under it the whole hotel: the long rule says 0, the judge says 1',
                'Five steps: outcomes, events, numbers, three rules, probability space']),
    'vi': dict(
        dishes=['cháo yến mạch', 'bánh kếp', 'trứng', 'cá hun khói', 'bánh mì nướng'], sums='trứng hoặc bánh mì nướng: 0,4 − 0,6 = −0,2',
        frame=[['Không biến cố nào có xác suất dưới 0.'], ['Tất cả những gì có thể xảy ra gộp lại có xác suất 1.'],
               ['Nếu các biến cố xung khắc từng đôi và xếp thành một danh sách', 'vô hạn, thì xác suất để một trong số chúng xảy ra', 'bằng tổng vô hạn của các xác suất.']],
        door='chuông cửa reo', kitchen='chuông bếp reo', pieces=['chỉ chuông cửa', 'cả hai', 'chỉ chuông bếp', 'không chuông nào'], key=['chỉ chuông cửa', 'chỉ chuông bếp', 'cả hai', 'không chuông nào'], all_='mọi đêm',
        rows=['không mảnh nào', 'một mảnh', 'hai mảnh', 'ba mảnh', 'cả bốn mảnh'],
        room='phòng {}', whole='cả khách sạn', long='theo quy tắc dài: 0 + 0 + 0 + ... = 0', judge='lời tuyên án: 1',
        road=[('Kết quả', 'những gì có thể xảy ra'), ('Biến cố', 'một tủ câu hỏi'), ('Con số', 'mỗi biến cố một số'), ('Ba điều luật', 'giữ cho các số khớp nhau'), ('Không gian xác suất', 'tất cả gộp lại')],
        titles=['Năm cột: cháo yến mạch 0,5, bánh kếp 0,5, trứng 0,4 và cá hun khói 0,2 đứng trên vạch 0, còn bánh mì nướng treo bên dưới với âm 0,6',
                'Một khung kính có ba câu, câu thứ ba dài ba dòng',
                'Một khung cho mọi đêm với hai vòng chồng lên nhau, một cho chuông cửa và một cho chuông bếp, tạo thành bốn mảnh',
                'Mười sáu ô vuông nhỏ, mỗi ô chia bốn. Có 1 ô không tô mảnh nào, 4 ô tô một, 6 ô tô hai, 4 ô tô ba, 1 ô tô cả bốn',
                'Một dãy cửa phòng, cửa nào cũng ghi số 0, bên dưới là cả khách sạn: quy tắc dài nói 0, ông thẩm phán nói 1',
                'Năm bước: kết quả, biến cố, con số, ba điều luật, không gian xác suất']),
}


def bars(s, t, num):
    zero, unit = 150, 200
    for k, (name, v) in enumerate(zip(t['dishes'], REPAIRED.values(), strict=True)):
        x, v = 50 + k * 124, float(v)
        s.rect(x, zero - max(v, 0) * unit, 92, abs(v) * unit, BLUE if v > 0 else ORANGE, opacity=.6)
        s.text(x + 46, zero - v * unit - 8 if v > 0 else zero - v * unit + 22, num(v, 1), bold=True)
        s.text(x + 46, zero + 22 if v > 0 else zero - 10, name)
    s.line(30, zero, 670, zero, INK, 2)
    s.text(22, zero + 5, '0', GREY)
    s.text(280, 276, t['sums'], bold=True)


def frame(s, t, _):
    s.rect(30, 14, 640, 246, '#8a5a34', r=6)
    s.rect(46, 30, 608, 214, '#fffdf7', INK, 1.5)
    y = 66
    for n, lines in enumerate(t['frame']):
        s.dot(82, y - 5, BLUE, 15)
        s.text(82, y, n + 1, '#fff', bold=True)
        for line in lines:
            s.text(112, y, line, at='start')
            y += 28
        y += 22


def bells(s, t, _):
    s.rect(40, 34, 620, 226, SAND, INK, 2, r=6)
    s.text(40, 24, t['all_'], at='start', size=15)
    for cx, colour, name, x in ((260, BLUE, t['door'], 200), (440, ORANGE, t['kitchen'], 500)):
        s.path(f'M{cx - 160} 152A160 74 0 1 0 {cx + 160} 152A160 74 0 1 0 {cx - 160} 152Z', colour, INK, 2, .35)
        s.text(x, 64, name, bold=True)
    for x, name in zip((180, 350, 516), t['pieces'][:3], strict=True):
        s.text(x, 157, name)
    s.text(350, 249, t['pieces'][3])


def drawers(s, t, _):
    a, y = 46, 14
    for i, name in enumerate(t['key']):
        s.rect(330 + i % 2 * 150, y + i // 2 * 24, 150, 24, '#fff', INK, 1.2)
        s.text(405 + i % 2 * 150, y + i // 2 * 24 + 17, name, size=14)
    for n, name in enumerate(t['rows']):
        s.text(190, y + 29, name, at='end')
        for k, chosen in enumerate(combinations(range(len(ATOMS)), n)):
            x = 214 + k * (a + 26)
            s.rect(x - 7, y - 4, a + 14, a + 8, SAND, GREY, 1.5, r=4)
            for i in range(4):
                s.rect(x + i % 2 * a / 2, y + i // 2 * a / 2, a / 2, a / 2, BLUE if i in chosen else '#fff', INK, 1.2, opacity=.65 if i in chosen else 1)
        s.text(664, y + 29, [1, 4, 6, 4, 1][n], bold=True)
        y += a + 14


def judge(s, t, _):
    for k in range(6):
        x = 36 + k * 96
        s.rect(x, 20, 62, 92, SAND, INK, 2, r=3)
        s.dot(x + 52, 72, INK, 3)
        s.text(x + 31, 58, '0', BLUE, size=24, bold=True)
        s.text(x + 31, 134, t['room'].format(k + 1), size=15)
    s.text(642, 72, '. . .', GREY, size=20)
    s.line(36, 156, 664, 156, INK, 2)
    s.text(36, 186, t['whole'], at='start', bold=True)
    s.text(664, 186, t['long'], BLUE, at='end', bold=True)
    s.text(664, 214, t['judge'], ORANGE, at='end', bold=True)
    s.line(36, 230, 664, 230, PALE, 1)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(bars, 304), (frame, 274), (bells, 276), (drawers, 316), (judge, 236)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
