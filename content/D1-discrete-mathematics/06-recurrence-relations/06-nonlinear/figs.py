"""The pictures of D1 6.6, drawn from the pages, the bucket, the sorted stones and the slab of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import DIGITS, PAGE, slab

STONE = {'g': '#e4e0d8', 'b': '#7fa8cc'}
WARM = '#f0b98a'
TEXT = {
    'en': dict(
        cover='cover: 2 paths', one='page 1: 4 paths', two='page 2: 16 paths, and one of them', half='a path of page 1', paths='paths', stones='stones', squared='squared', twice='doubled',
        yard='the wall of the yard, 25 metres', next='the next houses', page='page', digits='digits', litre=['1 litre', '2 litres', '3 litres', '4 litres'], evening='evening', paint='paint', water='water',
        rounds=['single stones', 'rows of two', 'rows of four', 'one row of eight'], whole='whole', halves='in halves: 2 · 2 ways', ways='1 + 4 = 5 ways',
        road=[('Each page squares', '2, 4, 16, 256'), ('The tricks fail', 'no power, no mixture'), ('Count the stones', 'they only double'),
              ('Two more names', 'litres, one stone'), ('One more', 'no trick found'), ('Two fences', 'and then one climbs')],
        titles=['Two single squares; four strips of two squares; one strip of four squares, cut in the middle into two strips of page 1',
                'Two lines. Stones 1, 2, 4, 8 with the word doubled, and above them the paths 2, 4, 16, 256 with the word squared',
                'Four bars of 7.8, 15.5, 30.9 and 61.7 metres. The wall of the yard ends at 25 metres',
                'Four buckets with 1, 2, 3 and 4 litres. In each of them one litre is paint',
                'Four rows of eight numbered stones: 6 3 8 1 7 4 2 5, then ordered in pairs, in fours, and as one row from 1 to 8',
                'A slab of four metres: whole, or in two halves, where each half is whole or cut: five ways',
                'Six steps: squaring, tricks that fail, counting stones, two more new names, one more, two fences']),
    'vi': dict(
        cover='bìa: 2 lối', one='trang 1: 4 lối', two='trang 2: 16 lối, đây là một lối', half='một lối của trang 1', paths='số lối', stones='số viên', squared='bình phương', twice='gấp đôi',
        yard='tường sân, 25 mét', next='các nhà bên cạnh', page='trang', digits='chữ số', litre=['1 lít', '2 lít', '3 lít', '4 lít'], evening='tối', paint='sơn', water='nước',
        rounds=['từng viên một', 'dãy hai viên', 'dãy bốn viên', 'một dãy tám viên'], whole='để nguyên', halves='cắt đôi: 2 · 2 cách', ways='1 + 4 = 5 cách',
        road=[('Cứ thế bình phương', '2, 4, 16, 256'), ('Các mẹo đều hỏng', 'lũy thừa, trộn dãy'), ('Đếm số viên', 'chỉ gấp đôi'),
              ('Hai cái tên nữa', 'số lít, một viên'), ('Thêm có một', 'không tìm ra mẹo'), ('Hai hàng rào', 'rồi leo từng bậc')],
        titles=['Hai ô vuông đơn; bốn dải hai ô; một dải bốn ô, cắt ở giữa thành hai dải của trang 1',
                'Hai dòng. Số viên 1, 2, 4, 8 kèm chữ gấp đôi, phía trên là số lối 2, 4, 16, 256 kèm chữ bình phương',
                'Bốn thanh dài 7,8; 15,5; 30,9 và 61,7 mét. Tường sân hết ở mét thứ 25',
                'Bốn chiếc thùng có 1, 2, 3 và 4 lít. Thùng nào cũng có một lít sơn',
                'Bốn dãy tám viên đá có số: 6 3 8 1 7 4 2 5, rồi đúng thứ tự từng đôi, từng bốn viên, và cả dãy từ 1 đến 8',
                'Phiến đá bốn mét: để nguyên, hoặc cắt làm hai nửa, mỗi nửa để nguyên hoặc cắt: năm cách',
                'Sáu chặng: bình phương, các mẹo hỏng, đếm số viên, hai cái tên nữa, thêm một, hai hàng rào']),
}


def strip(s, x, y, colours, k=34):
    for i, c in enumerate(colours):
        s.rect(x + i * k, y, k - 2, k - 2, STONE[c], INK, 1.4, r=4)


def cover(t, num):
    s = Sheet(700, 262)
    s.text(90, 30, t['cover'], bold=True)
    strip(s, 50, 50, 'g')
    strip(s, 98, 50, 'b')
    s.text(420, 30, t['one'], bold=True)
    for i, c in enumerate(('gg', 'gb', 'bg', 'bb')):
        strip(s, 262 + i * 84, 50, c)
    s.text(350, 138, t['two'], bold=True)
    strip(s, 250, 158, 'gb', 48)
    strip(s, 354, 158, 'bb', 48)
    s.line(349, 148, 349, 216, ORANGE, 4)
    s.text(238, 188, t['half'], at='end')
    s.text(462, 188, t['half'], at='start')
    s.text(350, 244, f'4 · 4 = {PAGE[2]}')
    return s


def twice(t, num):
    s = Sheet(700, 226)
    for y, name in ((56, t['paths']), (170, t['stones'])):
        s.text(24, y + 6, name, at='start', bold=True)
    for i in range(4):
        x = 150 + i * 150
        s.dot(x, 56, WARM, 29)
        s.text(x, 63, str(PAGE[i]), size=20, bold=True)
        s.dot(x, 170, STONE['b'], 25)
        s.text(x, 177, str(2**i), size=20, bold=True)
        s.line(x, 142, x, 90, GREY, 2, '5 4')
        if i < 3:
            s.arrow(x + 33, 56, x + 116, 56, ORANGE)
            s.text(x + 75, 34, t['squared'], size=14)
            s.arrow(x + 33, 170, x + 116, 170, BLUE)
            s.text(x + 75, 194, t['twice'], size=14)
    return s


def wall(t, num):
    s, k, x0 = Sheet(700, 292), 8.4, 128
    end = x0 + 25 * k
    s.rect(x0, 40, 25 * k, 200, '#f3ede1', None)
    s.text((x0 + end) / 2, 28, t['yard'], size=15)
    s.text(end + 160, 28, t['next'], size=15)
    for i, n in enumerate(range(8, 12)):
        y, w = 56 + i * 46, DIGITS[n] * .1 * k
        s.text(x0 - 12, y + 21, f"{t['page']} {n}", at='end')
        s.rect(x0, y, min(w, 25 * k), 30, STONE['b'], INK, 1.3)
        if w > 25 * k:
            s.rect(end, y, w - 25 * k, 30, WARM, INK, 1.3)
        s.text(x0 + (w if n == 8 else 0) + 10, y + 21, f"{DIGITS[n]} {t['digits']}", at='start', size=15)
    s.line(end, 40, end, 244, ORANGE, 4)
    for v in (0, 25, 50):
        s.text(x0 + v * k, 270, f'{v} m')
    return s


def bucket(t, num):
    s, k = Sheet(700, 258), 40
    for i in range(4):
        x, top = 60 + i * 160, 196 - (i + 1) * k
        s.rect(x, 196 - k, 100, k, ORANGE, None)
        s.text(x + 50, 196 - k / 2 + 6, t['paint'], colour='#ffffff', bold=True)
        for j in range(i):
            s.rect(x, 196 - (j + 2) * k, 100, k, STONE['b'] if j % 2 else '#a9c6e4', None)
            s.text(x + 50, 196 - (j + 1.5) * k + 6, t['water'], size=15)
        s.line(x, 22, x, 196, INK, 3)
        s.line(x + 100, 22, x + 100, 196, INK, 3)
        s.line(x - 1.5, 196, x + 101.5, 196, INK, 3)
        s.line(x, top, x + 100, top, INK, 1.5)
        s.text(x + 50, 222, t['litre'][i], bold=True)
        s.text(x + 50, 244, f"{t['evening']} {i}", size=15)
    return s


def sorted_rows(t, num):
    s, k, row = Sheet(700, 294), 52, [6, 3, 8, 1, 7, 4, 2, 5]
    for r in range(4):
        n, y = 2**r, 20 + r * 72
        parts = [sorted(row[i:i + n]) for i in range(0, 8, n)]
        s.text(20, y + 27, t['rounds'][r], at='start')
        for p, part in enumerate(parts):
            for i, v in enumerate(part):
                x = 190 + (p * n + i) * (k + 6) + (0 if n == 8 else 4 * p * (n > 1))
                s.rect(x, y, k, 40, SAND if r == 0 else STONE['b'] if p % 2 else WARM, INK, 1.4, r=4)
                s.text(x + k / 2, y + 27, str(v), size=19, bold=True)
        if r < 3:
            s.arrow(420, y + 45, 420, y + 67, GREY)
    return s


def cuts(t, num):
    s, k = Sheet(700, 262), 52
    ways = sorted(slab(4), key=lambda p: (len(p), p))
    places = [(40, 60)] + [(400, 40 + i * 48) for i in range(4)]
    for (x, y), way in zip(places, ways, strict=True):
        for part in way:
            s.rect(x, y, part * k - 3, 34, WARM if part == 4 else STONE['b'] if part == 2 else STONE['g'], INK, 1.5, r=4)
            s.text(x + part * k / 2 - 1, y + 23, str(part))
            x += part * k
    s.text(40 + 2 * k, 26, t['whole'], bold=True)
    s.text(400 + 2 * k, 26, t['halves'], bold=True)
    s.line(400 + 2 * k - 1.5, 34, 400 + 2 * k - 1.5, 222, ORANGE, 2.5, '6 4')
    s.text(40 + 2 * k, 170, t['ways'], size=20)
    return s


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((cover, twice, wall, bucket, sorted_rows, cuts, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
