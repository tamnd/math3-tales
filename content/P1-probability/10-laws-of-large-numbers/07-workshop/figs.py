"""The pictures of the workshop of P1 Chapter 10: the button, the patient cheat, the tray, a notch, and twenty strokes beside a board."""
import random
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MORNINGS, evening, notch, outside, rice

MASTER = ('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134))
RED = '#c2410c'

TEXT = {
    'en': dict(
        titles=['A row of numbered squares with a button on 4, and below a line from 0 to 1 with a mark at 0.7',
                'A strip around one half that becomes narrower; the share of heads leaves it at tip 11',
                'A square between four books with a circle that touches its sides, and 25 grains of rice',
                'A line that falls from 1 to 0 at one half and rises to 1 again',
                'Strokes above the numbers 0 to 10, most of them near 5; beside them the market master, with a piece of chalk behind his ear, at a board with pins and a covered row of boxes'],
        jetty='jetty', share='share of heads', heads='heads', tails='tails', tips='tips of ten coins', stop='tip 11',
        books='books', strokes='heads in one tip', market='the board in the market'),
    'vi': dict(
        titles=['Một hàng ô đánh số có cái cúc ở ô 4, bên dưới là đoạn từ 0 đến 1 có vạch ở 0,7',
                'Dải quanh một phần hai hẹp dần; tỉ lệ ngửa ra khỏi dải ở lượt 11',
                'Hình vuông nằm giữa bốn quyển sách, có đường tròn chạm bốn cạnh và 25 hạt gạo',
                'Đường gấp khúc hạ từ 1 xuống 0 ở một phần hai rồi lại lên 1',
                'Các vạch phía trên những số từ 0 đến 10, phần lớn ở gần 5; bên cạnh là ông quản chợ, tai giắt viên phấn, đứng cạnh tấm bảng đinh có hàng ô phủ khăn'],
        jetty='bến', share='tỉ lệ ngửa', heads='ngửa', tails='sấp', tips='số lượt, mỗi lượt mười đồng xu', stop='lượt 11',
        books='sách', strokes='số lần ngửa trong một lượt', market='tấm bảng đinh ở chợ'),
}


def button(s, x, y, r=17):
    s.dot(x, y, '#6f4a2f', r)
    s.dot(x, y, '#8a6242', r - 4)
    for a, b in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        s.dot(x + a, y + b, '#f7efe4', 2)


def master(x, y, s, look, arm):
    """The market master, with the chalk behind his ear, as in the next chapter."""
    chalk = ''.join(f'<line x1="-15" y1="-120" x2="0" y2="-128" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in (('#8a8a8a', 5), ('#fff', 3)))
    return kit.person(MASTER, x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s * look} {s})">{chalk}</g>'


def table(t, num):
    s = Sheet(700, 300)
    first = evening()[0]
    for k in range(10):
        up = k < first
        s.dot(68 + 62 * k, 44, INK, 25)
        s.dot(68 + 62 * k, 44, '#e6b23c' if up else '#cfcac0', 23.4)
        s.text(68 + 62 * k, 49, t['heads'] if up else t['tails'], size=14)
    x0, u, y = 350, 40, 112
    for k in range(-8, 9):
        s.rect(x0 + u * k - u / 2, y, u, 46, SAND if k else '#fff', INK, 1.4)
        s.text(x0 + u * k, y + 68, f'−{-k}' if k < 0 else k, size=14)
    s.text(12, y - 10, t['jetty'], at='start', size=15)
    button(s, x0 + u * (2 * first - 10), y + 23)
    y, w = 246, 600
    s.line(50, y, 50 + w, y, INK, 2)
    for q in range(11):
        s.line(50 + w * q / 10, y - 5, 50 + w * q / 10, y + 5, INK, 1.4)
        if q in (0, 5, 10):
            s.text(50 + w * q / 10, y + 26, num(q / 10), size=14)
    s.text(12, y - 26, t['share'], at='start', size=15)
    s.arrow(50 + w * first / 10, y - 34, 50 + w * first / 10, y - 4, ORANGE, 3)
    s.text(50 + w * first / 10 + 12, y - 20, num(first / 10), colour=ORANGE, at='start', bold=True)
    return s


def cheat(t, num):
    s = Sheet(700, 330)
    def X(m):
        return 70 + 6 * m
    def Y(q):
        return 20 + 312 * (.9 - q)
    up = [(X(m), Y(.5 + 1 / sqrt(10 * m))) for m in range(1, MORNINGS + 1)]
    low = [(X(m), Y(.5 - 1 / sqrt(10 * m))) for m in range(1, MORNINGS + 1)]
    s.poly(up + low[::-1], fill=BLUE, opacity=.16)
    for q in (.1, .3, .5, .7, .9):
        s.line(X(0), Y(q), X(MORNINGS), Y(q), INK if q == .5 else PALE, 1.3)
        s.text(X(0) - 10, Y(q) + 5, num(q), at='end', size=14)
    for m in (1, 25, 50, 75, 100):
        s.line(X(m), 272, X(m), 278, GREY, 1.2)
        s.text(X(m), 296, m, size=14)
    s.text(X(50), 322, t['tips'])
    r, pts = random.Random(1713), []
    for _ in range(8):  # the eighth cheat of the list in sums.py
        k, shares = 0, []
        for m in range(1, MORNINGS + 1):
            k += sum(r.random() < .5 for _ in range(10))
            shares.append((m, k))
    for m, k in shares:
        pts.append((X(m), Y(k / 10 / m)))
        if outside(k, 10 * m):
            break
    s.curve(pts, INK, 2.4)
    s.dot(*pts[-1], RED, 6)
    side = -1 if pts[-1][1] < Y(.5) else 1
    s.text(pts[-1][0] + 10, pts[-1][1] + (-10 if side < 0 else 22), t['stop'], colour=RED, at='start', bold=True)
    return s


def tray(t, num):
    s = Sheet(700, 330)
    x0, y0, r = 350, 165, 122
    for x, y, w, h, c in ((-r, -r - 28, 2 * r, 26, '#8fb3d9'), (-r, r + 2, 2 * r, 26, '#e3a45c'), (-r - 28, -r, 26, 2 * r, '#8db28f'), (r + 2, -r, 26, 2 * r, '#c9a0b4')):
        s.rect(x0 + x, y0 + y, w, h, c, INK, 1.4, 3)
    s.rect(x0 - r, y0 - r, 2 * r, 2 * r, '#fff', INK, 1.4)
    s.ring(x0, y0, r, r, BLUE, 2.4)
    for k, (x, y) in enumerate(rice(25)):
        s.add(f'<ellipse cx="{x0 + (r - 5) * x:.1f}" cy="{y0 + (r - 5) * y:.1f}" rx="5.5" ry="2.4" fill="#f3ead2" stroke="{INK}" stroke-width="1.1" transform="rotate({47 * k % 180} {x0 + (r - 5) * x:.1f} {y0 + (r - 5) * y:.1f})"/>')
    s.text(x0 + r + 40, y0 + 5, t['books'], at='start')
    return s


def dent(t, num):
    s = Sheet(700, 230)
    x0, w, y0, v = 130, 440, 186, 150
    for q in (0, .5, 1):
        s.line(x0, y0 - v * q, x0 + w, y0 - v * q, INK if q == 0 else PALE, 1.4)
        s.text(x0 - 12, y0 - v * q + 5, num(q), at='end', size=14)
    for q in (0, .25, .5, .75, 1):
        s.line(x0 + w * q, y0, x0 + w * q, y0 + 6, GREY, 1.2)
        s.text(x0 + w * q, y0 + 26, num(q), size=14)
    s.curve([(x0 + w * q, y0 - v * notch(q)) for q in (0, .5, 1)], INK, 2.6)
    return s


def door(t, num):
    s = Sheet(700, 340)
    x0, u, y0 = 34, 28, 250
    h = evening()
    s.line(x0 - 14, y0, x0 + 10 * u + 14, y0, INK, 1.6)
    for k in range(11):
        s.text(x0 + u * k, y0 + 22, k, size=14)
        for j in range(h.count(k)):
            s.line(x0 + u * k - 9, y0 - 12 - 18 * j, x0 + u * k + 9, y0 - 12 - 18 * j, BLUE, 4)
    s.text(x0 + 5 * u, y0 + 50, t['strokes'], size=15)
    a, b = 400, 610
    s.rect(a, 24, b - a, 226, SAND, INK, 2, 6)
    s.poly([(a + 80, 10), (b - 80, 10), (a + 112, 44), (a + 98, 44)], fill='#e8d3a2', stroke=INK, width=1.4)
    for row in range(7):
        for k in range(row + 1):
            s.dot((a + b) / 2 + 26 * (k - row / 2), 62 + 20 * row, INK, 3)
    s.path(f'M{a - 8} 200 H{b + 8} V262 q-14 14 -28 0 t-28 0 t-28 0 t-28 0 t-28 0 t-28 0 t-28 0 t-30 0Z', '#b9544a', INK, 1.4)
    s.text((a + b) / 2, 238, '?', colour='#fff', size=26, bold=True)
    s.text((a + b) / 2, y0 + 50, t['market'], size=15)
    s.add(master(660, 272, 1.25, -1, 30))
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, cheat, tray, dent, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
