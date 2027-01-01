"""Pictures of the tale "A Thousand Coins by Hand"."""
from math import exp, sqrt
from random import Random

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SPREAD, edges, heads, hill

TEXT = {
    'en': dict(slate=['1000 coins', '500 heads:', 'one goose'], digits='{} digits', left='left over: 1/39.6', cancel='cancel each other', square=['1', '3', '5', '7'], sums=['1 = 1 · 1', '1 + 3 = 2 · 2', '1 + 3 + 5 = 3 · 3', '1 + 3 + 5 + 7 = 4 · 4'],
               heads='number of heads', chance='chance', exact='bars: exact', curve='line: the hill', area='area 0.4933', edge='coins on their edge', nothing='nothing here', rare='8 or more, 120 times as high',
               road=[('Exactly 500', 'one game in forty'), ("Stirling's formula", 'the giants cancel'), ('1, 3, 5, 7', 'they make a square'),
                     ('The hill', 'with x squared by 2'), ('Bars as boards', 'a sum is an area'), ('A coin on its edge', 'the wrong law')],
               titles=['The market master, a slate, a heap of coins and three geese', 'Bars for the numbers of digits of the three giants', 'Squares made of corners with 1, 3, 5 and 7 cells',
                       'The bars from 450 to 550 heads with the normal curve', 'The 21 boards from 490 to 510 under the normal curve', 'The law of the number of coins on their edge and the curve that does not fit', 'The road of this tale']),
    'vi': dict(slate=['1000 đồng xu', '500 mặt ngửa:', 'một con ngỗng'], digits='{} chữ số', left='còn lại: 1/39,6', cancel='triệt tiêu nhau', square=['1', '3', '5', '7'], sums=['1 = 1 · 1', '1 + 3 = 2 · 2', '1 + 3 + 5 = 3 · 3', '1 + 3 + 5 + 7 = 4 · 4'],
               heads='số mặt ngửa', chance='xác suất', exact='cột: tính đúng', curve='đường cong: ngọn đồi', area='diện tích 0,4933', edge='số đồng xu đứng trên cạnh', nothing='ở đây trống không', rare='từ 8 trở lên, cao gấp 120 lần',
               road=[('Đúng 500 mặt ngửa', 'bốn mươi ván một lần'), ('Công thức Stirling', 'khổng lồ triệt tiêu'), ('1, 3, 5, 7', 'ghép thành hình vuông'),
                     ('Ngọn đồi', 'x bình phương chia 2'), ('Cột là tấm ván', 'tổng là diện tích'), ('Đứng trên cạnh', 'nhầm phân phối')],
               titles=['Ông quản chợ, bảng giá, đống đồng xu và ba con ngỗng', 'Các thanh cho biết số chữ số của ba gã khổng lồ', 'Hình vuông ghép từ các mảnh hình chữ L có 1, 3, 5 và 7 ô',
                       'Các cột từ 450 đến 550 mặt ngửa và đường cong chuẩn', '21 tấm ván từ 490 đến 510 dưới đường cong chuẩn', 'Phân phối của số đồng xu đứng trên cạnh và đường cong không khớp', 'Con đường của câu chuyện này']),
}


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def goose(x, y, s=1.0, look=1):
    """A grey goose that stands at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s * look} {s})"><path d="M-4 -14L-4 0L4 0M10 -14L10 0L18 0" fill="none" stroke="{ORANGE}" stroke-width="3.5" stroke-linecap="round"/>'
            '<path d="M-44 -34C-30 -10 24 -6 32 -26C36 -36 30 -44 28 -56L27 -78L13 -80C14 -62 14 -52 4 -48C-12 -44 -30 -44 -44 -34Z" fill="#a9adb0"/><path d="M-26 -34C-14 -24 6 -22 16 -34" fill="none" stroke="#6f7579" stroke-width="2.5"/>'
            f'<circle cx="21" cy="-82" r="9.5" fill="#a9adb0"/><path d="M28 -87L46 -80L28 -77Z" fill="{ORANGE}"/><circle cx="24" cy="-84" r="1.8" fill="{INK}"/></g>')


def game(t, num):
    s = Sheet(700, 300)
    s.rect(20, 268, 660, 6, '#cbbf9f')
    s.rect(250, 168, 230, 14, '#b08a5b', INK, r=3)
    for x in (266, 458):
        s.rect(x, 182, 10, 86, '#b08a5b', INK)
    rng = Random(3)
    for row in range(5):
        for k in range(15 - 3 * row):
            x, y = 272 + row * 20 + k * 13.5 + rng.random() * 3, 160 - row * 9
            s.add(f'<ellipse cx="{x:.1f}" cy="{y}" rx="9" ry="5" fill="#d9b45a" stroke="{INK}" stroke-width="1"/>')
    s.rect(28, 34, 150, 104, '#3d4b46', '#a98256', 7, r=4)
    for k, words in enumerate(t['slate']):
        s.text(103, 66 + 26 * k, words, '#fff', size=17, bold=k == 2)
    s.add(master(206, 268, 1.05), goose(530, 268), goose(596, 268, .8, -1), goose(656, 268, .7))
    return s


def giants(t, num):
    s = Sheet(700, 290)
    k = 430 / 2568
    s.line(130, 24, 130, 196, INK, 2)
    for y, (words, parts, colour) in zip((30, 88, 146), (('1000!', (2568,), BLUE), ('500! · 500!', (1135, 1135), ORANGE), ('2 · 2 · 2 · ... · 2', (302,), ORANGE)), strict=True):
        s.text(120, y + 27, words, at='end', size=15, bold=True)
        x = 130
        for n in parts:
            s.rect(x + 1, y, n * k - 2, 42, colour, r=3, opacity=.55)
            if n * k > 90:
                s.text(x + n * k / 2, y + 27, t['digits'].format(n), size=15)
            else:
                s.text(x + n * k + 10, y + 27, t['digits'].format(n), at='start', size=15)
            x += n * k
    s.path('M590 34h14v150h-14', stroke=INK, width=2)
    s.text(690, 212, t['cancel'], at='end', size=15)
    s.arrow(350, 200, 350, 230, INK, 2)
    s.rect(230, 236, 240, 40, SAND, INK, r=8)
    s.text(350, 262, t['left'], bold=True, size=18)
    return s


def odd(t, num):
    s = Sheet(700, 270)
    c = 40
    for i in range(4):
        x0, y0 = (40, 150, 300, 490)[i], 210
        for a in range(i + 1):
            for b in range(i + 1):
                shell = max(a, b)
                s.rect(x0 + a * c + 1, y0 - (b + 1) * c + 1, c - 2, c - 2, BLUE if shell % 2 else ORANGE, r=3, opacity=.35 if shell < i else .85)
        for shell in range(i + 1):
            s.text(x0 + shell * c + c / 2, y0 - shell * c - c / 2 + 6, t['square'][shell], '#fff' if shell == i else INK, bold=True)
        s.text(x0 + (i + 1) * c / 2 + (8 if i == 0 else 0), y0 + 28, t['sums'][i], size=15)
    return s


def frame(s, t, x0, y0, px, first, last):
    s.line(x0 - 6, y0, x0 + (last - first + 1) * px + 6, y0, INK, 2)
    for k in range(-(-first // 10) * 10, last + 1, 10):
        x = x0 + (k - first + .5) * px
        s.line(x, y0, x, y0 + 6, INK, 1.5)
        s.text(x, y0 + 23, k, size=15)
    s.text(x0 + (last - first + 1) * px / 2, y0 + 48, t['heads'], size=15)


def walk(t, num):
    s = Sheet(700, 350)
    x0, y0, px, v = 72, 290, 6, 230 / .0253
    frame(s, t, x0, y0, px, 450, 550)
    for h in (.01, .02):
        s.line(x0 - 6, y0 - h * v, x0 + 101 * px, y0 - h * v, PALE, 1)
        s.text(x0 - 12, y0 - h * v + 5, num(h), at='end', size=14)
    for k in range(450, 551):
        h = float(heads(k)) * v
        s.rect(x0 + (k - 450) * px + .6, y0 - h, px - 1.2, h, BLUE, opacity=.6)
    s.curve([(x0 + (k / 2 - 450 + .5) * px, y0 - hill((k / 2 - 500) / SPREAD) / SPREAD * v) for k in range(900, 1101)], ORANGE, 2.5)
    s.text(500, 100, t['exact'], at='start', bold=True)
    s.text(500, 126, t['curve'], at='start', bold=True)
    s.text(x0 - 50, 40, t['chance'], at='start', size=15)
    return s


def boards(t, num):
    s = Sheet(700, 350)
    x0, y0, px, v = 40, 290, 14, 230 / .0253
    first, last = 478, 521
    frame(s, t, x0, y0, px, first, last)
    for k in range(first, last + 1):
        h, into = float(heads(k)) * v, 490 <= k <= 510
        s.rect(x0 + (k - first) * px + .7, y0 - h, px - 1.4, h, BLUE if into else GREY, opacity=.75 if into else .25)
    s.curve([(x0 + (k / 2 - first + .5) * px, y0 - hill((k / 2 - 500) / SPREAD) / SPREAD * v) for k in range(2 * first, 2 * last + 1)], ORANGE, 2.5)
    for k, words in ((490, 489.5), (511, 510.5)):
        x = x0 + (k - first) * px
        s.line(x, y0, x, 66, INK, 1.5, '6 5')
        s.text(x, 56, num(words), size=15, bold=True)
    s.rect(x0 + 22.5 * px - 88, 178, 176, 32, '#fff', INK, 1.2, r=6)
    s.text(x0 + 22.5 * px, 200, t['area'], bold=True, size=18)
    return s


def edge(t, num):
    s = Sheet(700, 330)
    x0, y0, px, v = 210, 262, 50, 680
    sd = sqrt(1.996)
    s.line(20, y0, 680, y0, INK, 2)
    for k in range(-3, 10):
        s.line(x0 + k * px, y0, x0 + k * px, y0 + 6, INK, 1.5)
        s.text(x0 + k * px, y0 + 23, num(k), size=15)
    for k in range(10):
        h = float(edges(k)) * v
        s.rect(x0 + k * px - 21, y0 - h, 42, max(h, 1), BLUE, r=2, opacity=.6)
    s.poly([(x0 - 3.4 * px, y0)] + [(x0 + x / 20 * px, y0 - exp(-((x / 20 - 2) / sd) ** 2 / 2) / sd / 2.5066 * v) for x in range(-68, -9)] + [(x0 - .5 * px, y0)], ORANGE, opacity=.55)
    s.curve([(x0 + x / 20 * px, y0 - exp(-((x / 20 - 2) / sd) ** 2 / 2) / sd / 2.5066 * v) for x in range(-68, 185)], ORANGE, 2.5)
    s.text(110, 196, t['nothing'], size=15)
    s.arrow(120, 204, 158, 246, GREY, 2, head=8)
    xw, yw, w, up = 446, 176, 78, 120 * v
    s.rect(xw - 6, 50, 3 * w + 12, yw - 22, '#fff', GREY, 1.5, r=5)
    s.line(xw, yw, xw + 3 * w, yw, INK, 1.5)
    for k in (8, 9, 10):
        h = float(edges(k)) * up
        s.rect(xw + (k - 8) * w + 7, yw - h, w - 14, h, BLUE, r=2, opacity=.6)
        s.text(xw + (k - 7.5) * w, yw + 20, k, size=14)
    s.curve([(xw + x / 20 * w, yw - exp(-((7.5 + x / 20 - 2) / sd) ** 2 / 2) / sd / 2.5066 * up) for x in range(61)], ORANGE, 2.5)
    s.text(xw + 1.5 * w, 40, t['rare'], size=15, bold=True)
    s.arrow(585, 208, 585, 250, GREY, 2, head=8)
    s.text(350, y0 + 50, t['edge'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (game, giants, odd, walk, boards, edge, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
