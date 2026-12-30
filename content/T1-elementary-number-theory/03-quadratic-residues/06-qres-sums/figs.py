"""The pictures of T1 3.6: the bed, the row of 101 beside a coin, the circle of 13, the jumps of 5 and the first silent gates."""
import runpy
from pathlib import Path

from kit import WOOD
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COIN, ROW, circle, is_prime, sign, silent

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, gate, spot, chip, legend = (CAVE[k] for k in ('gunn', 'gate', 'spot', 'chip', 'legend'))

TEXT = {
    'en': {
        'titles': ['Gunnakarr carries his bed to the first silent gate', 'The row of the hall of 101 and a row of coin throws', 'The twelve pairs of callers that open gate 1 in the hall of 13',
                   'Jumps of 5 on the dial of 23', 'The first silent gate in the halls below 500', 'The steps of the tale'],
        'silent': 'silent', 'hall': 'the hall of 101', 'coin': 'a coin', 'run': 'gates {} to {}', 'x': 'first caller', 'y': 'second caller', 'open': 'open', 'shut': 'shut',
        'start': 'start at 0', 'end': '5 jumps: 25 leaves 2', 'less': 'gate 2 lies before gate 5', 'size': 'size of the hall', 'first': 'first silent gate', 'bound': '√p + 1',
        'road': [('A row like a coin', 'half open, and no plan?'), ('Two callers', 'p − 1 or p + 1 pairs'), ('Sum of the signs', 'always −1'),
                 ('First silent gate', 'its number is a prime'), ('Jumps', 'it is not far'), ('No last distance', 'the true bound is open')],
    },
    'vi': {
        'titles': ['Bác Gunnakarr vác giường đến cổng im lặng đầu tiên', 'Hàng cổng của gian 101 và một hàng tung đồng xu', 'Mười hai cặp người gọi mở được cổng 1 trong gian 13',
                   'Những bước nhảy dài 5 trên mặt đồng hồ 23 vạch', 'Cổng im lặng đầu tiên trong các gian nhỏ hơn 500', 'Các bước của câu chuyện'],
        'silent': 'im lặng', 'hall': 'gian 101', 'coin': 'đồng xu', 'run': 'cổng {} đến {}', 'x': 'người gọi thứ nhất', 'y': 'người gọi thứ hai', 'open': 'mở', 'shut': 'đóng',
        'start': 'xuất phát từ 0', 'end': '5 bước: 25 chia 23 dư 2', 'less': 'cổng 2 nằm trước cổng 5', 'size': 'cỡ của gian', 'first': 'cổng im lặng đầu tiên', 'bound': '√p + 1',
        'road': [('Giống đồng xu', 'một nửa mở, có quy luật?'), ('Hai người gọi', 'p − 1 hoặc p + 1 cặp'), ('Tổng các ký hiệu', 'luôn bằng −1'),
                 ('Cổng im đầu tiên', 'mang số nguyên tố'), ('Những bước nhảy', 'cổng ấy không ở xa'), ('Xa mãi không cùng', 'chưa ai biết chặn thật')],
    },
}


def note(s, x, y):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="4" fill="{BLUE}" transform="rotate(-20 {x} {y})"/>')
    s.path(f'M{x+4.5} {y-1} V{y-19} q8 2 8 9', stroke=BLUE, width=2)


def bed(t):
    s = Sheet(700, 330)
    s.line(14, 312, 686, 312, INK, 2)
    for i in range(5):
        x = 44+i*132
        gate(s, x, 40, i+1, sign(i+1, 23) == 1, 56, 76)
        if i < 4:
            note(s, x+74, 66)
            note(s, x+94, 92)
    s.text(600, 142, t['silent'], italic=True)
    s.add(gunn(494, 312, .86, 1, 25))
    s.add('<g transform="translate(456 238) rotate(-68)">'
          f'<path d="M-70 14 V-16 M-70 0 H70 M70 14 V-26 M-58 0 V15 M58 0 V15" stroke="{WOOD}" stroke-width="7" stroke-linecap="round" fill="none"/>'
          f'<rect x="-66" y="-15" width="130" height="14" rx="6" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
          f'<rect x="-66" y="-17" width="88" height="17" rx="6" fill="#c8553d" stroke="{INK}" stroke-width="1.3"/>'
          f'<rect x="36" y="-25" width="26" height="12" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.3"/></g>')
    return s


def rows(t):
    s = Sheet(700, 210)
    for y, row, name in ((48, ROW, 'hall'), (146, COIN, 'coin')):
        s.text(30, y-10, t[name], at='start', bold=True)
        for i, v in enumerate(row):
            s.rect(30+i*6.4, y, 6.4, 36, BLUE if v else '#fff', GREY, .6)
    for first, last in ((19, 25), (76, 82)):
        a, b = 30+(first-1)*6.4, 30+last*6.4
        s.path(f'M{a:.1f} 90 V97 H{b:.1f} V90', stroke=ORANGE)
        s.text((a+b)/2, 114, t['run'].format(first, last), size=15)
    s.text(33, 201, 1, GREY, size=14)
    s.text(666, 201, 100, GREY, size=14)
    return s


def dots(t):
    s = Sheet(700, 376)
    w, x0, y0 = 24, 194, 20
    points = circle(1, 13)
    for x in range(13):
        s.text(x0+w*(x+.5), y0+13*w+19, x, GREY, size=14)
        s.text(x0-14, y0+w*(12.5-x)+5, x, GREY, size=14)
        for y in range(13):
            s.rect(x0+w*x, y0+w*(12-y), w, w, '#fff', PALE, 1)
    for x, y in points:
        s.dot(x0+w*(x+.5), y0+w*(12.5-y), BLUE, 8)
    s.text(x0+6.5*w, y0+13*w+40, t['x'])
    s.add(f'<g transform="translate({x0-38} {y0+6.5*w}) rotate(-90)"><text x="0" y="0" text-anchor="middle" font-size="16" fill="{INK}">{t["y"]}</text></g>')
    return s


def jumps(t):
    s = Sheet(700, 326)
    cx, cy, r, n = 190, 162, 134, 23
    for k in range(5):
        a, b = spot(cx, cy, r-18, 5*k, n), spot(cx, cy, r-18, 5*k+5, n)
        s.arrow(*a, *b, ORANGE, 2.4)
    for k in range(n):
        x, y = spot(cx, cy, r, k, n)
        if k:
            chip(s, x, y, k, sign(k, n) == 1, 14, 14)
        else:
            s.text(x, y+6, 0, INK, bold=True)
    for i, k in enumerate(('start', 'end', 'less')):
        s.text(390, 110+i*32, t[k], at='start', bold=i == 1)
    legend(s, 400, 250, t['open'], t['shut'], 110)
    return s


def plot(t):
    s = Sheet(700, 316)
    x0, y0, sx, sy = 64, 262, 1.22, 9.6
    s.line(x0, y0, x0+620, y0, INK, 1.6)
    s.line(x0, y0, x0, y0-236, INK, 1.6)
    for v in (100, 200, 300, 400, 500):
        s.line(x0+v*sx, y0, x0+v*sx, y0+5, INK, 1.4)
        s.text(x0+v*sx, y0+21, v, GREY, size=14)
    for v in (2, 5, 7, 11, 13, 20):
        s.line(x0, y0-v*sy, x0+614, y0-v*sy, PALE, 1)
        s.text(x0-10, y0-v*sy+5, v, GREY, at='end', size=14)
    s.curve([(x0+p*sx, y0-(p**.5+1)*sy) for p in range(3, 501, 5)], ORANGE, 2.5)
    s.text(x0+190*sx, y0-16.6*sy, t['bound'], ORANGE, bold=True)
    for p in range(3, 500):
        if is_prime(p):
            s.dot(x0+p*sx, y0-silent(p)*sy, BLUE, 3.6)
    for p in (23, 71, 311, 479):
        s.text(x0+p*sx+8, y0-silent(p)*sy+5, p, at='start', bold=True, size=14)
    s.text(x0+310, 306, t['size'])
    s.text(12, 16, t['first'], at='start')
    return s


def draw(lang, t, num):
    for i, f in enumerate((bed, rows, dots, jumps, plot)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
