"""The six pictures of F1 10.7, drawn from the keys of the tale. Houses of the east are square, houses of the west are round."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CHAINS, chain, opens

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets = H['box'], H['sheets']

TEXT = {
    'en': dict(
        E='E', W='W', east='east', west='west', right='good cut', wrong='bad cut', alone='alone',
        kinds=['begins in the east', 'begins in the west', 'no beginning', 'ring'], full='with ends', open='without ends', half='half as long',
        a=('One key in each house', 'one way forward'), b=('No two for one door', 'at most one way back'), c=('Chains', 'each house is in one of them'), d=('Cut into pairs', 'from the first house'),
        e=('The gate is open', 'both have the same size'),
        titles=['Two pairs of rows. On the left arrows from the houses in the east to even numbers in the west, on the right the same from west to east',
                'A ring of two houses and four rows of houses joined by arrows',
                'The chain East 1, West 2, East 4, West 8 twice. Once it is cut from the first house, once the first house is left over',
                'Four chains: one begins with a square, one with a circle, one has dots on both sides, one is a ring. Frames join two houses each',
                'A ribbon from 0 to 1 with full end points, and lines to the part from one quarter to three quarters of a ribbon with empty end points',
                'Boxes: the two rules about the keys give chains, the chains give pairs, and the pairs open the gate']),
    'vi': dict(
        E='Đ', W='T', east='bên đông', west='bên tây', right='cắt đúng', wrong='cắt sai', alone='lẻ loi',
        kinds=['bắt đầu bên đông', 'bắt đầu bên tây', 'không có nhà đầu', 'vòng kín'], full='có điểm mút', open='không điểm mút', half='thu còn một nửa',
        a=('Mỗi nhà một chìa', 'một lối đi tiếp'), b=('Không hai chìa một cửa', 'không quá một lối quay lui'), c=('Các chuỗi', 'mỗi nhà thuộc một chuỗi'), d=('Cắt thành từng cặp', 'từ nhà đầu tiên'),
        e=('Cổng mở', 'hai bên cùng cỡ'),
        titles=['Hai cặp hàng nhà. Bên trái là mũi tên từ các nhà bên đông đến các số chẵn bên tây, bên phải là từ bên tây sang bên đông',
                'Một vòng kín gồm hai nhà và bốn hàng nhà nối nhau bằng mũi tên',
                'Chuỗi Đông 1, Tây 2, Đông 4, Tây 8 vẽ hai lần. Một lần cắt từ nhà đầu tiên, một lần nhà đầu tiên bị thừa ra',
                'Bốn chuỗi: một chuỗi bắt đầu bằng ô vuông, một chuỗi bắt đầu bằng hình tròn, một chuỗi có dấu chấm ở hai đầu, một chuỗi là vòng kín. Mỗi khung chứa hai nhà',
                'Một dải ruy băng từ 0 đến 1 có hai điểm mút đặc, các đoạn nối đến phần từ một phần tư đến ba phần tư của dải có hai điểm mút rỗng',
                'Các ô: hai điều về chìa khóa cho các chuỗi, các chuỗi cho các cặp, các cặp mở được cổng']),
}


def house(s, t, x, y, h, r=20, size=15, words=None):
    side, n = h
    if side == 'E':
        s.rect(x - r, y - r, 2 * r, 2 * r, '#dfeaf6', BLUE, 2, r=3)
    else:
        s.dot(x, y, '#fdeedd', r)
        s.ring(x, y, r, colour=ORANGE, width=2, dash='')
    s.text(x, y + 5, f'{t[side]}{n}' if words is None else words, size=size, bold=True)


def keys(t, num):
    s = Sheet(700, 300)
    for k, side in enumerate('EW'):
        x0 = 28 + k * 344
        top, low = ('E', 'W') if side == 'E' else ('W', 'E')
        names = {'E': t['east'], 'W': t['west']}
        s.text(x0 + 140, 24, names[top], bold=True)
        s.text(x0 + 140, 290, names[low], bold=True)
        for n in range(8):
            if n < 4:
                s.arrow(x0 + 40 * n, 76, x0 + 40 * opens((top, n))[1], 218, GREY, 2)
            else:
                s.line(x0 + 40 * n, 76, x0 + 40 * n + 40 * n * 22 / 142, 98, GREY, 2)
            house(s, t, x0 + 40 * n, 58, (top, n), 16, words=n)
            house(s, t, x0 + 40 * n, 240, (low, n), 16, words=n)
    return s


def chains(t, num):
    s = Sheet(700, 370)
    x = 130
    house(s, t, x, 44, ('E', 0))
    house(s, t, x + 120, 44, ('W', 0))
    s.arrow(x + 22, 36, x + 98, 36, GREY, 2)
    s.arrow(x + 98, 52, x + 22, 52, GREY, 2)
    s.text(x + 170, 49, t['kinds'][3], at='start', size=15)
    for i, row in enumerate(CHAINS):
        y = 114 + i * 66
        for k, h in enumerate(row):
            if k + 1 < len(row):
                s.arrow(x + 120 * k + 22, y, x + 120 * (k + 1) - 23, y, GREY, 2)
            house(s, t, x + 120 * k, y, h)
        s.arrow(x + 120 * 4 + 22, y, x + 120 * 4 + 54, y, GREY, 2)
        s.text(x + 120 * 4 + 72, y + 4, '. . .', bold=True)

    return s


def frame(s, x, y, w):
    s.rect(x - 32, y - 32, w + 64, 64, '#eceef1', GREY, 1.6, r=12)


def cuts(t, num):
    s = Sheet(700, 230)
    row = chain(('E', 1), 6)
    for y, first, word in ((60, 0, 'right'), (164, 1, 'wrong')):
        s.text(120, y + 5, t[word], at='end', bold=True)
        xs = [180 + 84 * k for k in range(6)]
        for k in range(first, 5, 2):
            frame(s, xs[k], y, 84)
        for k, h in enumerate(row):
            if k < 5:
                s.arrow(xs[k] + 22, y, xs[k + 1] - 23, y, INK, 2)
            house(s, t, xs[k], y, h)
        s.text(662, y + 4, '. . .', bold=True)
    s.text(180, 212, t['alone'], ORANGE, size=15, bold=True)
    return s


def kinds(t, num):
    s = Sheet(700, 350)
    for i, name in enumerate(t['kinds']):
        y = 44 + i * 86
        s.text(170, y + 5, name, at='end', bold=True, size=15)
        first = 'EWEE'[i]
        other = 'W' if first == 'E' else 'E'
        n = 2 if i == 3 else 6
        x0 = 278 if i == 2 else 230
        n = 5 if i == 2 else n
        xs = [x0 + 76 * k for k in range(n)]
        if i == 2:
            xs = [x0 + 72 * k for k in range(4)]
            n = 4
        for k in range(0, n, 2):
            s.rect(xs[k] - 27, y - 29, xs[1] - xs[0] + 54, 58, '#eceef1', GREY, 1.6, r=12)
        for k in range(n):
            if k + 1 < n and i < 3:
                s.arrow(xs[k] + 19, y, xs[k + 1] - 20, y, INK, 2)
            house(s, t, xs[k], y, (first if k % 2 == 0 else other, 0), 17, words=t[first if k % 2 == 0 else other])
        if i == 3:
            s.arrow(xs[0] + 19, y - 8, xs[1] - 18, y - 8, INK, 2)
            s.arrow(xs[1] - 19, y + 8, xs[0] + 20, y + 8, INK, 2)
        else:
            s.text(xs[-1] + 52, y + 4, '. . .', bold=True)
        if i == 2:
            s.text(xs[0] - 50, y + 4, '. . .', bold=True)
    return s


def ribbons(t, num):
    s = Sheet(700, 230)
    x0, w = 170, 440
    for y, name in ((50, 'full'), (170, 'open')):
        s.text(150, y + 5, t[name], at='end', bold=True, size=15)
        s.line(x0, y, x0 + w, y, INK, 4)
    s.line(x0 + w / 4, 170, x0 + 3 * w / 4, 170, BLUE, 9)
    for v in (0, .25, .5, .75, 1):
        s.arrow(x0 + v * w, 60, x0 + (v / 2 + .25) * w, 158, GREY, 1.8)
    for v, name in ((0, '0'), (.5, '1/2'), (1, '1')):
        s.text(x0 + v * w, 32, name, bold=True)
    for v, name in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.text(x0 + v * w, 204, name, bold=True)
    for v in (0, 1):
        s.dot(x0 + v * w, 50, INK, 8)
        s.dot(x0 + v * w, 170, '#fff', 8)
        s.ring(x0 + v * w, 170, 8, colour=INK, width=2.4, dash='')
    for v in (.25, .75):
        s.dot(x0 + v * w, 170, BLUE, 8)
    return s


def rests(t, num):
    s = Sheet(700, 340)
    s.arrow(150, 254, 230, 206, GREY, 2)
    s.arrow(550, 254, 470, 206, GREY, 2)
    s.arrow(222, 136, 150, 96, GREY, 2)
    s.arrow(296, 58, 404, 58, GREY, 2)
    box(s, 20, 258, 270, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 410, 258, 270, 66, *t['b'], fill='#fdeedd', stroke=ORANGE)
    box(s, 215, 138, 270, 66, *t['c'])
    box(s, 20, 26, 270, 66, *t['d'])
    box(s, 410, 26, 270, 66, *t['e'], fill='#dfeaf6', stroke=BLUE)
    s.add(kit.cat(610, 208, .8))
    return s


both(lambda lang, t, num: sheets((keys, chains, cuts, kinds, ribbons, rests), t, num, lang), TEXT)
