"""The six pictures of A2 5.4: a framed line, a number that is no plate, and a table that cancels."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLATES, RECIPE, SQUARE, TRACE_LINE, A

TEXT = {
    'en': dict(
        line='det(AI − A) = det 0 = 0', number='one number', plate='A² − 5A − 2I, four entries', says='the line', hears='the hummer', trace='the second line, with the trace', hum='2A − 5I hums',
        lines=['x² line', 'x line', 'last line'], total='sum', before='in 5.3', now='now', dials='dials', need='plates at most',
        powers='power', na='times A', ni='times I', back='one beat back', forward='more beats',
        start='the plate A', frame='put A into the determinant', breaks='number, not plate', partner='adjugate', match='compare the powers', cancel='multiply by A², A, I and add', end='(A) = 0',
        titles=['Oliver holds a framed blackboard with one line on it. The draughtswoman stands beside a table with a machine',
                'On the left one cell with 0. On the right a plate with four entries 0. Below, the plate −3, 4, 6, 3, which hums',
                'Three lines with A squared and A times B nought, each once with plus and once with minus, and the sum 0',
                'Bars for 2, 3, 5 and 10 dials: 5, 10, 26 and 101 plates against 3, 4, 6 and 11',
                'A table: the powers of A from minus one to three as numbers of A and of I',
                'Two ways from the plate A to the result. The short one is broken, the long one goes through three boxes']),
    'vi': dict(
        line='det(AI − A) = det 0 = 0', number='một con số', plate='A² − 5A − 2I, bốn ô', says='dòng chữ', hears='hộp ù', trace='dòng thứ hai, dùng vết', hum='2A − 5I kêu ù ù',
        lines=['dòng của x²', 'dòng của x', 'dòng cuối'], total='tổng', before='theo mục 5.3', now='bây giờ', dials='mặt số', need='số ma trận chắc chắn là đủ',
        powers='lũy thừa', na='số lần A', ni='số lần I', back='lùi một nhịp', forward='thêm nhịp',
        start='ma trận A', frame='thế A vào định thức', breaks='ra số, không ra ma trận', partner='ma trận phụ hợp', match='so từng lũy thừa', cancel='nhân với A², A, I rồi cộng', end='(A) = 0',
        titles=['Oliver cầm tấm bảng đóng khung có một dòng chữ. Bà họa viên đứng cạnh chiếc bàn có cỗ máy',
                'Bên trái là một ô số 0. Bên phải là ma trận bốn ô đều bằng 0. Bên dưới là ma trận −3, 4, 6, 3 còn kêu ù ù',
                'Ba dòng có A bình phương và A nhân B không, mỗi thứ một lần cộng một lần trừ, tổng bằng 0',
                'Các cột cho 2, 3, 5 và 10 mặt số: 5, 10, 26 và 101 ma trận so với 3, 4, 6 và 11',
                'Một bảng: các lũy thừa của A từ trừ một đến ba, viết theo số lần A và số lần I',
                'Hai con đường từ ma trận A đến kết quả. Đường ngắn bị gãy, đường dài đi qua ba ô']),
}


def plate(s, x, y, rows, num, colour=BLUE, w=46, h=36):
    return s.matrix(x, y, [[num(v) for v in row] for row in rows], w, h, fill=lambda i, j: (colour, .3 if rows[i][j] else .08))


def scene(t, num):
    s = Sheet(700, 300)
    s.line(20, 280, 680, 280, GREY, 1.5)
    s.rect(70, 30, 300, 90, '#2f4a3f', '#d9a41c', 10, 4)
    s.text(220, 82, t['line'], '#ffffff')
    s.add(kit.person('oliver', 220, 280, 1.15, 1, 80))
    s.line(235, 162, 238, 130, '#2f6f8f', 9)
    s.line(208, 192, 192, 130, '#2f6f8f', 9)
    s.dot(192, 126, '#f0c8a0', 5)
    s.dot(238, 126, '#f0c8a0', 5)
    s.add(kit.person(('clara', dict(coat='#446', hair='#222')), 420, 280, 1.1, -1, 20))
    s.line(368, 176, 368, 148, INK, 3)
    s.line(362, 148, 374, 148, INK, 3)
    s.rect(490, 206, 180, 12, '#b58a5a', INK, 1.5)
    for x in (502, 646):
        s.rect(x, 218, 11, 62, '#b58a5a', INK, 1.5)
    s.rect(512, 96, 136, 110, SAND, INK, 2, 8)
    plate(s, 532, 108, A, num)
    return s


def number_or_plate(t, num):
    s = Sheet(700, 350)
    s.text(150, 32, t['says'], size=17, bold=True)
    s.text(470, 32, t['hears'], size=17, bold=True)
    s.cell(127, 72, 46, 36, '0', GREY, .3, bold=True)
    s.text(150, 158, t['number'], size=16)
    plate(s, 421, 52, [[0, 0], [0, 0]], num)
    s.text(470, 158, t['plate'], size=16)
    s.text(300, 98, '≠', ORANGE, size=34, bold=True)
    s.line(40, 184, 660, 184, PALE, 2)
    s.text(150, 220, t['trace'], size=16)
    s.cell(127, 248, 46, 36, '0', GREY, .3, bold=True)
    plate(s, 421, 228, TRACE_LINE, num, ORANGE)
    s.text(300, 274, '≠', ORANGE, size=34, bold=True)
    s.text(470, 334, t['hum'], size=16)
    return s


def cancel(t, num):
    s = Sheet(700, 290)
    for i, (word, left, right) in enumerate(zip(t['lines'], (('+ A²', None), ('− A²', '+ AB₀'), (None, '− AB₀')), ('A²', '− 5A', '− 2I'), strict=True)):
        y = 24 + 62 * i
        s.text(36, y + 28, word, at='start', size=16)
        if left[0]:
            s.cell(170, y, 110, 42, left[0], BLUE, .3, bold=True)
        if left[1]:
            s.cell(300, y, 110, 42, left[1], ORANGE, .35, bold=True)
        s.text(460, y + 28, '=', size=20)
        s.cell(510, y, 120, 42, right, GREY, .2, bold=True)
    s.line(225, 68, 225, 84, BLUE, 3)
    s.line(355, 130, 355, 146, ORANGE, 3)
    s.line(36, 212, 650, 212, INK, 1.5)
    s.text(36, 250, t['total'], at='start', size=16, bold=True)
    for x in (225, 355):
        s.text(x, 250, '0', size=20, bold=True)
    s.text(460, 250, '=', size=20)
    s.text(570, 250, 'A² − 5A − 2I', size=17, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 340)
    s.text(36, 30, t['need'], at='start', size=16)
    base, scale = 280, 2.2
    for g in (0, 25, 50, 75, 100):
        s.line(70, base - g * scale, 560, base - g * scale, PALE, 1.5)
        s.text(60, base - g * scale + 5, num(g), at='end', size=14)
    for k, (n, (old, new)) in enumerate(PLATES.items()):
        x = 100 + 118 * k
        for dx, v, colour in ((0, old, GREY), (42, new, ORANGE)):
            s.rect(x + dx, base - v * scale, 38, v * scale, colour, opacity=.8)
            s.text(x + dx + 19, base - v * scale - 6, num(v), size=15, bold=True)
        s.text(x + 40, 302, num(n), size=16)
    s.text(315, 328, t['dials'], size=15)
    for y, word, colour in ((120, t['before'], GREY), (150, t['now'], ORANGE)):
        s.rect(575, y - 13, 16, 16, colour, opacity=.8)
        s.text(598, y, word, at='start', size=14)
    return s


def powers(t, num):
    s = Sheet(700, 330)
    s.text(150, 30, t['powers'], size=16)
    s.text(300, 30, t['na'], size=16)
    s.text(450, 30, t['ni'], size=16)
    rows = (('A⁻¹', .5, -2.5), ('I', 0, 1), ('A', 1, 0), ('A²', -RECIPE[1], -RECIPE[0]), ('A³', 27, 10))
    for i, (name, a, b) in enumerate(rows):
        y = 46 + 54 * i
        s.text(150, y + 28, name, size=20, bold=True)
        s.cell(245, y, 110, 42, num(a), ORANGE, .35 if a else .08)
        s.cell(395, y, 110, 42, num(b), BLUE, .3 if b else .08)
    s.arrow(540, 120, 540, 70, GREY, 2.5)
    s.text(552, 100, t['back'], at='start', size=15)
    s.arrow(540, 180, 540, 300, GREY, 2.5)
    s.text(552, 245, t['forward'], at='start', size=15)
    return s


def ways(t, num):
    s = Sheet(700, 300)

    def box(x, y, w, word, fill=SAND, stroke=INK):
        s.rect(x, y, w, 56, fill, stroke, 2, 8)
        s.text(x + w / 2, y + 34, word, size=15, bold=True)
    box(20, 122, 130, t['start'])
    box(570, 122, 110, '')
    s.text(590, 156, 'χ', at='start', size=15, bold=True)
    s.text(599, 160, 'A', at='start', size=10, bold=True)
    s.text(608, 156, t['end'], at='start', size=15, bold=True)
    s.line(150, 138, 264, 74, ORANGE, 3, '8 7')
    s.line(466, 74, 566, 138, ORANGE, 3, '8 7')
    s.text(365, 34, t['frame'], size=16)
    s.text(365, 74, t['breaks'], ORANGE, size=16, bold=True)
    s.line(338, 46, 352, 58, ORANGE, 3)
    s.line(352, 46, 338, 58, ORANGE, 3)
    s.arrow(85, 180, 85, 212, INK, 2.5)
    box(20, 214, 140, t['partner'])
    s.arrow(162, 242, 206, 242, INK, 2.5)
    box(208, 214, 170, t['match'])
    s.arrow(380, 242, 424, 242, INK, 2.5)
    box(426, 214, 254, t['cancel'])
    s.arrow(625, 212, 625, 180, INK, 2.5)
    return s


def draw(lang, t, num):
    assert SQUARE == [[7, 10], [15, 22]]
    for i, picture in enumerate((scene, number_or_plate, cancel, bars, powers, ways)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
