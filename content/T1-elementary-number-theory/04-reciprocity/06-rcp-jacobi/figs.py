"""The seven pictures of T1 4.6: the pear, the dial with 15 marks, four turns, the staircase, two ways to ask, four fields, the road."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import QUARTERS, ROWS, quick

HE = ('bernard', dict(coat='#5d7a3a'))
STONE, GRASS, SKY, PEACH = '#efece4', '#d5e2c4', '#cfe0f2', '#f6d3b0'
TEXT = {
    'en': dict(
        no='No!', yes='square', fake='product says yes, no square', minus='product says no', none='common factor with 15',
        turn='the sign changes', same='it stays', sum=['two changes', 'cancel out'], leaves=['7 leaves 3', '11 leaves 3'], under=['3 leaves 3', '5 leaves 1'],
        step=['turn, reduce', 'take out 2', 'turn, reduce', 'turn, reduce', 'turn, reduce', 'turn, reduce', '2 · 2 · 2'], at='for', end='three changes: no',
        ask='Is 893 prime? Ask it about 2.', stair=['the staircase', '893 leaves 5 by eight', '−1, the place 892'], power=['the power', '2 to the exponent 446', 'stops at 747'], end2='892 is not 747: 893 is not prime',
        says=['19 says yes', '19 says no'], tells=['47 says yes', '47 says no'], symbol='symbol', real='squares', false='false yes',
        road=[('A pear', 'no times no is plus'), ('A symbol', 'multiply the answers'), ('No is certain', 'yes is only perhaps'),
              ('The law stays', 'threes cancel in pairs'), ('Quick stairs', 'no primes needed'), ('A test', 'compare with the power')],
        titles=['A bare pear tree. Oliver stands under it with a stalk in his hand, Pirrakarr on the left and Alice on the right call No, and minus one stands above each of them',
                'A dial with fifteen marks. 1 and 4 are blue, 2 and 8 have a blue ring, 7, 11, 13 and 14 are orange, the others are white',
                'A table with 7 and 11 on the left and 3 and 5 at the top. In the column of 3 the sign changes twice, in the column of 5 it stays',
                'A staircase of symbols from 1001 for 9907 down to 8 for 29. The last step has three changes of sign and ends with no',
                'From one question two arrows lead to two boxes, one with the place 892 and one with the place 747. Below them stands that 893 is not prime',
                'A square with four fields of 207 numbers each. The fields yes yes and no no are blue and have the symbol plus one. Only the first holds squares',
                'Six steps: a pear, a symbol, no is certain, the law stays, quick stairs, a test']),
    'vi': dict(
        no='Không!', yes='số chính phương', fake='tích nói có, mà không phải', minus='tích nói không', none='có ước chung với 15',
        turn='đổi dấu', same='giữ nguyên', sum=['đổi hai lần', 'thì như cũ'], leaves=['7 dư 3', '11 dư 3'], under=['3 dư 3', '5 dư 1'],
        step=['lật, rút gọn', 'bỏ thừa số 2', 'lật, rút gọn', 'lật, rút gọn', 'lật, rút gọn', 'lật, rút gọn', '2 · 2 · 2'], at='trên', end='đổi dấu ba lần: không',
        ask='893 có nguyên tố không? Hỏi về số 2.', stair=['cầu thang', '893 chia tám dư 5', '−1, tức vị trí 892'], power=['lũy thừa', '2 mũ 446', 'dừng ở 747'], end2='892 khác 747: 893 không nguyên tố',
        says=['19 nói có', '19 nói không'], tells=['47 nói có', '47 nói không'], symbol='ký hiệu', real='số chính phương', false='chữ có giả',
        road=[('Quả lê', 'trừ nhân trừ ra cộng'), ('Một ký hiệu', 'nhân các câu trả lời'), ('Không là chắc', 'có mới là có lẽ'),
              ('Luật vẫn đúng', 'các số dư 3 khử nhau'), ('Cầu thang nhanh', 'chẳng cần thừa số'), ('Một phép thử', 'so với lũy thừa')],
        titles=['Cây lê trụi quả. Oliver đứng dưới cây, tay cầm cái cuống, ông Pirrakarr bên trái và Alice bên phải cùng gọi Không, trên đầu mỗi người có số trừ một',
                'Mặt đồng hồ mười lăm vạch. 1 và 4 màu xanh, 2 và 8 có viền xanh, 7, 11, 13 và 14 màu cam, các số còn lại màu trắng',
                'Bảng có 7 và 11 bên trái, 3 và 5 ở trên. Trong cột 3 dấu đổi hai lần, trong cột 5 dấu giữ nguyên',
                'Cầu thang ký hiệu từ 1001 trên mặt 9907 vạch xuống 8 trên mặt 29 vạch. Bậc cuối đổi dấu ba lần và kết thúc bằng không',
                'Từ một câu hỏi có hai mũi tên dẫn tới hai ô, một ô có vị trí 892, một ô có vị trí 747. Bên dưới ghi 893 không nguyên tố',
                'Hình vuông có bốn ô, mỗi ô 207 số. Ô có có và ô không không màu xanh, ký hiệu bằng cộng một. Chỉ ô đầu chứa số chính phương',
                'Sáu bước: quả lê, một ký hiệu, không là chắc, luật vẫn đúng, cầu thang nhanh, một phép thử']),
}


def at(x, y, r, k, n):
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def pear(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 300, '#eaf1f3', 'none')
    s.path('M0 292Q350 262 700 292V350H0Z', GRASS)
    s.path('M392 306C400 230 388 190 396 120H416C414 190 420 230 428 306Z', '#7a5a3c', INK, 1.5)
    for x, y, r in ((340, 84, 46), (400, 60, 56), (462, 82, 48), (402, 108, 50)):
        s.dot(x, y, '#7f9b52', r)
    for x, y in ((330, 66), (372, 92), (418, 44), (446, 100), (476, 66), (396, 118)):
        s.path(f'M{x} {y}q10 -8 18 0q-8 8 -18 0Z', '#a9bd76')
    s.line(470, 112, 474, 134, '#5b4630', 2.5)
    s.add(kit.person(HE, 130, 330, 1.05, 1, 40))
    s.add(kit.person('oliver', 320, 326, .92, 1, 40))
    s.add(kit.person('alice', 560, 326, .92, -1, 40))
    hx, hy = 356, 222
    s.path(f'M{hx} {hy}Q{hx + 3} {hy - 14} {hx + 11} {hy - 20}', stroke='#4a3521', width=3.5)
    s.path(f'M{hx - 6} {hy + 5}Q{hx} {hy - 6} {hx + 6} {hy + 5}Q{hx} {hy + 11} {hx - 6} {hy + 5}Z', '#e3c65a', INK, 1)
    for x in (130, 600):
        s.rect(x - 56, 20, 112, 70, '#fff', INK, 1.8, 14)
        s.text(x, 48, t['no'], size=18, bold=True)
        s.text(x, 78, '−1', ORANGE, size=22, bold=True)
    s.poly([(122, 90), (138, 90), (130, 108)], '#fff', INK, 1.5)
    s.poly([(576, 90), (592, 90), (574, 110)], '#fff', INK, 1.5)
    return s


def dial(t, num):
    s = Sheet(700, 350)
    x, y, r = 190, 176, 134
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 28}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
    kind = {a: 'yes' if q else 'fake' if m == 1 else 'minus' for a, _, _, m, q in ROWS}
    look = {'yes': (BLUE, INK, 1.4, '#fff'), 'fake': (SKY, BLUE, 4, INK), 'minus': (ORANGE, INK, 1.4, '#fff'), 'none': ('#fff', GREY, 1.4, INK)}
    for k in range(15):
        fill, edge, w, ink = look[kind.get(k, 'none')]
        cx, cy = at(x, y, r, k, 15)
        s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="19" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>')
        s.text(cx, cy + 6, k, ink, bold=True)
    for k, what in enumerate(('yes', 'fake', 'minus', 'none')):
        fill, edge, w, _ = look[what]
        yy = 104 + 48 * k
        s.add(f'<circle cx="408" cy="{yy}" r="14" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>')
        s.text(434, yy + 6, t[what], at='start')
    return s


def pairs(t, num):
    s = Sheet(700, 260)
    x0, y0, w, h = 180, 66, 170, 76
    for j, p in enumerate((3, 5)):
        s.text(x0 + w * (j + .5), 28, p, size=20, bold=True)
        s.text(x0 + w * (j + .5), 52, t['under'][j], size=15)
    for i, q in enumerate((7, 11)):
        s.text(60, y0 + h * (i + .5) + 7, q, size=20, bold=True)
        s.text(122, y0 + h * (i + .5) + 6, t['leaves'][i], size=15)
        for j, p in enumerate((3, 5)):
            flips = q % 4 == p % 4 == 3
            s.rect(x0 + w * j, y0 + h * i, w, h, PEACH if flips else SKY, INK, 1.5)
            s.text(x0 + w * (j + .5), y0 + h * (i + .5) - 2, '−' if flips else '+', ORANGE if flips else BLUE, size=26, bold=True)
            s.text(x0 + w * (j + .5), y0 + h * (i + .5) + 24, t['turn' if flips else 'same'], size=15)
    s.arrow(530, 142, 566, 142, INK, 2.5)
    s.text(636, 126, '(−) · (−) = +', size=17, bold=True)
    for k, words in enumerate(t['sum']):
        s.text(636, 156 + 22 * k, words, size=16)
    s.text(265, 246, '77 = 7 · 11,  15 = 3 · 5', size=16)
    return s


def stairs(t, num):
    s = Sheet(700, 420)
    tops = ((1001, 9907), (898, 1001), (449, 1001), (103, 449), (37, 103), (29, 37), (8, 29))
    met = quick(1001, 9907)[1]
    assert (898, 1001) in met and (103, 449) in met and (8, 29) in met
    for k, (a, n) in enumerate(tops):
        x, y = 20 + 66 * k, 24 + 54 * k
        last = k == 6
        s.rect(x, y, 170, 42, PEACH if last else SKY if k % 2 else '#fff', INK, 1.6, 6)
        s.text(x + 85, y + 27, f'{a} {t["at"]} {n}', bold=True)
        if not last:
            s.path(f'M{x + 172} {y + 21}H{x + 204}V{y + 48}', stroke=INK, width=2.2)
            s.poly([(x + 204, y + 53), (x + 199, y + 44), (x + 209, y + 44)], INK)
            s.text(x + 214, y + 26, t['step'][k], at='start', size=16)
        else:
            s.text(x + 85, y + 64, t['step'][k] + ',  ' + t['end'], ORANGE, size=16, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 300)
    s.rect(180, 14, 340, 44, STONE, INK, 2, 8)
    s.text(350, 42, t['ask'], size=17, bold=True)
    for x, words, fill, edge in ((60, t['stair'], SKY, BLUE), (390, t['power'], PEACH, ORANGE)):
        s.rect(x, 104, 250, 104, fill, edge, 2, 8)
        for k, v in enumerate(words):
            s.text(x + 125, 133 + 29 * k, v, size=17, bold=k == 2, italic=k == 0)
    s.arrow(290, 62, 210, 100, INK, 2.5)
    s.arrow(410, 62, 490, 100, INK, 2.5)
    s.text(350, 166, '≠', size=30, bold=True)
    s.arrow(350, 184, 350, 234, INK, 2.5)
    s.rect(160, 238, 380, 44, '#fff', INK, 2, 8)
    s.text(350, 266, t['end2'], size=17, bold=True)
    return s


def fields(t, num):
    s = Sheet(700, 290)
    x0, y0, w, h = 190, 44, 220, 110
    for j, (e, words) in enumerate(zip((1, -1), t['tells'], strict=True)):
        s.text(x0 + w * (j + .5), 30, words, size=16, bold=True)
        for i, d in enumerate((1, -1)):
            x, y, good = x0 + w * j, y0 + h * i, d * e == 1
            s.rect(x, y, w, h, SKY if good else PEACH, INK, 1.6)
            s.text(x + w / 2, y + 40, QUARTERS[d, e], size=22, bold=True)
            s.text(x + w / 2, y + 66, f'{t["symbol"]} {"+1" if good else "−1"}', BLUE if good else '#b5521b', size=16)
            if good:
                s.text(x + w / 2, y + 92, t['real'] if d == 1 else t['false'], size=16, bold=True)
    for i, words in enumerate(t['says']):
        s.text(178, y0 + h * (i + .5) + 6, words, at='end', size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((pear, dial, pairs, stairs, ways, fields, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
