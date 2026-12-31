"""The pictures of D1 6.4, drawn from the piles of the foreman in sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import FOUR, ONE

DARK, LIGHT, WARM = '#7fa8cc', '#d5e4f1', '#f0b98a'
TEXT = {
    'en': dict(
        day='day', stones='stones', stone='1 stone', owes1='owes 1 stone', owes2='owes 2 stones', double='doubled', extra='one extra stone', again='the next day again',
        paver='the paver’s yard', river='the yard across the river', whole='across the river', diff='difference', full='room for 1000', stair='1 + 2 + 3 + 4', total='4 · 5 = 20, and half of it is 10',
        road=[('Double and 1 more', 'the 1 spoils it'), ('A row that rests', 'the debt of 1'), ('Two yards', 'the extra drops out'),
              ('One row + plain rows', 'all solutions'), ('Shape of the extra', 'if taken, times n'), ('The first day', 'comes last')],
        titles=['Piles of 1, 3, 7 and 15 stones. Each pile is the old pile, as many new stones, and one orange stone',
                'A circle: owes 1 stone, doubled to 2, one extra stone comes, owes 1 stone again',
                'Bars for four days: 1, 3, 7, 15 stones in one yard and 4, 9, 19, 39 in the other. The differences are 3, 6, 12, 24',
                'Bars for day 6 to day 10. The yard across the river passes 1000 on day 9, the paver’s yard on day 10',
                'A rectangle of 4 rows and 5 columns, cut into two equal stairs of 1, 2, 3 and 4 squares',
                'Six steps: the extra stone, the row that rests, two yards, all solutions, the shape of the extra, the first day']),
    'vi': dict(
        day='ngày', stones='viên', stone='1 viên', owes1='nợ 1 viên', owes2='nợ 2 viên', double='gấp đôi', extra='thêm một viên', again='hôm sau lại thế',
        paver='sân ông thợ', river='sân bên kia sông', whole='sân bên kia sông', diff='hiệu', full='chứa được 1000', stair='1 + 2 + 3 + 4', total='4 · 5 = 20, một nửa là 10',
        road=[('Gấp đôi, thêm 1', 'số 1 làm hỏng'), ('Một dãy đứng yên', 'món nợ một viên'), ('Hai cái sân', 'phần thêm mất đi'),
              ('Một dãy + dãy trơn', 'mọi nghiệm'), ('Theo hình phần thêm', 'có chủ thì nhân n'), ('Ngày thứ nhất', 'để sau cùng')],
        titles=['Những đống 1, 3, 7 và 15 viên. Mỗi đống gồm đống cũ, chừng ấy viên mới và một viên màu cam',
                'Một vòng: nợ 1 viên, gấp đôi thành 2, thêm một viên, lại nợ 1 viên',
                'Các cột cho bốn ngày: 1, 3, 7, 15 viên ở một sân và 4, 9, 19, 39 viên ở sân kia. Hiệu là 3, 6, 12, 24',
                'Các cột từ ngày 6 đến ngày 10. Sân bên kia sông vượt 1000 vào ngày 9, sân ông thợ vào ngày 10',
                'Hình chữ nhật 4 hàng 5 cột, cắt thành hai cầu thang bằng nhau gồm 1, 2, 3 và 4 ô vuông',
                'Sáu chặng: viên phòng xa, dãy đứng yên, hai cái sân, mọi nghiệm, hình dạng phần thêm, ngày thứ nhất']),
}


def heaps(t, num):
    s, k, floor = Sheet(700, 214), 26, 150
    s.line(20, floor, 680, floor, INK, 2)
    for day, x in zip(range(1, 5), (50, 150, 296, 470), strict=True):
        old = ONE[day - 2] if day > 1 else 0
        wide = {0: 0, 1: 1, 3: 2, 7: 3}[old]
        for part, fill in ((0, DARK), (1, LIGHT)):
            for i in range(old):
                s.rect(x + part * (wide * k + 6) + (i % wide) * k, floor - (i // wide + 1) * k, k - 2, k - 2, fill, INK, 1.3, r=4)
        middle = x + wide * k + 2 if old else x + 12
        high = -(-old // wide) if old else 0
        s.rect(middle - 12, floor - (high + 1) * k - 2, k - 2, k - 2, WARM if old else SAND, ORANGE if old else INK, 2.5 if old else 1.3, r=4)
        s.text(middle, 176, f"{t['day']} {day}", size=15)
        s.text(middle, 200, t['stone'] if day == 1 else f"{ONE[day - 1]} {t['stones']}", bold=True)
    return s


def debt(t, num):
    s = Sheet(700, 210)
    for x, word, n in ((40, t['owes1'], 1), (270, t['owes2'], 2), (500, t['owes1'], 1)):
        s.rect(x, 50, 160, 86, '#f7f3ea', INK, 1.5, r=8)
        for i in range(n):
            s.add(f'<rect x="{x + 80 - n * 22 + i * 44 + 4}" y="62" width="36" height="28" rx="4" fill="none" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="5 4"/>')
        s.text(x + 80, 122, word, bold=True)
    s.arrow(206, 93, 264, 93)
    s.arrow(436, 93, 494, 93)
    s.text(235, 32, t['double'])
    s.text(465, 32, t['extra'])
    s.path('M580 142C560 190 140 190 122 150', stroke=GREY, width=2.5)
    s.poly([(120, 140), (114, 153), (129, 151)], fill=GREY)
    s.text(350, 200, t['again'])
    return s


def compare(t, num):
    s, k, floor = Sheet(700, 270), 4.6, 220
    s.line(30, floor, 440, floor, INK, 2)
    for day in range(1, 5):
        x, low, high = 50 + (day - 1) * 98, ONE[day - 1], FOUR[day - 1]
        s.rect(x, floor - low * k, 56, low * k, DARK, INK, 1.3)
        s.rect(x, floor - high * k, 56, (high - low) * k, WARM, ORANGE, 2.2)
        s.text(x + 28, floor - high * k - 9, str(high), bold=True, size=17)
        s.text(x + 62, floor - (low + high) / 2 * k + 6, str(high - low), at='start', size=16, colour='#a34f00')
        s.text(x + 28, floor + 24, f"{t['day']} {day}", size=15)
    s.text(470, 56, f"4, 9, 19, 39: {t['whole']}", at='start', size=14, bold=True)
    for y, fill, edge, word in ((84, WARM, ORANGE, f"3, 6, 12, 24: {t['diff']}"), (122, DARK, INK, f"1, 3, 7, 15: {t['paver']}")):
        s.rect(470, y, 22, 16, fill, edge, 2)
        s.text(500, y + 14, word, at='start', size=14)
    return s


def full(t, num):
    s, k, floor = Sheet(700, 290), .15, 236
    s.line(50, floor, 670, floor, INK, 2)
    for i, day in enumerate(range(6, 11)):
        x = 66 + i * 122
        for j, (row, fill) in enumerate(((ONE, DARK), (FOUR, LIGHT))):
            v = row[day - 1]
            if v > 1300:
                continue
            s.rect(x + j * 48, floor - v * k, 44, v * k, fill, INK, 1.3)
            s.text(x + j * 48 + 22, floor - v * k - 6, str(v), size=15, bold=v > 1000)
        s.text(x + 46, floor + 22, f"{t['day']} {day}", size=15)
    s.line(50, floor - 1000 * k, 670, floor - 1000 * k, ORANGE, 2.5, '8 6')
    s.text(60, floor - 1000 * k - 9, t['full'], at='start', size=15)
    for x, fill, word in ((130, DARK, t['paver']), (380, LIGHT, t['river'])):
        s.rect(x, 268, 20, 14, fill, INK, 1.3)
        s.text(x + 28, 281, word, at='start', size=15)
    return s


def stairs(t, num):
    s, k = Sheet(700, 230), 42
    for row in range(4):
        for col in range(5):
            one = col <= row
            s.rect(150 + col * k, 20 + row * k, k - 2, k - 2, DARK if one else WARM, INK, 1.3, r=3)
    s.text(150 + 2.5 * k, 214, '4 × 5')
    s.rect(400, 56, 24, 18, DARK, INK, 1.3)
    s.text(434, 71, t['stair'], at='start')
    s.rect(400, 92, 24, 18, WARM, INK, 1.3)
    s.text(434, 107, '4 + 3 + 2 + 1', at='start')
    s.text(400, 150, t['total'], at='start', bold=True)
    return s


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((heaps, debt, compare, full, stairs, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
