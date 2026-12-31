"""The six pictures of P1 1.5: growing chances, a jump, yards with rings, no six so far, and the rooms from n on."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import no_six, up

TEXT = {
    'en': dict(
        evenings='evenings', some='some evening: 1', added='the newest piece', before='from before',
        first='first {} rooms', all_='all rooms', jump='the jump', verdict='chance',
        yard='yard', ring='ring', by='up by evening {}', only='new on evening {}',
        throws='throws of one die', nosix='no six so far', never='never a six: 0',
        rooms='from room {} on', endless='endlessly many',
        road=[('With a date', 'up by evening n'), ('Growing events', 'each lies in the next'), ('Rings', 'only what is new'), ('Third rule', 'the endless sum'), ('No jump', 'the chances run to it'), ('Down as well', 'if the whole is 1')],
        titles=['Columns for 1 to 7 evenings with the heights 1/2, 3/4, 7/8 and so on under a line at the height 1. The piece of the last evening is orange',
                'Columns of height 0 for the first 10, 100, 1000 and 10000 rooms, and a column of height 1 for all rooms',
                'Four yards that lie in each other. The first yard and the three rings around it have different colours',
                'Columns that fall from 5/6 towards 0 for 1 to 25 throws',
                'Four rows of rooms. They begin at room 1, 2, 3 and 4, and each goes on without end to the right',
                'Six steps: with a date, growing events, rings, third rule, no jump, down as well']),
    'vi': dict(
        evenings='số đêm', some='có một đêm: 1', added='mảnh mới nhất', before='từ các đêm trước',
        first='{} phòng đầu', all_='mọi phòng', jump='bước nhảy', verdict='xác suất',
        yard='sân', ring='vành', by='đến đêm {} đã lên', only='đêm {} mới lên',
        throws='số lần gieo một con xúc xắc', nosix='chưa có mặt 6', never='không bao giờ có mặt 6: 0',
        rooms='từ phòng {} trở đi', endless='vô hạn phòng',
        road=[('Có ghi ngày', 'đến đêm n đã lên'), ('Biến cố lớn dần', 'cái trước trong cái sau'), ('Các vành', 'chỉ lấy phần mới'), ('Điều luật thứ ba', 'tổng vô hạn'), ('Không có bước nhảy', 'xác suất chạy tới nơi'), ('Đi xuống cũng được', 'nếu toàn thể là 1')],
        titles=['Các cột cho 1 đến 7 đêm, cao 1/2, 3/4, 7/8 và cứ thế, nằm dưới vạch có độ cao 1. Mảnh của đêm cuối có màu cam',
                'Các cột cao 0 cho 10, 100, 1000 và 10000 phòng đầu tiên, và một cột cao 1 cho mọi phòng',
                'Bốn cái sân lồng vào nhau. Sân đầu tiên và ba vành bao quanh có màu khác nhau',
                'Các cột thấp dần từ 5/6 về phía 0 cho 1 đến 25 lần gieo',
                'Bốn hàng phòng. Các hàng bắt đầu từ phòng 1, 2, 3 và 4, và hàng nào cũng kéo dài mãi sang phải',
                'Sáu bước: có ghi ngày, biến cố lớn dần, các vành, điều luật thứ ba, không có bước nhảy, đi xuống cũng được']),
}


def evenings(s, t, _):
    x0, y0, h, dx = 70, 250, 200, 62
    s.line(x0, y0, 560, y0, INK, 2)
    s.line(x0, y0 - h, 560, y0 - h, INK, 2, '6 5')
    s.text(x0 - 12, y0 - h + 5, '1', at='end')
    s.text(x0 - 12, y0 + 5, '0', at='end')
    s.text(x0 + 4, y0 - h - 12, t['some'], at='start', bold=True)
    for n in range(1, 8):
        x = x0 + 14 + (n - 1) * dx
        a, b = float(up(n - 1)), float(up(n))
        s.rect(x, y0 - h * a, 44, h * a, BLUE, opacity=.35)
        s.rect(x, y0 - h * b, 44, h * (b - a), ORANGE, opacity=.8)
        s.text(x + 22, y0 + 22, n)
    s.text(x0 + 7 * dx + 40, y0 + 22, t['evenings'], at='start', size=15)
    s.rect(536, 96, 18, 18, ORANGE, opacity=.8)
    s.text(536, 134, t['added'], at='start', size=14)
    s.rect(536, 156, 18, 18, BLUE, opacity=.35)
    s.text(536, 194, t['before'], at='start', size=14)


def jump(s, t, _):
    x0, y0, h = 70, 190, 140
    s.line(x0, y0, 660, y0, INK, 2)
    s.line(x0, y0 - h, 660, y0 - h, GREY, 1.5, '6 5')
    s.text(x0 - 12, y0 - h + 5, '1', at='end')
    s.text(x0 - 12, y0 + 5, '0', at='end')
    for k, n in enumerate((10, 100, 1000, 10000)):
        x = 122 + k * 112
        s.line(x - 26, y0, x + 26, y0, ORANGE, 6)
        s.text(x, y0 - 14, '0', ORANGE, bold=True)
        s.text(x, y0 + 26, t['first'].format(n), size=14)
    s.text(540, y0 - 8, '. . .', GREY)
    s.rect(582, y0 - h, 52, h, BLUE, opacity=.5)
    s.text(608, y0 - h / 2 + 5, '1', bold=True)
    s.text(608, y0 + 26, t['all_'], size=14)
    s.arrow(484, y0 - 30, 574, y0 - h + 8, INK, 2.5)
    s.text(496, y0 - h / 2 - 16, t['jump'], at='end', bold=True)


def yards(s, t, _):
    shades = [(SAND, 1), (BLUE, .22), (ORANGE, .3), (BLUE, .4)]
    x, y = 24, 250
    for k in (3, 2, 1, 0):
        w, h = 120 + k * 88, 76 + k * 52
        c, o = shades[k]
        s.rect(x, y - h, w, h, '#fff', r=14)
        s.rect(x, y - h, w, h, c, INK, 2, 14, o)
    for k in range(4):
        h = 76 + k * 52
        s.text(x + 14, y - h + 26 if k else y - 34, t['yard'] if k == 0 else f'{t["ring"]} {k}', at='start', bold=True, size=15)
    for k in range(4):
        yy = 60 + k * 50
        c, o = shades[k]
        s.rect(440, yy - 16, 24, 24, c, INK, 1.5, opacity=o)
        s.text(476, yy + 2, t['by'].format(1) if k == 0 else t['only'].format(k + 1), at='start')


def six(s, t, _):
    x0, y0, h, dx = 70, 220, 190, 22
    s.line(x0, y0, 650, y0, INK, 2)
    s.line(x0, y0, x0, 20, INK, 2)
    s.line(x0 - 6, y0 - h, x0 + 6, y0 - h, INK, 2)
    s.text(x0 - 12, y0 - h + 5, '1', at='end')
    s.text(x0 - 12, y0 + 5, '0', at='end')
    for n in range(1, 26):
        v = float(no_six(n))
        s.rect(x0 + n * dx - 8, y0 - h * v, 16, h * v, BLUE, opacity=.5)
        if n in (1, 5, 10, 15, 20, 25):
            s.text(x0 + n * dx, y0 + 22, n, size=15)
    s.text(x0 + 13 * dx, y0 + 46, t['throws'], size=15)
    s.text(x0 + 6 * dx, 70, t['nosix'], BLUE, at='start', bold=True)
    s.text(x0 + 26 * dx, y0 - 26, t['never'], ORANGE, at='end', bold=True)


def rooms(s, t, _):
    x0, w = 200, 46
    for r in range(4):
        y = 24 + r * 52
        s.text(x0 - 18, y + 24, t['rooms'].format(r + 1), at='end', size=15)
        for k in range(1, 7):
            x = x0 + (k - 1) * w
            if k > r:
                s.rect(x, y, w - 6, 36, BLUE, INK, 1.5, 4, .3)
                s.text(x + (w - 6) / 2, y + 24, k)
            else:
                s.rect(x, y, w - 6, 36, '#fff', PALE, 1.5, 4)
        s.arrow(x0 + 6 * w + 4, y + 18, x0 + 6 * w + 60, y + 18, GREY)
        s.text(x0 + 6 * w + 72, y + 24, t['endless'], at='start', size=15)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(evenings, 284), (jump, 232), (yards, 268), (six, 282), (rooms, 232)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
