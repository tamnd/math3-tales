"""The seven pictures of A1 2.7, drawn from the counts of the steps."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import back, fill, first, total

GREEN = '#4c8a5a'
TEXT = {
    'en': dict(
        eq='equations', elim='elimination', back='back substitution', steps='steps', small='n = 10', twice='n = 20', times='8 times the tiles',
        start='before', hub1='middle first', hub2='middle last', places='places', oliver='Oliver: no swap', alice='Alice: swap first', mult='multiplier', gone='y = 1, x = 0: wrong',
        keep='y = 1, x = 1: right', three='three digits', old='number from the start', new='number that came in', steep='steep crossing', flat='nearly parallel',
        shift='broken line: the blue line after the same small shift', first='crossing before', later='crossing after',
        road=[('Count', '2/3 n³ steps'), ('Double', '8 times the steps'), ('New right side', 'keep the multipliers'),
              ('Noughts', 'choose the order'), ('Pivot', 'the largest of the column'), ('Lines', 'not nearly parallel')],
        titles=['Two bars: 805 steps for 10 equations and 5,910 steps for 20 equations',
                'Nine square layers of tiles, 9 by 9 at the bottom and one tile at the top',
                'A small cube, and a cube of double size that is made of eight small ones',
                'A star of six houses and three tables: before, middle first with 36 filled places, middle last with 16',
                'With the multiplier 10,000 the second row becomes −10,000 y = −10,000; with the multiplier 0.0001 it becomes 1.00 y = 1.00',
                'Two steep lines and two nearly parallel lines, each with one line shifted',
                'Six boxes: count, double, new right side, noughts, pivot, lines']),
    'vi': dict(
        eq='phương trình', elim='khử', back='thế ngược', steps='bước', small='n = 10', twice='n = 20', times='gấp 8 lần số gạch',
        start='trước khi khử', hub1='nhà giữa trước', hub2='nhà giữa sau cùng', places='ô', oliver='Oliver: không đổi hàng', alice='Alice: đổi hàng trước', mult='số nhân',
        gone='y = 1, x = 0: sai', keep='y = 1, x = 1: đúng', three='ba chữ số', old='số có từ đầu', new='số mới chen vào', steep='cắt nhau dốc', flat='gần song song',
        shift='nét đứt: đường xanh sau cùng một xê dịch nhỏ', first='điểm cắt lúc trước', later='điểm cắt lúc sau',
        road=[('Đếm', '2/3 n³ bước'), ('Gấp đôi', 'gấp 8 lần số bước'), ('Vế phải mới', 'giữ lại số nhân'),
              ('Số không', 'chọn thứ tự'), ('Phần tử trụ', 'số lớn nhất của cột'), ('Hai đường', 'đừng gần song song')],
        titles=['Hai thanh: 805 bước cho 10 phương trình và 5.910 bước cho 20 phương trình',
                'Chín lớp gạch vuông, dưới cùng 9 nhân 9, trên cùng một viên',
                'Một khối nhỏ và một khối lớn gấp đôi, ghép từ tám khối nhỏ',
                'Ngôi sao sáu nhà và ba bảng: trước khi khử, khử nhà giữa trước thì 36 ô có số, để sau cùng thì 16 ô',
                'Số nhân 10.000 làm hàng hai thành −10.000 y = −10.000; số nhân 0,0001 làm hàng hai thành 1,00 y = 1,00',
                'Hai đường cắt nhau dốc và hai đường gần song song, mỗi hình có một đường bị xê dịch',
                'Sáu ô: đếm, gấp đôi, vế phải mới, số không, phần tử trụ, hai đường']),
}


def big(value, t):
    """5,910 in English and 5.910 in Vietnamese."""
    return f"{value:,}" if t["eq"] == "equations" else f"{value:,}".replace(",", ".")


def bars(t, num):
    s = Sheet(700, 210)
    k = 560 / total(20)
    for y, n in ((42, 10), (118, 20)):
        s.text(30, y - 10, f"{n} {t['eq']}", at='start', bold=True)
        s.rect(30, y, first(n) * k, 32, BLUE, opacity=.75)
        s.rect(30 + first(n) * k, y, back(n) * k, 32, ORANGE, opacity=.9)
        s.text(30 + total(n) * k + 10, y + 22, big(total(n), t), at='start', bold=True)
    for x, colour, word in ((30, BLUE, t['elim']), (190, ORANGE, t['back'])):
        s.rect(x, 176, 18, 18, colour, opacity=.8, r=3)
        s.text(x + 26, 190, word, at='start', size=15)
    s.text(600, 190, t['steps'], size=15)
    return s


def slab(s, x, y, n, side, tall, colours):
    """A square layer of n by n tiles. (x, y) is the middle of its top face. It is drawn from above and in front."""
    ux, uy = side * .87, side * .42
    top = [(x, y - n * uy), (x + n * ux, y), (x, y + n * uy), (x - n * ux, y)]
    s.poly([top[3], top[2], (top[2][0], top[2][1] + tall), (top[3][0], top[3][1] + tall)], colours[1], INK, 1)
    s.poly([top[1], top[2], (top[2][0], top[2][1] + tall), (top[1][0], top[1][1] + tall)], colours[2], INK, 1)
    s.poly(top, colours[0], INK, 1.2)
    for k in range(1, n):
        s.line(x - k * ux, y - (n - k) * uy, x + (n - k) * ux, y + k * uy, INK, .6)
        s.line(x + k * ux, y - (n - k) * uy, x - (n - k) * ux, y + k * uy, INK, .6)


BLUES, SANDS = ('#a9c8ea', '#5f93cd', '#3f78ba'), ('#f3e3c3', '#d9b97c', '#c39d56')


def tower(t, num):
    s = Sheet(700, 318)
    for n in range(9, 0, -1):
        y = 188 - (9 - n) * 20
        slab(s, 250, y, n, 26, 20, BLUES if n % 2 else SANDS)
        s.line(250 + n * 26 * .87 + 6, y + 8, 500, y + 8, GREY, 1, '3 4')
        s.text(510, y + 13, f'{n} × {n} = {n * n}', at='start', size=15, bold=n == 9)
    return s


def cube(s, x, y, side, parts, colours):
    """A cube in slanted view. (x, y) is the front corner at the top."""
    ux, uy = side * .87, side * .42
    s.poly([(x, y), (x + ux, y - uy), (x, y - 2 * uy), (x - ux, y - uy)], colours[0], INK, 1.5)
    s.poly([(x, y), (x - ux, y - uy), (x - ux, y - uy + side), (x, y + side)], colours[1], INK, 1.5)
    s.poly([(x, y), (x + ux, y - uy), (x + ux, y - uy + side), (x, y + side)], colours[2], INK, 1.5)
    for k in range(1, parts):
        q = k / parts
        for way in (-1, 1):
            s.line(x + way * ux * q, y - uy * q, x + way * ux * q, y - uy * q + side, INK, 1.2)
            s.line(x, y + side * q, x + way * ux, y - uy + side * q, INK, 1.2)
            s.line(x + way * ux * q, y - uy * q, x + way * ux * q - way * ux, y - uy * q - uy, INK, 1.2)


def doubled(t, num):
    s = Sheet(700, 330)
    cube(s, 120, 213, 75, 1, BLUES)
    s.text(120, 316, t['small'], bold=True)
    s.arrow(215, 190, 385, 190, INK, 2.5)
    cube(s, 540, 138, 150, 2, BLUES)
    s.text(540, 316, t['twice'], bold=True)
    s.text(300, 172, '2 · 2 · 2 = 8', bold=True)
    s.text(300, 218, t['times'], size=15)
    return s


def star(t, num):
    s = Sheet(700, 285)
    n = 6
    for x, y in ((90, 38), (158, 88), (132, 170), (48, 170), (22, 88)):
        s.line(90, 110, x, y, GREY, 2.5)
        s.dot(x, y, BLUE, 9)
    s.dot(90, 110, INK, 11)
    for x, colour, word in ((215, BLUE, t['old']), (445, ORANGE, t['new'])):
        s.rect(x, 256, 18, 18, colour, opacity=.75, r=3)
        s.text(x + 26, 270, word, at='start', size=15)
    side = 24
    for x0, hub, after, word in ((215, True, False, t['start']), (375, True, True, t['hub1']), (535, False, True, t['hub2'])):
        middle = 0 if hub else n - 1
        done = fill(n, hub)[2]
        for i in range(n):
            for j in range(n):
                old = i == j or middle in (i, j)
                s.rect(x0 + j * side, 38 + i * side, side - 2, side - 2, BLUE if old else ORANGE if after and done[i][j] else PALE, GREY, .6, opacity=.75 if old or done[i][j] else 1)
        s.text(x0 + 71, 212, word, bold=True, size=15)
        s.text(x0 + 71, 236, f"{fill(n, hub)[1 if after else 0]} {t['places']}", size=15)
    return s


def digits(t, num):
    s = Sheet(700, 270)
    small = num(.0001, 4)
    for x, word, rows, m, line, after, hint, colour in (
            (20, t['oliver'], ([small, '1', '1'], ['1', '1', '2']), big(10000, t), f'−{big(9999, t)} y = −{big(9998, t)}', f'−{big(10000, t)} y = −{big(10000, t)}', t['gone'], ORANGE),
            (370, t['alice'], (['1', '1', '2'], [small, '1', '1']), small, f'{num(.9999, 4)} y = {num(.9998, 4)}', f'{num(1, 2)} y = {num(1, 2)}', t['keep'], GREEN)):
        s.text(x + 155, 26, word, bold=True)
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                s.cell(x + 60 + j * 66 + (8 if j == 2 else 0), 44 + i * 40, 62, 36, v, *((colour, .35) if i == j == 0 else (SAND, 1)))
        s.line(x + 60 + 2 * 66 + 2, 42, x + 60 + 2 * 66 + 2, 122, INK, 1.5)
        s.text(x + 155, 152, f"{t['mult']}: {m}", size=15)
        s.text(x + 155, 184, line, size=17)
        s.text(x + 155, 214, f"{t['three']}: {after}", size=15)
        s.text(x + 155, 246, hint, size=17, bold=True)
    s.line(350, 20, 350, 250, GREY, 1, '4 5')
    return s


def lines(t, num):
    s = Sheet(700, 330)
    s.line(40, 288, 84, 288, BLUE, 2, '7 5')
    s.text(94, 293, t['shift'], at='start', size=15)
    s.dot(47, 314, INK, 6)
    s.text(62, 319, t['first'], at='start', size=15)
    s.dot(247, 314, ORANGE, 7)
    s.text(262, 319, t['later'], at='start', size=15)
    for x0, slopes, move, word in ((20, (-1, .7), 14, t['steep']), (370, (-.42, -.26), 14, t['flat'])):
        a, b = slopes
        cx, cy, half = x0 + 155, 140, 145
        reach = min(half, 105 / max(abs(a), abs(b)))
        def at(slope, x, up=0, cx=cx, cy=cy):
            return cx + x, cy - slope * x - up

        s.line(*at(a, -reach), *at(a, reach), INK, 2.5)
        s.line(*at(b, -reach), *at(b, reach), BLUE, 2.5)
        s.line(*at(b, -reach, move), *at(b, reach, move), BLUE, 2, '7 5')
        s.dot(cx, cy, INK, 6)
        s.dot(*at(a, move / (a - b)), ORANGE, 7)
        s.text(cx, 26, word, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = [bars, tower, doubled, star, digits, lines, way]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
