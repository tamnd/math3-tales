"""The six pictures of the workshop of P1 9."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import MANY, QUINCE, die, evening, faces, value

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
BAKER = ('edmund', dict(h=130, coat='#e9e3d6', hair='#6b4a30'))
ARTHUR = ('dealer', dict(h=136, coat='#4a4f6a', hair='#3d3a40'))
TEXT = {
    'en': dict(
        valid='probably', die=['die 1', 'die 2'], page='pages after the first', family='family', stopped='more than 10: stop here',
        gone='empty page', line='the line', curve='G(s)', meet='first meeting: ½', display='display', peg='heads', heads='heads: upstream', tails='tails: downstream',
        titles=['The baker with a loaf stands at a table with eight cards, Alice beside him, and Oliver spreads his arms before the plate on the cupboard',
                'Two trays with cards. Die 1 has the cards s and 1 + s and the faces 1 and 2. Die 2 has the other cards and 18 faces',
                'Twenty rows of small squares with numbers. Eleven rows end with a black square, nine with an orange one',
                'A curve that begins at one quarter, a diagonal line, and a staircase between them that climbs from 0 to one half',
                'A display with the digits 1 04 06 04 01, and under it a rail with five pegs and the tickets 1, 4, 6, 4 and 1',
                'Night at a river. Arthur stands on a landing stage with a lantern and tosses a coin, and a small ferry waits']),
    'vi': dict(
        valid='có lẽ có', die=['xúc xắc 1', 'xúc xắc 2'], page='số trang sau trang đầu', family='gia đình', stopped='hơn 10: dừng ở đây',
        gone='trang trống', line='đường chéo', curve='G(s)', meet='gặp nhau: ½', display='màn hình', peg='số mặt ngửa', heads='ngửa: ngược dòng', tails='sấp: xuôi dòng',
        titles=['Bác thợ làm bánh cầm ổ bánh đứng bên bàn có tám tấm bìa, Alice đứng cạnh, còn Oliver dang tay che tấm biển trên tủ',
                'Hai khay bìa. Xúc xắc 1 có hai tấm s và 1 + s, các mặt là 1 và 2. Xúc xắc 2 có những tấm còn lại và 18 mặt',
                'Hai mươi hàng hình vuông nhỏ có ghi số. Mười một hàng kết thúc bằng hình đen, chín hàng kết thúc bằng hình cam',
                'Đường cong bắt đầu ở một phần tư, đường chéo, và cầu thang ở giữa đi từ 0 lên đến một nửa',
                'Màn hình có các chữ số 1 04 06 04 01, bên dưới là thanh năm mấu với các thẻ 1, 4, 6, 4 và 1',
                'Ban đêm bên sông. Arthur đứng ở bến, cầm đèn và tung đồng xu, một chiếc phà nhỏ đang đợi']),
}
NAMES = ('1 + s', '1 + s + s²', '1 − s + s²')


def cards(s, x, y, names):
    for words in names:
        w = {1: 34, 5: 64, 10: 100}[len(words)]
        s.rect(x, y, w, 36, '#fff', ORANGE if words == NAMES[2] else BLUE, 2.5, r=5)
        s.text(x + w / 2, y + 24, words, size=15, bold=True)
        x += w + 6


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 290, '#f1efe8')
    s.rect(0, 290, 700, 50, '#d9d2c2')
    ONE['cupboard'](s, 536, 50, 142, 242, 7)
    s.rect(566, 176, 82, 56, '#f6f1e6', INK, 1.5, r=2)

    s.add(kit.person('oliver', 606, 300, .95, -1, 8))
    s.line(600, 228, 646, 222, '#2f6f8f', 8)
    s.dot(648, 222, '#f0cba8', 4)
    s.add(kit.person(BAKER, 74, 296, 1.05, 1, -20), kit.person('alice', 478, 296, .95, -1, -10))
    s.path('M96 214q0 -22 30 -22h26q30 0 30 22z', '#c98d4b', INK, 1.5)
    for x in (120, 138, 156):
        s.line(x, 197, x + 6, 208, INK, 1.2)
    s.rect(140, 214, 312, 10, '#8a6a42', INK, 1.8)
    for x in (156, 428):
        s.rect(x, 224, 10, 68, '#8a6a42', INK, 1.8)
    for i, words in enumerate(('s', 's', *(n for n in NAMES for _ in range(2)))):
        col, row = i // 2, i % 2
        x, w = (186, 222, 278, 356)[col], (30, 50, 72, 72)[col]
        s.rect(x, 128 + 42 * row, w, 32, '#fff', ORANGE if col == 3 else BLUE, 2, r=4)
        s.text(x + w / 2, 149 + 42 * row, words, size=13, bold=True)
    s.rect(28, 40, 116, 62, '#fff', '#a9843a', 6, r=2)
    s.text(86, 77, t['valid'], ONE['RED'], bold=True, size=16)
    s.save('01', lang, next(names))

    s = Sheet(700, 300)
    for d, share in enumerate(((1, 0, 0), (1, 2, 2))):
        y = 12 + 142 * d
        s.rect(10, y, 680, 130, SAND, GREY, 1.2, r=8)
        s.text(24, y + 38, t['die'][d], at='start', bold=True)
        cards(s, 88 if lang == 'en' else 118, y + 14, ['s'] + [n for n, m in zip(NAMES, share, strict=True) for _ in range(m)])
        for m, k in enumerate(faces(die(share))):
            s.rect(24 + 36.4 * m, y + 74, 32, 38, '#fff', INK, 1.5, r=5)
            s.text(40 + 36.4 * m, y + 99, k, size=16)
    s.save('02', lang, next(names))

    s = Sheet(700, 470)
    rows = evening()
    longest = max(map(len, rows))
    for i, row in enumerate(rows):
        y = 44 + 19 * i
        s.text(112, y + 14, i + 1, GREY, at='end', size=14)
        for r, n in enumerate(row):
            colour = '#2b2a28' if n == 0 else ORANGE if n > MANY else '#fff'
            s.rect(122 + 31 * r, y, 29, 17, colour, INK, 1, r=2, opacity=.9 if n > MANY else 1)
            s.text(136.5 + 31 * r, y + 13.5, n, '#fff' if n == 0 or n > MANY else INK, size=13)
    for r in range(longest):
        s.text(136.5 + 31 * r, 36, r, GREY, size=14)
    s.text(122 + 15.5 * longest, 16, t['page'], size=15)
    s.text(112, 16, t['family'], at='end', size=15)
    s.rect(130, 438, 29, 17, '#2b2a28', INK, 1, r=2)
    s.text(168, 452, t['gone'], at='start', size=15)
    s.rect(300, 438, 29, 17, ORANGE, INK, 1, r=2, opacity=.9)
    s.text(338, 452, t['stopped'], at='start', size=15)
    s.save('03', lang, next(names))

    s = Sheet(700, 370)
    q = Plane(200, 330, 300, 300)
    s.line(*q(0, 0), *q(1.04, 0), GREY, 1.5)
    s.line(*q(0, 0), *q(0, 1.04), GREY, 1.5)
    for v, words in ((.25, '¼'), (.5, '½'), (1, '1')):
        s.line(*q(v, 0), *q(v, 1), PALE, 1)
        s.line(*q(0, v), *q(1, v), PALE, 1)
        s.text(q(v, 0)[0], 352, words, GREY)
        s.text(190, q(0, v)[1] + 5, words, GREY, at='end')
    s.line(*q(0, 0), *q(1, 1), GREY, 2, '6 5')
    s.curve([q(i / 40, float(value(QUINCE, i / 40))) for i in range(41)], BLUE, 3)
    p, stairs = 0., [q(0, 0)]
    for _ in range(30):
        r = float(value(QUINCE, p))
        stairs += [q(p, r), q(r, r)]
        p = r
    s.poly(stairs, stroke=ORANGE, width=2.2, closed=False)
    s.dot(*q(.5, .5), ORANGE, 7)
    s.text(q(.5, 0)[0] + 16, q(0, .44)[1], t['meet'], ORANGE, at='start', bold=True)
    s.text(q(.2, 0)[0], q(0, .37)[1], t['curve'], BLUE, bold=True)
    s.text(q(.78, 0)[0], q(0, .86)[1], t['line'], GREY, at='end', size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 300)
    s.rect(60, 34, 580, 84, '#dfe8d2', INK, 2.5, r=8)
    s.text(350, 24, t['display'], GREY, size=15)
    s.line(80, 178, 620, 178, INK, 5)
    for i, (digits, n) in enumerate((('1', 1), ('04', 4), ('06', 6), ('04', 4), ('01', 1))):
        x = 122 + 114 * i
        s.text(x, 92, digits, size=44, bold=True)
        s.line(x, 124, x, 166, GREY, 1.5, '4 4')
        s.line(x, 180, x, 200, INK, 3)
        ONE['ticket'](s, x, 200, str(n), 56, 34, BLUE if i % 2 else ORANGE, True, 18)
        s.text(x, 262, 4 - i, GREY, size=16)
    s.text(350, 288, t['peg'], GREY, size=15)
    s.save('05', lang, next(names))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#232a3f')
    for x, y in ((60, 40), (150, 84), (250, 30), (330, 70), (560, 36), (640, 92), (470, 60)):
        s.dot(x, y, '#e9e3c8', 2)
    s.path('M0 150Q160 122 330 146T700 136V200H0z', '#1a2032')
    s.rect(0, 190, 700, 140, '#33476b')
    for x, y, w in ((300, 214, 70), (420, 300, 90), (600, 226, 60), (330, 262, 50), (560, 312, 70)):
        s.line(x, y, x + w, y, '#5e78a5', 2)
    s.rect(0, 254, 250, 12, '#8a6a42', INK, 1.5)
    for x in (30, 120, 220):
        s.rect(x, 266, 10, 64, '#6b5132', INK, 1.5)
    s.dot(202, 206, '#f5d98a', 34)
    s.rect(192, 190, 20, 30, '#f2b632', INK, 2, r=3)
    s.line(202, 190, 202, 172, INK, 2)
    s.add(kit.person(ARTHUR, 156, 256, 1.1, 1, -2))
    s.line(152, 164, 124, 126, '#4a4f6a', 9)
    s.dot(122, 122, '#f0cba8', 5)
    s.dot(118, 72, '#d9b25a', 11)
    s.path('M376 250h196l-24 40h-148z', '#7a4b2e', INK, 2)
    s.rect(420, 214, 92, 36, '#b98a55', INK, 2)
    for x in (430, 460, 490):
        s.rect(x, 222, 14, 14, '#f5d98a', INK, 1.2)
    s.arrow(600, 176, 670, 176, '#e9e3c8', 2.5, head=9)
    s.arrow(340, 176, 270, 176, '#e9e3c8', 2.5, head=9)
    s.text(670, 162, t['heads'], '#e9e3c8', at='end', size=15)
    s.text(270, 162, t['tails'], '#e9e3c8', at='start', size=15)
    s.save('06', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
