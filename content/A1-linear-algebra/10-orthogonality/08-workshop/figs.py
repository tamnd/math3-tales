"""The four pictures of the workshop A1 10.8: a mirror on a pivot, a raisin, a strip of paper and a note from the hill."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALONG, PATTERNS, POST, RAISIN, SECRETS, START, STRIP, TARGETS, dot, image, threads

GREEN, RED, GLASS = '#398d76', '#a65d5d', '#6fa3b8'
TEXT = {
    'en': dict(
        pair='({}, {})', garden='garden', cupboard='cupboard', plums='plums', lamp='lamp', post='signpost', image='image', glass='mirror, 80°', nail='nail',
        raisin='raisin', edge='edge of the table', card='postcard', cm='{} cm', along='{} cm along', small='{} cm along: {} cm',
        times='{} · pattern {}', strip='strip', ask='question', sums='strip · {} = {}', answer='{} / 4 = {}', columns='the four places',
        first='first ruler (cm)', second='second ruler (cm)', same='both rulers say the same', note='the note (10, 12)',
        titles=['A mirror at 80 degrees, the signpost (3, 4), its image and four targets',
                'A table from above: a raisin 12 cm from the edge, a postcard at the nearest place and five longer threads',
                'Two times pattern a, three times pattern b and five times pattern c make the strip 10, −6, −4, 0',
                'The road of all notes with two equal numbers, and the note (10, 12) beside it']),
    'vi': dict(
        pair='({}; {})', garden='lối ra vườn', cupboard='tủ chổi', plums='hũ mứt mận', lamp='đèn', post='tấm biển', image='ảnh', glass='gương, 80°', nail='đinh',
        raisin='nho khô', edge='cạnh bàn', card='bưu thiếp', cm='{} cm', along='lệch {} cm', small='lệch {} cm: {} cm',
        times='{} · mẫu {}', strip='dải giấy', ask='câu hỏi', sums='dải giấy · {} = {}', answer='{} / 4 = {}', columns='bốn ô',
        first='cây thước thứ nhất (cm)', second='cây thước thứ hai (cm)', same='hai cây thước nói giống nhau', note='mẩu thư (10; 12)',
        titles=['Gương ở 80 độ, tấm biển (3; 4), ảnh của tấm biển và bốn cái đích',
                'Mặt bàn nhìn từ trên: nho khô cách cạnh bàn 12 cm, bưu thiếp ở điểm gần nhất và năm sợi chỉ dài hơn',
                'Hai lần mẫu a, ba lần mẫu b và năm lần mẫu c cộng lại thành dải giấy 10, −6, −4, 0',
                'Con đường của mọi mẩu thư có hai số bằng nhau, và mẩu thư (10; 12) bên cạnh']),
}


def pivot(t, num):
    s = Sheet(700, 500)
    p = s.plane(350, 258, 40, (-7, 7), (-5, 5), numbers=False)
    c, d = 5.7 * cos(radians(START)), 5.7 * sin(radians(START))
    for colour, w in ((GLASS, 9), ('#d7e8ee', 4)):
        s.line(*p(-c, -d), *p(c, d), colour, w)
    s.text(p(-c, -d)[0] + 16, p(-c, -d)[1] - 4, t['glass'], '#3d7186', at='start', size=17, bold=True)
    for k, (dx, dy, at) in {'garden': (18, -14, 'start'), 'cupboard': (-18, -14, 'end'), 'plums': (12, -22, 'end'), 'lamp': (20, 6, 'start')}.items():
        x, y = p(*TARGETS[k])
        s.ring(x, y, 13, colour=ORANGE, width=3, dash='')
        s.text(x + dx, y + dy, t[k], ORANGE, at=at, size=17, bold=True)
    q = image(POST, START)
    s.line(*p(*POST), *p(*q), INK, 1.8, '3 6')
    s.arrow(*p(0, 0), *p(*POST), BLUE, 4.5)
    s.arrow(*p(0, 0), *p(*q), RED, 4.5)
    s.text(p(2, 2)[0] + 12, p(2, 2)[1] + 10, t['post'], BLUE, at='start', size=17, bold=True)
    s.text(p(*q)[0] - 14, p(*q)[1] + 30, t['image'], RED, at='end', size=17, bold=True)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 0)[0] - 14, p(0, 0)[1] + 26, t['nail'], INK, at='end', size=16)
    return s


def table(t, num):
    s = Sheet(700, 440)
    u, x0, y0 = 26, 195, 372
    s.rect(20, 20, 660, y0 - 20, fill=SAND, opacity=.45)
    s.line(20, y0, 680, y0, INK, 4)
    s.text(30, y0 + 28, t['edge'], INK, at='start', size=16)
    s.rect(20, 20, x0 - 20, y0 - 22, fill='#fffdf6')  # the card goes on beyond the sheet
    s.line(x0, 20, x0, y0, GREY, 1.8)
    s.text(108, y0 - 60, t['card'], GREY, size=17, bold=True)
    raisin = (x0, y0 - RAISIN * u)
    for k, length in zip(ALONG, threads(), strict=True):
        x, main = x0 + k * u, k == 0
        s.line(*raisin, x, y0, GREEN if main else BLUE, 4 if main else 2.2)
        if k in (1, 2):
            s.text(x, y0 + 28, num(k), INK, size=15)
            s.text(420, 34 + 26 * k, t['small'].format(num(k), num(length, 2)), BLUE, at='start', size=15, bold=True)
            continue
        f = {0: .5, 5: .8, 9: .64, 16: .5}[k]
        a, b = raisin[0] + f * (x - raisin[0]), raisin[1] + f * (y0 - raisin[1])
        w = 58
        s.rect(a - w / 2, b - 14, w, 26, fill='#fffdf6', r=6)
        s.text(a, b + 5, t['cm'].format(num(round(length))), GREEN if main else BLUE, size=15, bold=True)
        if k:
            s.text(x, y0 + 28, num(k) if k < 16 else t['along'].format(num(k)), INK, size=15)
    s.poly([(x0 - 14, y0 - 2), (x0 - 14, y0 - 16), (x0, y0 - 16)], stroke=INK, width=2, closed=False)
    s.dot(*raisin, '#6b4a3a', 9)
    s.text(raisin[0] + 18, raisin[1] - 8, t['raisin'], '#6b4a3a', at='start', size=17, bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 300)
    x0, w, h = 150, 62, 44
    s.text(x0 + 2 * w, 28, t['columns'], GREY, size=16)
    s.text(560, 28, t['ask'], GREY, size=16)
    for r, (name, k, pattern) in enumerate(zip('abc', SECRETS, PATTERNS, strict=True)):
        y = 44 + r * (h + 8)
        s.text(x0 - 14, y + 28, t['times'].format(num(k), name), INK, at='end', size=16)
        for c, v in enumerate(pattern):
            s.cell(x0 + c * w, y, w - 4, h, num(k * v), fill=BLUE if v > 0 else ORANGE, opacity=.18 + .05 * k)
        total = dot(pattern, STRIP)
        s.text(560, y + 19, t['sums'].format(name, num(total)), INK, size=16)
        s.text(560, y + 39, t['answer'].format(num(total), num(total // 4)), GREEN, size=16, bold=True)
    y = 44 + 3 * (h + 8) + 14
    s.line(x0 - 6, y - 10, x0 + 4 * w + 2, y - 10, INK, 2)
    s.text(x0 - 14, y + 28, t['strip'], INK, at='end', size=16, bold=True)
    for c, v in enumerate(STRIP):
        s.cell(x0 + c * w, y, w - 4, h, num(v), fill=PALE if v == 0 else BLUE if v > 0 else ORANGE, opacity=.35, bold=True)
    s.path(f'M {x0 + 4 * w + 14} {y + 22} H 455 V 66 H 470', stroke=GREY, width=2)
    s.poly([(470, 60), (482, 66), (470, 72)], fill=GREY)
    return s


def road(t, num):
    s = Sheet(700, 400)
    p = lambda x, y: (150 + 62 * (x - 8), 340 - 62 * (y - 8))  # noqa: E731
    for k in range(8, 14):
        s.line(*p(k, 8), *p(k, 13), PALE, 1.2)
        s.line(*p(8, k), *p(13, k), PALE, 1.2)
        s.text(p(k, 8)[0], p(k, 8)[1] + 22, num(k), GREY, size=15)
        s.text(p(8, k)[0] - 12, p(8, k)[1] + 5, num(k), GREY, at='end', size=15)
    s.text(p(10.5, 8)[0], 386, t['first'], INK, size=16)
    s.text(p(8, 13)[0] - 30, 14, t['second'], INK, at='start', size=16)
    s.line(*p(8, 8), *p(13, 13), SAND, 13)
    s.line(*p(8, 8), *p(13, 13), INK, 1.6, '7 6')
    for k in (10, 11, 12):
        s.dot(*p(k, k), INK, 5)
        s.text(p(k, k)[0] + 14, p(k, k)[1] + 20, t['pair'].format(num(k), num(k)), INK, at='start', size=15)
    s.text(p(13, 12.4)[0] + 14, p(13, 12.4)[1], t['same'], INK, at='start', size=16)
    s.dot(*p(10, 12), ORANGE, 8)
    s.text(p(10, 12)[0], p(10, 12)[1] - 16, t['note'], ORANGE, size=17, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pivot, table, strips, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
