"""The six pictures of the workshop of A2 Chapter 5: bowls of beans, a machine with two factors, Number Eight."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CASE, QUARTER, eight, fed, go

THIRD = '#5b8c5a'
ROOM = [BLUE] * 4 + [ORANGE] * 2 + [THIRD] * 2

TEXT = {
    'en': dict(
        pour='pour together', share='share', beat='beat', left='left', right='right', machine='machine 2', after='still hums', dial='dial', rooms=['dials 1 to 4', 'dials 5, 6', 'dials 7, 8'],
        rows=['push on dial 3', 'push on dial 4'], silence='silence', start='push', beats=['beat 1', 'beat 2', 'beat 3'],
        road=[('Press and write', 'one push on each dial'), ('Shortest recipe', 'from the first sums 0'), ('Cut it in factors', 'by division'), ('Rooms', 'one for each part'), ('x − c, all different?', 'if so, it only multiplies'), ('If not', 'S and N, if it splits')],
        titles=['Two bowls with 10 and 4 beans, one heap of 14 beans, two bowls with 7 beans each.',
                'Bars for the beans in two bowls: 32 and 0, 24 and 8, 20 and 12, 18 and 14. A dashed line at 16',
                'The plate of machine 2, and the product of the plates of x − 1 and x − 2 with a single −1',
                'Eight dials in a row show 0 0 1 0 1 0 1 0. The pairs 5, 6 and 7, 8 have their own colours',
                'Six boxes: press and write, the shortest recipe, cut it in factors, rooms, all factors x − c and different, if not',
                'The draughtswoman before a curtain. A push on dial 3 is heard for three beats, one on dial 4 for one']),
    'vi': dict(
        pour='đổ chung', share='chia đều', beat='nhịp', left='trái', right='phải', machine='máy 2', after='vẫn kêu ù ù', dial='mặt số', rooms=['mặt số 1 đến 4', 'mặt số 5, 6', 'mặt số 7, 8'],
        rows=['mặt số 3', 'mặt số 4'], silence='im', start='cú đẩy', beats=['sau 1 nhịp', 'sau 2 nhịp', 'sau 3 nhịp'],
        road=[('Bấm và chép', 'đẩy riêng từng mặt số'), ('Công thức ngắn nhất', 'từ các tổng đầu tiên bằng 0'), ('Tách thành nhân tử', 'bằng phép chia'), ('Các phòng', 'mỗi phần một phòng'), ('x − c, khác nhau cả?', 'nếu có: máy chỉ biết nhân'), ('Nếu không', 'S và N, nếu tách được')],
        titles=['Hai bát có 10 và 4 hạt đậu, một đống 14 hạt, rồi hai bát mỗi bát 7 hạt.',
                'Các cột là số đậu trong hai bát: 32 và 0, 24 và 8, 20 và 12, 18 và 14. Đường đứt nét ở số 16',
                'Ma trận của máy 2, và tích của hai ma trận x − 1 và x − 2 chỉ còn một số −1',
                'Tám mặt số xếp hàng hiện 0 0 1 0 1 0 1 0. Cặp 5, 6 và cặp 7, 8 có màu riêng',
                'Sáu ô: bấm và chép, công thức ngắn nhất, tách thành nhân tử, các phòng, các nhân tử x − c khác nhau cả, nếu không',
                'Bà họa viên đứng trước tấm rèm. Đẩy vào mặt số 3 thì nghe được ba nhịp, vào mặt số 4 thì một nhịp']),
}


def heap(s, x, y, n):
    """n beans that lie on each other, the widest row at the bottom."""
    wide = 4 if n < 12 else 5
    while n > 0:
        row = min(n, wide)
        for k in range(row):
            s.dot(x + 15 * (k - (row - 1) / 2), y, THIRD, 6.5)
        n, y, wide = n - row, y - 13, max(wide - 1, 1)


def bowl(s, x, y, n):
    s.path(f'M {x - 50} {y - 34} C {x - 44} {y + 26}, {x + 44} {y + 26}, {x + 50} {y - 34} Z', SAND, INK, 2)
    heap(s, x, y + 2, n)
    s.text(x, y + 50, str(n), size=20, bold=True)


def bowls(t, num):
    s = Sheet(700, 220)
    s.line(20, 168, 680, 168, GREY, 1.5)
    for x, n in ((70, 10), (182, 4), (518, 7), (630, 7)):
        bowl(s, x, 150, n)
    heap(s, 350, 160, 14)
    s.text(350, 200, '14', size=20, bold=True)
    s.arrow(246, 130, 298, 130, INK, 2.5)
    s.arrow(402, 130, 454, 130, INK, 2.5)
    s.text(272, 88, t['pour'], size=15)
    s.text(428, 88, t['share'], size=15)
    return s


def bars(t, num):
    s = Sheet(700, 320)
    base, unit = 262, 6.75
    for n in range(4):
        for k, v in enumerate(go(QUARTER, (32, 0), n)):
            x, h = 90 + 155 * n + 62 * k, float(v) * unit
            if h:
                s.rect(x, base - h, 54, h, (BLUE, ORANGE)[k], None, 1, 2, .55)
            s.text(x + 27, base - 12, num(float(v), 0), size=17, bold=True)
        s.text(148 + 155 * n, 306, f'{t["beat"]} {n}', size=16)
        s.text(117 + 155 * n, 282, t['left'], BLUE, size=14)
        s.text(179 + 155 * n, 282, t['right'], ORANGE, size=14)
    s.line(60, base, 680, base, INK, 2)
    s.line(60, base - 16 * unit, 680, base - 16 * unit, GREY, 2, '7 6')
    s.text(42, base - 16 * unit + 6, '16', '#666', size=16)
    return s


def two_factors(t, num):
    s = Sheet(700, 250)
    for x, rows, colour in ((70, CASE, BLUE), (460, fed(CASE, [1, 2]), ORANGE)):
        s.matrix(x, 48, [[num(v) for v in row] for row in rows], 50, 44, fill=lambda i, j, rows=rows, colour=colour: (colour, .42 if rows[i][j] else .07))
    s.arrow(262, 118, 432, 118, INK, 3)
    s.text(347, 102, '(x − 1)(x − 2)', size=18, bold=True)
    s.text(150, 28, t['machine'], size=17, bold=True)
    s.text(540, 226, t['after'], ORANGE, size=17, bold=True)
    return s


def dials(t, num):
    s = Sheet(700, 200)
    for i, v in enumerate((0, 0, 1, 0, 1, 0, 1, 0)):
        x = 62 + 80 * i + 8 * ((i >= 4) + (i >= 6))
        s.rect(x - 34, 46, 68, 70, ROOM[i], INK, 1.5, 6, .4 if v else .1)
        s.text(x, 91, str(v), size=28, bold=True)
        s.text(x, 34, str(i + 1), size=16)
    for x, w, name, colour in ((182, 308, 0, BLUE), (430, 148, 1, ORANGE), (598, 148, 2, '#3f6f3e')):
        s.line(x - w / 2, 134, x + w / 2, 134, colour, 3)
        s.text(x, 162, t['rooms'][name], colour, size=16, bold=True)
    return s


def page(t, num):
    s = Sheet(700, 216)
    s.road(t['road'], each=3, w=212)
    return s


def listen(t, num):
    s = Sheet(700, 300)
    s.line(20, 284, 680, 284, GREY, 1.5)
    for k in range(8):
        s.rect(20 + 20 * k, 30, 20, 200, BLUE, '#ffffff', 1.5, 0, .5)
    s.line(12, 28, 190, 28, '#7a5a3a', 6)
    s.add(kit.person(('clara', dict(coat='#446', hair='#222')), 130, 284, 1.25, 1, 20))
    for i, word in enumerate([t['start'], *t['beats']]):
        s.text(372 + 88 * i, 62, word, size=15)
    for k, d in enumerate(((0, 0, 1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0))):
        y = 124 + 84 * k
        s.text(318, y + 6, t['rows'][k], at='end', size=16, bold=True)
        for n in range(4):
            x = 372 + 88 * n
            if any(d):
                for r in (9, 18, 27):
                    s.ring(x, y, r, colour=ORANGE, width=2.5, dash='')
            else:
                s.line(x - 24, y, x + 24, y, GREY, 2)
                if n == 3 or k:
                    s.text(x, y - 12, t['silence'], '#666', size=14)
            d = eight(d)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((bowls, bars, two_factors, dials, page, listen)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
