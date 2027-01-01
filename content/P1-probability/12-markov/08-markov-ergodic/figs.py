"""The pictures of tale 12.8, drawn from the numbers in sums.py."""
from collections import Counter

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, PLACES, PLANS, path, take

MILK = '#fdfcf7'
TEXT = {
    'en': dict(
        mornings='mornings in the book', share='share of the garden', evening=['1st evening', '2nd evening', '3rd evening'], gone='met before', now='meet now', left='under way',
        forward='forward', backward='backward', names=['garden', 'tea house', 'kite loft'], chance='chance to meet the tiger at least once', best=['three times the garden'], plans='no evening in the garden',
        road=[('One long walk', 'the shares go to the weights'), ('Beans that drink', '16 + 8 + 16/3'), ('The film backward', 'two beans each way'), ('125 plans', 'only ten chances'), ('Garden three times', '11/15'), ('A bowl of milk', 'white whiskers')],
        titles=['A line of shares over 1,201 mornings, with detours around 0.4, ending at 0.392', 'Three strips of forty beans: 16 meet the bowl first, then 8 more, then 16/3 more',
                'Two strips of film: garden, tea house, kite loft, and the same backward, each with the chance 1/60', '125 points in ten columns between 0.327 and 0.733: grey for the plans without the garden, and a single point on the right for three evenings in the garden',
                'Six steps from one long walk to a bowl of milk', 'Euclid the cat with white whiskers beside an empty bowl, and beside him a large print in the grass']),
    'vi': dict(
        mornings='số buổi sáng trong sổ', share='tỉ lệ của khu vườn', evening=['tối thứ nhất', 'tối thứ hai', 'tối thứ ba'], gone='đã gặp trước đó', now='gặp tối nay', left='còn đang đi',
        forward='chiếu xuôi', backward='chiếu ngược', names=['khu vườn', 'quán trà', 'gác diều'], chance='xác suất gặp con cọp ít nhất một lần', best=['ba lần khu vườn'], plans='không tối nào ở khu vườn',
        road=[('Một cuộc đi dài', 'tỉ lệ tới gần trọng số'), ('Đậu uống sữa', '16 + 8 + 16/3'), ('Phim chiếu ngược', 'mỗi chiều hai hạt đậu'), ('125 cách đặt', 'chỉ có mười xác suất'), ('Ba lần khu vườn', '11/15'), ('Một bát sữa', 'bộ râu trắng')],
        titles=['Một đường biểu diễn tỉ lệ qua 1201 buổi sáng, đi vòng vèo quanh 0,4 và kết thúc ở 0,392', 'Ba dải bốn mươi hạt đậu: đầu tiên 16 hạt gặp bát sữa, rồi thêm 8, rồi thêm 16/3',
                'Hai đoạn phim: khu vườn, quán trà, gác diều, và đoạn ấy chiếu ngược, mỗi đoạn có xác suất 1/60', '125 chấm trong mười cột từ 0,327 đến 0,733: màu xám cho những cách không có khu vườn, và một chấm đứng riêng bên phải cho ba tối ở khu vườn',
                'Sáu bước từ một cuộc đi dài đến một bát sữa', 'Con mèo Euclid râu trắng bên cái bát cạn, và bên cạnh nó là một dấu chân lớn trên cỏ']),
}


def share(t, num):
    s = Sheet(700, 320)
    left, base, w = 76, 256, 580

    def at(n, v):
        return left + w * n / 1201, base - 380 * (v - .0)
    for v in (0, .2, .4, .6):
        s.line(left, at(0, v)[1], left + w, at(0, v)[1], PALE if v else GREY, 1.5)
        s.text(left - 10, at(0, v)[1] + 5, num(v, 1) if v else 0, at='end', size=14)
    s.line(left, at(0, .4)[1], left + w, at(0, .4)[1], ORANGE, 2.2, '7 5')
    pts, seen = [], 0
    for n, p in enumerate(BOOK, 1):
        seen += p == 'garden'
        if n >= 10 and (n < 120 and n % 3 == 0 or n % 12 == 0 or n in (10, 1201)):
            pts.append(at(n, seen / n))
    s.curve(pts, BLUE, 2.5)
    s.dot(*pts[-1], BLUE, 5)
    for n in (200, 400, 600, 800, 1000, 1200):
        s.text(at(n, 0)[0], base + 22, n, size=14)
    s.text(left + w / 2, base + 48, t['mornings'], size=15)
    s.text(left + w - 4, at(0, .4)[1] - 14, '2/5', ORANGE, at='end', bold=True, size=17)
    s.text(at(420, 0)[0], at(0, .28)[1], t['share'], BLUE, bold=True)
    return s


def bowl(s, x, y, k=1.0, milk=True):
    s.add(f'<g transform="translate({x} {y}) scale({k})">')
    s.path('M-30 -14Q-28 12 -12 14L12 14Q28 12 30 -14z', fill='#9fc1d9', stroke=INK, width=1.6)
    s.add(f'<ellipse cx="0" cy="-14" rx="30" ry="8" fill="{MILK if milk else "#d6e4ee"}" stroke="{INK}" stroke-width="1.6"/>')
    s.add('</g>')


def strips(t, num):
    s = Sheet(700, 268)
    taken, _ = take(('garden',) * 3)
    gone, unit = 0, 12.0
    for n, x in enumerate(taken):
        y = 26 + 62 * n
        s.text(136, y + 27, t['evening'][n], at='end', bold=True, size=15)
        for start, width, c in ((0, gone, '#d9d3c3'), (gone, x, ORANGE), (gone + x, 40 - gone - x, '#f8e4cf')):
            if width:
                s.rect(150 + unit * float(start), y, unit * float(width), 42, c, INK, 1.2)
        for k in range(1, 40):
            s.line(150 + unit * k, y + 34, 150 + unit * k, y + 42, INK, .8)
        s.text(150 + unit * float(gone + x / 2), y + 26, str(x), '#fff', bold=True)
        gone += x
        bowl(s, 664, y + 21, .8)
    for x, c, words in ((150, '#d9d3c3', t['gone']), (330, ORANGE, t['now']), (490, '#f8e4cf', t['left'])):
        s.rect(x, 232, 14, 14, c, INK, 1)
        s.text(x + 22, 244, words, at='start', size=15)
    return s


def film(t, num):
    s = Sheet(700, 318)
    spot = dict(zip(PLACES, ((0, 0), (0, -34), (52, 0), (0, 34), (-52, 0)), strict=True))
    walk = ('garden', 'tea', 'kite')
    for row, (steps, words) in enumerate(((walk, t['forward']), (walk[::-1], t['backward']))):
        y = 14 + 152 * row
        s.rect(150, y, 420, 138, '#3a3a3a', r=4)
        for k in range(21):
            for z in (y + 5, y + 124):
                s.rect(156 + 20 * k, z, 10, 9, '#fff', r=2)
        for n, p in enumerate(steps):
            x = 158 + 136 * n
            s.rect(x, y + 20, 132, 98, SAND, r=3)
            for q, (a, b) in spot.items():
                s.dot(x + 66 + a, y + 60 + b * .72, ORANGE if q == p else '#cfc8b6', 11 if q == p else 6)
            a, b = spot[p]
            s.add(kit.paw(x + 66 + a, y + 60 + b * .72, 1.1, '#fff'))
            s.text(x + 66, y + 110, t['names'][walk.index(p)], size=14, bold=True)
        s.text(140, y + 74, words, at='end', bold=True)
        s.text(584, y + 74, str(path(*steps)), at='start', bold=True, size=20)
    return s


def plans(t, num):
    s = Sheet(700, 322)
    base = 254

    def x(v):
        return 60 + 1330 * (float(v) - .3)
    s.line(50, base, 670, base, GREY, 1.5)
    for v in (.3, .4, .5, .6, .7):
        s.line(x(v), base, x(v), base + 6, GREY, 1.5)
        s.text(x(v), base + 24, num(v, 1), size=14)
    without = {v for p, v in PLANS.items() if 'garden' not in p}
    assert without.isdisjoint({v for p, v in PLANS.items() if 'garden' in p})
    for v, k in Counter(PLANS.values()).items():
        for i in range(k):
            s.dot(x(v), base - 8 - 7.2 * i, ORANGE if k == 1 else GREY if v in without else BLUE, 6 if k == 1 else 3.3)
    top = x(max(PLANS.values()))
    s.arrow(top, 176, top, base - 22, ORANGE, 2.4, head=9)
    s.text(682, 164, t['best'][0], ORANGE, at='end', bold=True, size=15)
    s.text(682, 144, '11/15', ORANGE, at='end', bold=True)
    s.text(360, base + 52, t['chance'], size=15)
    s.text(210, 60, t['plans'], GREY, at='start', bold=True, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def morning(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#eef3f0')
    s.path('M0 150Q180 120 360 142T700 132V300H0z', fill='#a9c79b')
    for x in range(14, 700, 23):
        y = 176 + (x * 37) % 112
        s.path(f'M{x} {y}l-4 -12M{x} {y}l1 -14M{x} {y}l6 -11', stroke='#6f9c62', width=1.6)
    s.path('M560 146V70M540 146q20 -12 40 0', stroke='#7a4a2b', width=7)
    s.dot(560, 60, '#86ad74', 42)
    for x, y in ((540, 50), (572, 38), (584, 70), (552, 78)):
        s.dot(x, y, '#d9b44a', 6)
    s.add(f'<g opacity=".9" transform="translate(222 222) scale(1 .72)">{kit.paw(0, 0, 6.2, "#4f7046")}</g>')
    s.add(kit.cat(372, 262, 1.9, look=1))
    for dy in (-6, 0, 6):
        s.line(390, 183 + dy / 2, 424, 180 + dy * 1.7, '#fff', 2.4)
        s.line(364, 183 + dy / 2, 334, 180 + dy * 1.7, '#fff', 2.4)
    s.dot(388, 187, '#fff', 4)
    bowl(s, 486, 250, 1.35, milk=False)
    for y, w, x in ((24, 300, 130), (52, 220, 330), (108, 190, 60)):
        s.rect(x, y, w, 16, '#fff', r=8, opacity=.8)
    return s


PICTURES = (share, strips, film, plans, road, morning)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
