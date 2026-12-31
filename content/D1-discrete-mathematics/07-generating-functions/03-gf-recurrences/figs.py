"""The seven pictures of D1 7.3, drawn from the lines of sums.py."""
import sys
from itertools import product
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FIRST, PATHS, SECOND, TOWER

sys.path.append(str(Path(__file__).parents[1]))
from washing import key, washing

GREEN, GOLD, RED = '#398d76', '#e3b62f', '#c4573f'
TEXT = {
    'en': dict(
        short='short stone', long='long stone', steps='4 steps', count='5 paths',
        tower='T', double='2xT', rest='T − 2xT',
        poly='Chapter 6:  t² − t − 1', label='on the label:  1 − x − x²', powers=['no t', 't', 't²'], pegs=['peg 0', 'peg 1', 'peg 2'],
        first='first line: 0.724 · 1.618ⁿ', second='second line, drawn 20 times taller', peg='peg',
        places=['gate before', 'gate between', 'gate after'], yes='with a yellow shirt: 5', no='without: 4',
        road=[('A rule', 'card after card'), ('Take away twins', 'little is left'), ('The label', 'one fraction'),
              ('Split by brackets', 'partial fractions'), ('Old friends', 'powers of a number'), ('Card on peg n', 'without a walk')],
        titles=['Five paths of four steps, made of short stones and long stones',
                'Three lines: 0, 1, 3, 7, 15; then 0, 0, 2, 6, 14; and their difference 0, 1, 1, 1, 1',
                'The numbers of t squared minus t minus 1 and of 1 minus x minus x squared stand in opposite order',
                'Two bar charts. The bars of the first line grow from 0.724 to 8.025. The bars of the second line change their sign and get smaller',
                'Twelve pictures with two stones and a gate: three places for the gate and four ways to colour',
                'Nine rows of two shirts in white, blue and yellow. Five rows have a yellow shirt',
                'Six steps: a rule, take away twins, the label, split by brackets, old friends, the card on peg n']),
    'vi': dict(
        short='đá ngắn', long='đá dài', steps='4 bước', count='5 cách lát',
        tower='T', double='2xT', rest='T − 2xT',
        poly='Chương 6:  t² − t − 1', label='trên nhãn:  1 − x − x²', powers=['không có t', 't', 't²'], pegs=['kẹp 0', 'kẹp 1', 'kẹp 2'],
        first='dây thứ nhất: 0,724 · 1,618ⁿ', second='dây thứ hai, vẽ cao gấp 20 lần', peg='kẹp',
        places=['cổng ở trước', 'cổng ở giữa', 'cổng ở sau'], yes='có áo vàng: 5', no='không có: 4',
        road=[('Quy tắc', 'tính từ thẻ trước'), ('Trừ đi bản sao', 'chỉ còn vài thẻ'), ('Cái nhãn', 'một phân số'),
              ('Tách ngoặc', 'phân thức đơn giản'), ('Bạn cũ', 'lũy thừa của một số'), ('Thẻ ở kẹp n', 'không phải đi bộ')],
        titles=['Năm cách lát lối đi bốn bước bằng đá ngắn và đá dài',
                'Ba sợi dây: 0, 1, 3, 7, 15; rồi 0, 0, 2, 6, 14; và hiệu của chúng 0, 1, 1, 1, 1',
                'Các số của t bình trừ t trừ 1 và của 1 trừ x trừ x bình xếp theo thứ tự ngược nhau',
                'Hai biểu đồ cột. Cột của dây thứ nhất tăng từ 0,724 đến 8,025. Cột của dây thứ hai đổi dấu và nhỏ dần',
                'Mười hai hình gồm hai viên đá và một cái cổng: ba chỗ đặt cổng, bốn cách tô màu',
                'Chín hàng hai chiếc áo trắng, xanh, vàng. Năm hàng có áo vàng',
                'Sáu bước: quy tắc, trừ đi bản sao, cái nhãn, tách ngoặc, bạn cũ, thẻ ở kẹp n']),
}


def paths(t, num):
    s = Sheet(700, 300)
    unit = 84
    for k, stones in enumerate(sorted(PATHS, key=len, reverse=True)):
        x, y = 60, 20 + k * 46
        s.rect(x - 8, y - 5, 4 * unit + 16, 40, SAND, None, 0, 4)
        for length in stones:
            s.rect(x + 2, y, length * unit - 4, 30, BLUE if length == 1 else ORANGE, INK, 1.2, 5, .45)
            x += length * unit
    s.arrow(60, 266, 60 + 4 * unit, 266, GREY, 1.6, head=8)
    s.arrow(60 + 4 * unit, 266, 60, 266, GREY, 1.6, head=8)
    s.text(60 + 2 * unit, 288, t['steps'], size=15)
    key(s, 450, 60, BLUE, t['short'], .45)
    key(s, 450, 90, ORANGE, t['long'], .45)
    s.line(450, 160, 610, 160, GREY, 2)
    s.rect(504, 169, 52, 44, '#fff', BLUE, 2.4, 3)
    s.text(530, 199, len(PATHS), bold=True, size=22)
    s.rect(525, 151, 10, 28, '#d8b98a', INK, 1, 2)
    s.text(530, 145, 4, size=15)
    s.text(530, 240, t['count'], size=15)
    return s


def tower(t, num):
    s = Sheet(700, 330)
    line = TOWER[:7]
    lower = [0] + [2 * v for v in line[:6]]
    at = washing(s, 170, 46, line, 68, name=t['tower'], w=44)
    washing(s, 170, 142, lower, 68, name=t['double'], colour=ORANGE, w=44)
    s.line(80, 206, 640, 206, GREY, 1.2)
    washing(s, 170, 252, [a - b for a, b in zip(line, lower, strict=True)], 68, name=t['rest'], colour=GREEN, hot=tuple(range(1, 7)), w=44)
    for k in range(7):
        s.text(at(k), 112, '−', bold=True, size=18)
    return s


def mirror(t, num):
    s = Sheet(700, 280)
    top, low = [-1, -1, 1], [1, -1, -1]
    x = [270, 410, 550]
    s.text(24, 76, t['poly'], at='start', bold=True, size=15)
    s.text(24, 220, t['label'], at='start', bold=True, size=15)
    for k in range(3):
        colour = (GREEN, BLUE, ORANGE)
        s.text(x[k], 40, t['powers'][k], size=15)
        s.cell(x[k] - 28, 52, 56, 38, str(top[k]).replace('-', '−'), colour[2 - k], .28, bold=True)
        s.cell(x[k] - 28, 196, 56, 38, str(low[k]).replace('-', '−'), colour[k], .28, bold=True)
        s.text(x[k], 258, t['pegs'][k], size=15)
        s.arrow(x[k], 94, x[2 - k], 190, GREY, 2)
    return s


def two(t, num):
    s = Sheet(700, 356)
    base, unit, tall = 270, 25, 500
    s.text(180, 28, t['first'], bold=True, size=15)
    s.text(530, 28, t['second'], bold=True, size=15)
    s.line(36, base, 330, base, GREY, 1.5)
    mid = 205
    s.line(376, mid, 684, mid, GREY, 1.5)
    for k in range(6):
        v, w = float(FIRST[k]), float(SECOND[k])
        x, z = 62 + k * 49, 402 + k * 51
        s.rect(x - 17, base - v * unit, 34, v * unit, BLUE, opacity=.8)
        s.text(x, base - v * unit - 8, num(round(v, 3), 3), size=14)
        s.text(x, base + 22, k, size=14)
        h = abs(w) * tall
        s.rect(z - 17, mid - h if w > 0 else mid, 34, h, ORANGE, opacity=.85)
        s.text(z, mid - h - 8 if w > 0 else mid + h + 18, num(round(w, 3), 3), size=14)
        s.text(z, 328, k, size=14)
    s.text(196, base + 44, t['peg'], size=14, italic=True)
    s.text(530, 348, t['peg'], size=14, italic=True)
    return s


def gate(s, x, y):
    s.path(f'M{x - 14} {y + 17}v-22a14 13 0 0 1 28 0v22', stroke=INK, width=3.5)


def gates(t, num):
    s = Sheet(700, 270)
    for g in range(3):
        x0 = 30 + g * 225
        s.text(x0 + 95, 28, t['places'][g], bold=True, size=15)
        for r, colours in enumerate(product((RED, BLUE), repeat=2)):
            y = 66 + r * 52
            s.rect(x0, y - 23, 190, 46, SAND, None, 0, 5)
            row = list(colours)
            row.insert(g, None)
            for k, c in enumerate(row):
                x = x0 + 38 + k * 57
                if c:
                    s.rect(x - 23, y - 14, 46, 28, c, INK, 1.2, 5, .6)
                else:
                    gate(s, x, y)
    return s


def shirt(s, x, y, colour):
    s.path(f'M{x - 9} {y - 14}l9 5l9 -5l13 9l-7 9l-5 -3v17h-20v-17l-5 3l-7 -9z', colour, INK, 1.3)


def rows(t, num):
    s = Sheet(700, 300)
    fills = {'w': '#ffffff', 'b': '#7fb0e0', 'y': GOLD}
    every = [''.join(p) for p in product('wby', repeat=2)]
    for x0, group, words, colour in ((20, [r for r in every if 'y' in r], t['yes'], GOLD), (390, [r for r in every if 'y' not in r], t['no'], GREY)):
        s.text(x0 + 145, 28, words, bold=True)
        for k, r in enumerate(group):
            x, y = x0 + (k % 2) * 150, 46 + (k // 2) * 84
            s.rect(x, y, 138, 72, SAND if colour == GOLD else PALE, None, 0, 6)
            s.line(x + 10, y + 16, x + 128, y + 16, GREY, 2)
            for j, c in enumerate(r):
                shirt(s, x + 42 + j * 54, y + 36, fills[c])
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (paths, tower, mirror, two, gates, rows, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
