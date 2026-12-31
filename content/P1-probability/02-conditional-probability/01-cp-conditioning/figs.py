"""The pictures of P1 2.1: a hundred cabs, a ruler, a list of suspects and two tokens. All numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AFTER, BAG, BUN, CABS, count, round_lamp, yellow

GOLD, RED = '#f0c02a', '#b83a2e'
TEXT = {
    'en': dict(
        round='round lamp', square='square lamp', yellow='yellow', blue='blue', left='30 are left: 6 yellow, 24 blue', before='before', after='after',
        cut='square lamp: 0.70, crossed out', wide='all divided by 0.30', people=dict(cat='the cat', doorman='the doorman', clerk='the clerk', oliver='Oliver'), out='crossed out', sum='sum', monday='on Monday', news='after the news',
        crowd1='10 yellow cabs', crowd2='30 cabs with a round lamp', six='6 of 10', thirty='6 of 30',
        cabs='cabs', nothing='nothing known', lamp='lamp', bell='bell', of='yellow', first='first token (Alice)', second='second token (Oliver)', r='r', b='b', red='red', stays='second token red: 12 ways', both='both red: 6 ways',
        road=[('The cases', '100 cabs, equal weights'), ('A new fact', 'cross out the others'), ('Divide', 'by the sum that stays'), ('Two directions', 'six of ten, six of thirty'), ('One more fact', 'the order is free'), ('Knowledge', 'also from later things')],
        titles=['A hundred small cabs in ten rows. The first row is yellow, the others are blue. Some have a round lamp and some a square one', 'The same hundred cabs. Seventy with a square lamp are pale and crossed out. Six yellow and twenty-four blue ones are left',
                'A bar of length 1 with the parts 0.06, 0.24 and 0.70. Below it the first two parts are stretched to the whole length, 0.20 and 0.80', 'Bars for four suspects. Before: cat 1/2, doorman 1/4, clerk 1/8, Oliver 1/8. After: the cat is crossed out, doorman 1/2, clerk 1/4, Oliver 1/4',
                'Two crowds of cabs. Left ten yellow cabs, six with a round lamp. Right thirty cabs with a round lamp, six of them yellow. The six are framed both times', 'From 100 cabs two ways lead to the same 12: by the lamp over 30 cabs with the chance 1/5, or by the bell over 30 cabs with 1/6. At the end the chance is 1/4',
                'A square of five rows and five columns for two tokens. Twelve fields with a red second token stay, and six of them have a red first token too', 'Six steps: the cases, a new fact, divide, two directions, one more fact, knowledge']),
    'vi': dict(
        round='đèn tròn', square='đèn vuông', yellow='xe vàng', blue='xe xanh', left='còn 30 xe: 6 vàng, 24 xanh', before='trước', after='sau',
        cut='đèn vuông: 0,70, bị gạch', wide='chia tất cả cho 0,30', people=dict(cat='con mèo', doorman='người gác cửa', clerk='viên thư ký', oliver='Oliver'), out='đã gạch', sum='tổng', monday='hôm thứ hai', news='sau tin về con mèo',
        crowd1='10 xe vàng', crowd2='30 xe đèn tròn', six='6 trên 10', thirty='6 trên 30',
        cabs='xe', nothing='chưa biết gì', lamp='đèn', bell='chuông', of='xe vàng', first='thẻ đầu (Alice)', second='thẻ thứ hai (Oliver)', r='đ', b='x', red='đỏ', stays='thẻ thứ hai đỏ: 12 cách', both='cả hai đỏ: 6 cách',
        road=[('Các trường hợp', '100 xe, trọng số bằng nhau'), ('Biết thêm', 'gạch những xe khác'), ('Chia', 'cho tổng còn lại'), ('Hỏi hai chiều', '6 trên 10, 6 trên 30'), ('Biết thêm nữa', 'thứ tự nào cũng được'), ('Điều ta biết', 'kể cả từ việc xảy ra sau')],
        titles=['Một trăm chiếc taxi nhỏ xếp thành mười hàng. Hàng đầu màu vàng, các hàng khác màu xanh. Xe có đèn tròn, xe có đèn vuông', 'Vẫn một trăm chiếc ấy. Bảy mươi xe đèn vuông mờ đi và bị gạch. Còn sáu xe vàng và hai mươi bốn xe xanh',
                'Một thanh dài 1 chia thành ba phần 0,06, 0,24 và 0,70. Bên dưới, hai phần đầu được phóng cho dài bằng cả thanh, thành 0,20 và 0,80', 'Các thanh của bốn kẻ tình nghi. Trước: con mèo 1/2, người gác cửa 1/4, thư ký 1/8, Oliver 1/8. Sau: con mèo bị gạch, người gác cửa 1/2, thư ký 1/4, Oliver 1/4',
                'Hai đám xe. Bên trái là mười xe vàng, sáu xe có đèn tròn. Bên phải là ba mươi xe đèn tròn, sáu xe màu vàng. Cả hai bên, sáu xe ấy đều được đóng khung', 'Từ 100 xe có hai đường dẫn đến cùng 12 xe: qua cái đèn, còn 30 xe, xác suất 1/5, hoặc qua cái chuông, còn 30 xe, xác suất 1/6. Cuối cùng xác suất là 1/4',
                'Một ô vuông năm hàng năm cột cho hai tấm thẻ. Mười hai ô có thẻ thứ hai đỏ được giữ lại, trong đó sáu ô có thẻ đầu cũng đỏ', 'Sáu bước: các trường hợp, biết thêm, chia, hỏi hai chiều, biết thêm nữa, điều ta biết']),
}


def cab(s, x, y, colour, lamp, gone=False):
    """A small cab with its lamp. (x, y) is the middle of the ground under it."""
    c, edge = (PALE, '#c4c4c4') if gone else (GOLD if colour == 'yellow' else BLUE, INK)
    s.path(f'M{x - 22} {y - 4}v-9q0 -3 4 -3h4l5 -8h14l6 8h6q5 0 5 5v7z', c, edge, 1.2)
    if lamp == 'round':
        s.add(f'<circle cx="{x - 1}" cy="{y - 28}" r="4.2" fill="{"#fff" if gone else ORANGE}" stroke="{edge}" stroke-width="1.2"/>')
    else:
        s.rect(x - 5, y - 32, 8, 8, '#fff', edge, 1.2)
    for dx in (-13, 12):
        s.add(f'<circle cx="{x + dx}" cy="{y - 4}" r="4" fill="{edge}"/>')
    if gone:
        s.line(x - 24, y - 4, x + 24, y - 26, GREY, 1.5)


def fleet():
    out = []
    for colour in ('yellow', 'blue'):
        for lamp in ('round', 'square'):
            out += [(colour, lamp)] * sum(n for k, n in CABS.items() if k[:2] == (colour, lamp))
    return out


def town(t, crossed):
    s = Sheet(700, 444)
    for i, (colour, lamp) in enumerate(fleet()):
        cab(s, 44 + 68 * (i % 10), 48 + 38 * (i // 10), colour, lamp, crossed and lamp == 'square')
    if crossed:
        s.text(350, 432, t['left'], bold=True)
    else:
        for x, lamp, w in ((190, 'round', t['round']), (420, 'square', t['square'])):
            if lamp == 'round':
                s.add(f'<circle cx="{x}" cy="427" r="6" fill="{ORANGE}" stroke="{INK}" stroke-width="1.2"/>')
            else:
                s.rect(x - 6, 421, 12, 12, '#fff', INK, 1.2)
            s.text(x + 14, 432, w, at='start')
    return s


def weights(t, num):
    s = Sheet(700, 250)
    a, b = count(yellow, round_lamp) / 100, count(round_lamp) / 100
    x0, w = 40, 620
    s.text(x0, 30, t['before'], at='start', bold=True)
    s.rect(x0, 42, w * a, 44, GOLD, INK)
    s.rect(x0 + w * a, 42, w * (b - a), 44, BLUE, INK, opacity=.75)
    s.rect(x0 + w * b, 42, w * (1 - b), 44, PALE, GREY)
    s.text(x0 + w * a / 2, 70, num(a, 2), size=14)
    s.text(x0 + w * (a + b) / 2, 70, num(b - a, 2), '#fff', bold=True)
    s.text(x0 + w * (1 + b) / 2, 70, t['cut'])
    s.line(x0, 90, x0, 156, GREY, 1.5, '4 4')
    s.line(x0 + w * a, 90, x0 + w * a / b, 156, GREY, 1.5, '4 4')
    s.line(x0 + w * b, 90, x0 + w, 156, GREY, 1.5, '4 4')
    s.text(x0 + 330, 146, t['wide'])
    s.rect(x0, 160, w * a / b, 44, GOLD, INK)
    s.rect(x0 + w * a / b, 160, w * (1 - a / b), 44, BLUE, INK, opacity=.75)
    s.text(x0 + w * a / b / 2, 188, num(a / b, 2), bold=True)
    s.text(x0 + w * (1 + a / b) / 2, 188, num(1 - a / b, 2), '#fff', bold=True)
    s.text(x0, 230, t['after'], at='start', bold=True)
    s.text(x0 + w * a / b / 2 + 20, 230, t['yellow'])
    s.text(x0 + w * (1 + a / b) / 2, 230, t['blue'])
    return s


def bun(t, num):
    s = Sheet(700, 236)
    for x, w, title in ((150, BUN, t['monday']), (440, AFTER, t['news'])):
        s.text(x, 28, title, at='start', bold=True)
        s.line(x, 40, x, 220, GREY, 1.5)
        for i, who in enumerate(BUN):
            y = 50 + 44 * i
            if x == 150:
                s.text(138, y + 20, t['people'][who], at='end', bold=who == 'oliver')
            if who in w:
                s.bar(x, y, 380 * w[who], 28, ORANGE if who == 'oliver' else BLUE, .85)
                s.text(x + 380 * float(w[who]) + 10, y + 20, f'{w[who].numerator}/{w[who].denominator}', at='start', bold=True)
            else:
                s.text(x + 10, y + 19, t['out'], INK, at='start', italic=True)
    return s


def crowds(t, num):
    s = Sheet(700, 300)
    s.text(150, 28, t['crowd1'], bold=True)
    s.text(500, 28, t['crowd2'], bold=True)
    s.rect(16, 40, 268, 206, SAND, GREY, 1.5, 12)
    s.rect(312, 40, 372, 206, SAND, GREY, 1.5, 12)
    for i in range(10):
        row, col = divmod(i, 4)
        if i < 6:
            s.rect(30 + 61 * col, 50 + 62 * row, 56, 43, '#fbe3cc', ORANGE, 2.5, 5)
        cab(s, 58 + 61 * col, 88 + 62 * row, 'yellow', 'round' if i < 6 else 'square')
    for i in range(30):
        row, col = divmod(i, 6)
        if i < 6:
            s.rect(320 + 60 * col, 45, 56, 40, '#fbe3cc', ORANGE, 2.5, 5)
        cab(s, 348 + 60 * col, 82 + 39 * row, 'yellow' if i < 6 else 'blue', 'round')
    s.text(150, 278, t['six'], bold=True, size=20)
    s.text(500, 278, t['thirty'], bold=True, size=20)
    return s


def orders(t, num):
    s = Sheet(700, 290)

    def box(x, y, cabs, share, name, w=150):
        s.rect(x, y, w, 84, SAND, INK, r=10)
        s.text(x + w / 2, y + 24, name, size=15)
        s.text(x + w / 2, y + 48, f'{cabs} {t["cabs"]}', bold=True)
        s.text(x + w / 2, y + 71, f'{t["of"]}: {share}', size=15)
    box(10, 100, 100, '1/10', t['nothing'])
    box(265, 14, 30, '1/5', t['lamp'])
    box(265, 188, 30, '1/6', t['bell'])
    box(530, 100, 12, '1/4', f'{t["lamp"]} + {t["bell"]}', 166)
    s.arrow(166, 126, 258, 66, ORANGE)
    s.arrow(166, 162, 258, 222, BLUE)
    s.arrow(422, 66, 523, 126, BLUE)
    s.arrow(422, 222, 523, 162, ORANGE)
    s.text(192, 84, t['lamp'], at='end', size=15)
    s.text(192, 214, t['bell'], at='end', size=15)
    s.text(500, 84, t['bell'], at='start', size=15)
    s.text(500, 214, t['lamp'], at='start', size=15)
    return s


def tokens(t, num):
    s = Sheet(700, 330)
    s.text(274, 26, t['second'], bold=True)
    x0, y0, w = 146, 74, 50
    s.text(20, 206, t['first'].split(' (')[0], at='start', bold=True, size=15)
    s.text(20, 228, '(Alice)', at='start', size=15)

    def token(x, y, k):
        s.dot(x, y, RED if k == 'r' else BLUE, 13, t['r' if k == 'r' else 'b'])
    for i, k in enumerate(BAG):
        token(x0 + w * i + 27, 52, k)
        token(x0 - 18, y0 + w * i + 25, k)
    for i, a in enumerate(BAG):
        for j, b in enumerate(BAG):
            x, y = x0 + w * j + 3, y0 + w * i + 3
            if i == j:
                s.line(x + 12, y + 22, x + 32, y + 22, '#c4c4c4', 2)
                continue
            stay = b == 'r'
            s.rect(x, y, w - 6, w - 6, ORANGE if stay and a == 'r' else '#f3cfa6' if stay else PALE, GREY, 1, 5)
    s.rect(430, 110, 26, 26, ORANGE, GREY, 1, 5)
    s.text(466, 129, t['both'], at='start')
    s.rect(430, 158, 26, 26, '#f3cfa6', GREY, 1, 5)
    s.text(466, 177, '+', at='start')
    s.rect(484, 158, 26, 26, ORANGE, GREY, 1, 5)
    s.text(430, 212, t['stays'], at='start')
    s.text(430, 262, '6 / 12 = 1/2', at='start', bold=True, size=20)
    return s


def draw(lang, t, num):
    pages = [town(t, False), town(t, True), weights(t, num), bun(t, num), crowds(t, num), orders(t, num), tokens(t, num)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*pages, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
