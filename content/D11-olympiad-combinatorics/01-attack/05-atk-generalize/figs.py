"""The six pictures of D11 1.5, drawn from the volumes in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import SHELF, cheap, used

WOOD = '#b08a5b'
TEXT = {
    'en': dict(
        metres='metres', ours='the encyclopedia of Talbrisk', poor='the cheaper encyclopedia', free='free', out='sticks out', volume='volume', after='after volume number', left='metres free',
        real='what is free', claim='what Alice claims: 1/n', zoom='the right half, larger', end='right end', may='it may take 5 cm', takes='it takes 4 cm', must='20 cm must stay free', least='at least 25 cm are free',
        road=[('So far', 'a hundred volumes fit'), ('Thinner', 'true of both encyclopedias'), ('Something is free', 'perhaps only a hair'), ('At least 1/n', 'a claim with a measure'),
              ('May take, takes', '5 cm of room, a book of 4'), ('Too much', 'the shelf of 1.5 metres')],
        titles=['An empty shelf with marks at 0, 1 and 2 metres. Below it roll four volumes, the first is very thick, and the postman walks behind them',
                'Two shelves of two metres. On the upper one five volumes stand and much is free. On the lower one the fourth volume goes beyond the end',
                'Two rows of dots for one to ten volumes. The blue dots for the free space never lie below the orange dots for 1/n',
                'The end of the shelf. Behind volume 4 are 25 centimetres. The fifth volume is 4 centimetres thick and stands in a room of 5, and 20 stay free',
                'The shelf with chalk marks at 1, 1/2, 1/3, 1/4, 1/5 and 1/6 from the right end. Below, the right half is drawn larger. In each room stands a volume that does not fill it',
                'Six boxes: so far, thinner, something is free, at least 1/n, may take and takes, too much']),
    'vi': dict(
        metres='mét', ours='bộ sách của ông Talbrisk', poor='bộ sách rẻ tiền', free='còn trống', out='thò ra', volume='tập', after='sau tập thứ', left='số mét còn trống',
        real='khoảng còn trống', claim='khẳng định của Alice: 1/n', zoom='nửa bên phải, vẽ to hơn', end='mép phải', may='được phép chiếm 5 cm', takes='thật ra chiếm 4 cm', must='20 cm phải để trống', least='còn trống ít nhất 25 cm',
        road=[('Đến giờ', 'một trăm tập vẫn vừa'), ('Mỏng dần', 'bộ sách nào cũng thế'), ('Còn một khoảng', 'có khi chỉ một sợi tóc'), ('Ít nhất 1/n', 'khẳng định có số đo'),
              ('Được phép, thật ra', 'chỗ 5 cm, sách 4 cm'), ('Đòi quá tay', 'cái kệ một mét rưỡi')],
        titles=['Cái kệ trống có vạch 0, 1 và 2 mét. Bên dưới là bốn tập sách, tập đầu rất dày, bác đưa thư đi phía sau',
                'Hai cái kệ dài hai mét. Kệ trên có năm tập và còn trống nhiều. Kệ dưới, tập thứ tư thò ra khỏi mép phải của kệ',
                'Hai hàng chấm cho một đến mười tập. Chấm xanh chỉ khoảng còn trống không lần nào nằm dưới chấm cam chỉ 1/n',
                'Đoạn cuối của kệ. Sau tập 4 còn 25 xăng-ti-mét. Tập năm dày 4, đứng trong chỗ rộng 5, và còn 20 để trống',
                'Cái kệ với các vạch phấn cách mép phải của kệ 1, 1/2, 1/3, 1/4, 1/5 và 1/6 mét. Bên dưới vẽ to nửa bên phải. Trong mỗi phòng có một tập sách không chiếm hết phòng',
                'Sáu ô: đến giờ, mỏng dần, còn một khoảng, ít nhất 1/n, được phép và thật ra, đòi quá tay']),
}
COLOURS = ('#7d3b46', '#2f6f8f', '#c79a2b', '#4d7c5a', '#6b5b8c', '#b8501e', '#8a7a55')


def shelf(s, x, y, unit, num, names=True):
    s.rect(x, y, SHELF * unit, 12, WOOD, INK, r=0)
    for k in range(5 if names else 0):
        s.line(x + k * unit / 2, y + 12, x + k * unit / 2, y + (22 if k % 2 == 0 else 17), INK, 1.5)
        if k % 2 == 0:
            s.text(x + k * unit / 2, y + 40, k // 2, size=15)


def book(s, x, y, w, h, n):
    """A volume with its back to the reader; (x, y) is the lower left corner."""
    s.rect(x, y - h, w, h, COLOURS[(n - 1) % 7], INK, r=min(3, w / 4))
    if w >= 16:
        s.text(x + w / 2, y - h / 2 + 6, n, '#fff', size=17 if w > 30 else 14, bold=True)


def arrive(t, num):
    s = Sheet(700, 330)
    unit = 300
    shelf(s, 50, 70, unit, num)
    s.text(575, 110, t['metres'], size=15)
    s.line(30, 300, 680, 300, GREY, 1.5)
    x = 50
    for n in (1, 2, 3, 4):
        book(s, x, 300, unit / n ** 2, 128, n)
        x += unit / n ** 2 + 20
    s.add(kit.person('officer', x + 46, 300, 1, -1, 14))
    return s


def both_sets(t, num):
    s = Sheet(700, 400)
    unit, x0 = 290, 40
    for y, total, count, name in ((150, used, 5, t['ours']), (330, cheap, 4, t['poor'])):
        shelf(s, x0, y, unit, num)
        for n in range(1, count + 1):
            a, b = total(n - 1), total(n)
            book(s, x0 + unit * float(a), y, unit * float(b - a), 100, n)
        s.text(x0, y - 112, name, at='start', bold=True)
    a = x0 + unit * float(used(5))
    s.arrow(a + 4, 100, x0 + 2 * unit - 2, 100, ORANGE, 2)
    s.arrow(x0 + 2 * unit - 4, 100, a + 2, 100, ORANGE, 2)
    s.text((a + x0 + 2 * unit) / 2, 90, f"{t['free']}: {num(.536)}", size=15)
    for y in (40, 220):
        s.line(x0 + 2 * unit, y, x0 + 2 * unit, y + 110, ORANGE, 2, dash='6 5')
    s.text(x0 + 2 * unit + 4, 210, t['out'], size=15)
    s.text(350 + 125, 190, t['metres'], size=15)
    s.text(350 + 125, 370, t['metres'], size=15)
    return s


def dots(t, num):
    s = Sheet(700, 360)
    x0, y0, ux, uy = 84, 296, 56, 240
    for k in range(5):
        y = y0 - uy * k / 4
        s.line(x0, y, x0 + 10.4 * ux, y, GREY, 1 if k else 1.8)
        s.text(x0 - 12, y + 5, num(k / 4), at='end', size=15)
    s.text(20, 26, t['left'], at='start', size=15)
    for n in range(1, 11):
        x, a, b = x0 + ux * n, float(SHELF - used(n)), 1 / n
        s.line(x, y0 - uy * a, x, y0 - uy * b, GREY, 1.5)
        s.dot(x, y0 - uy * a, BLUE, 8)
        s.dot(x, y0 - uy * b, ORANGE, 8 if n > 1 else 4.5)
        s.text(x, y0 + 24, n, size=15)
    s.text(x0 + 5.5 * ux, 346, t['after'], size=15)
    s.dot(410, 75, BLUE, 8)
    s.text(426, 80, t['real'], at='start', size=15)
    s.dot(410, 98, ORANGE, 8)
    s.text(426, 103, t['claim'], at='start', size=15)
    return s


def span(s, a, b, y, words, colour=INK):
    s.arrow((a + b) / 2, y, a, y, colour, 2)
    s.arrow((a + b) / 2, y, b, y, colour, 2)
    s.text((a + b) / 2, y - 10, words, size=15)


def fifth(t, num):
    s = Sheet(700, 310)
    cm, x0, y = 20, 150, 210  # one centimetre, the place behind volume 4, the top of the shelf
    s.rect(x0 - 6.25 * cm, y, 31.25 * cm, 14, WOOD, INK, r=0)
    book(s, x0 - 6.25 * cm, y, 6.25 * cm, 110, 4)
    book(s, x0, y, 4 * cm, 110, 5)
    s.rect(x0 + 5 * cm, y - 110, 20 * cm, 110, '#fff', ORANGE, 2, r=0)
    s.text(x0 + 15 * cm, y - 50, t['must'])
    for k in (0, 5, 25):
        s.line(x0 + k * cm, 48, x0 + k * cm, y + (90 if k < 25 else 14), GREY, 1.5, dash='5 4')
    span(s, x0, x0 + 25 * cm, 60, t['least'])
    span(s, x0, x0 + 4 * cm, 250, '')
    s.text(x0 + 5 * cm + 14, 255, t['takes'], at='start', size=15)
    span(s, x0, x0 + 5 * cm, 284, '')
    s.text(x0 + 5 * cm + 14, 289, t['may'], at='start', size=15)
    return s


def rooms(t, num):
    s = Sheet(700, 420)
    x0, unit = 40, 310
    shelf(s, x0, 120, unit, num, False)
    for n in range(1, 8):
        left = 0 if n == 1 else 2 - 1 / (n - 1)
        book(s, x0 + unit * left, 120, unit / n ** 2, 80, n)
    for n in range(1, 8):
        x = x0 + unit * (2 - 1 / n)
        s.line(x, 30, x, 134, ORANGE, 2)
    s.text(x0 + unit, 156, '1', size=15)
    s.text(x0 + 1.5 * unit, 156, '1/2', size=15)
    s.text(690, 156, t['end'], at='end', size=15)
    s.line(x0 + unit, 166, x0, 250, GREY, 1, dash='4 4')
    s.line(x0 + 2 * unit, 166, x0 + 2 * unit, 250, GREY, 1, dash='4 4')
    s.text(x0 + unit, 222, t['zoom'], italic=True, size=15)
    big = 620
    s.rect(x0, 360, big, 12, WOOD, INK, r=0)
    for n in range(2, 8):
        book(s, x0 + big * (1 - 1 / (n - 1)), 360, big / n ** 2, 96, n)
    for n in range(1, 8):
        x = x0 + big * (1 - 1 / n)
        s.line(x, 250, x, 374, ORANGE, 2)
        if n < 6:
            s.text(x, 396, '1' if n == 1 else f'1/{n}', size=15)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((arrive, both_sets, dots, fifth, rooms, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
