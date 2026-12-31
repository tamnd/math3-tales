"""The five pictures of the workshop of P1 Chapter 3."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import HEAD, RULES, WHEEL

TEXT = {
    'en': dict(
        rules=('u · u', '√u', 'middle of u and v', 'larger of u and v'), want='wanted: this slope', sheet=('first sheet', 'second sheet'), third='at least 1/3', less='less than 1/3', cm='cm', slip='slip 7: fold at', h='.', people='passengers', each='the same sum each noon',
        titles=['Ten boxes from 0 to 1 with a wanted line that climbs evenly, and the names of four rules', 'Two sheets of paper with eight rows of four arrival times each',
                'A strip of 20 centimetres. The part from 5 to 15 is blue, and a fold stands at 6.5', 'Four bars over 0, 1, 2 and 3 passengers, and a coin with a question mark',
                'Four heaps over ten boxes. The first is high at the left, the third is a roof, the second and the fourth are the same and follow the dashed slope']),
    'vi': dict(
        rules=('u · u', '√u', 'chính giữa u và v', 'số lớn hơn trong u và v'), want='cần tìm: đường dốc này', sheet=('tờ thứ nhất', 'tờ thứ hai'), third='ít nhất 1/3', less='chưa tới 1/3', cm='cm', slip='mẩu ghi số 7: gấp ở', h='h', people='số khách', each='trưa nào cũng cùng một số tiền',
        titles=['Mười ô từ 0 đến 1 với một đường cần tìm cao dần đều, và tên bốn quy tắc', 'Hai tờ giấy, mỗi tờ tám hàng, mỗi hàng bốn giờ vào bến',
                'Băng giấy dài 20 xentimét. Quãng từ 5 đến 15 tô xanh, và một nếp gấp ở 6,5', 'Bốn cột trên 0, 1, 2 và 3 khách, và một đồng xu có dấu hỏi',
                'Bốn đống trên mười ô. Đống thứ nhất cao ở bên trái, đống thứ ba là một mái nhà, đống thứ hai và thứ tư giống hệt nhau và đi theo đường dốc nét đứt']),
}


def heap(t, num):
    s = Sheet(700, 330)
    p = Plane(60, 280, 400, 1100)
    for k in range(10):
        s.rect(60 + 40 * k, 280, 40, 14, SAND, INK, 1.2)
    s.arrow(40, 280, 490, 280, GREY, 1.5, head=8)
    s.line(*p(0, 0), *p(1, .2), ORANGE, 4, '10 7')
    s.text(60, 318, 0, size=16)
    s.text(460, 318, 1, size=16)
    s.text(74, 60, t['want'], at='start', size=16, bold=True)
    for k, words in enumerate(t['rules']):
        s.rect(500, 40 + 60 * k, 180, 44, SAND, INK, 1.4, 10)
        s.text(590, 68 + 60 * k, words, size=16)
    return s


def sheets(t, num):
    s = Sheet(700, 370)
    for i, words in enumerate((HEAD, WHEEL)):
        x = 30 + i * 340
        s.rect(x, 44, 300, 312, '#fffdf6', INK, 1.5, 4)
        s.text(x + 150, 30, t['sheet'][i], size=17, bold=True)
        for j, w in enumerate(words):
            s.text(x + 48 + (j % 4) * 68, 78 + (j // 4) * 37, w.replace('.', t['h']), size=17)
        for k in range(1, 8):
            s.line(x + 14, 53 + 37 * k, x + 286, 53 + 37 * k, PALE, 1)
    return s


def strip(t, num):
    s, x0, u = Sheet(700, 200), 50, 30
    s.rect(x0, 80, 20 * u, 46, '#fffdf6', INK, 1.6)
    s.rect(x0 + 5 * u, 80, 10 * u, 46, BLUE, INK, 1.6, opacity=.45)
    for c in range(21):
        s.line(x0 + c * u, 126, x0 + c * u, 126 + (12 if c % 5 == 0 else 6), INK, 1.2)
        if c % 5 == 0:
            s.text(x0 + c * u, 158, c, size=16)
    s.text(x0 + 20 * u, 184, t['cm'], size=15)
    s.text(x0 + 10.6 * u, 109, t['third'], size=17, bold=True)
    s.text(x0 + 2.5 * u, 109, t['less'], size=16)
    s.text(x0 + 17.5 * u, 109, t['less'], size=16)
    s.line(x0 + 6.5 * u, 62, x0 + 6.5 * u, 132, ORANGE, 3, '7 5')
    s.text(x0 + 6.5 * u, 50, f"{t['slip']} {num(6.5, 1)}", size=16)
    return s


def price(t, num):
    s = Sheet(700, 280)
    s.line(40, 220, 400, 220, GREY, 1.5)
    for k, n in enumerate((1, 3, 3, 1)):
        x = 85 + k * 88
        s.rect(x - 26, 220 - 48 * n, 52, 48 * n, BLUE, INK, 1.3, opacity=.5)
        s.text(x, 210 - 48 * n, f'{n}/8', size=16, bold=True)
        s.text(x, 244, k, size=17)
    s.text(400, 270, t['people'], at='end', size=15)
    s.add(f'<circle cx="550" cy="130" r="54" fill="#f5cf5b" stroke="{INK}" stroke-width="2.4"/><circle cx="550" cy="130" r="44" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    s.text(550, 147, '?', size=48, bold=True)
    s.text(550, 214, t['each'], size=16)
    return s


def heaps(t, num):
    s = Sheet(700, 400)
    for i, (words, F) in enumerate(zip(t['rules'], RULES, strict=True)):
        p = Plane(40 + 340 * (i % 2), 166 + 196 * (i // 2), 280, 380)
        s.text(p(.5, 0)[0], p(0, 0)[1] - 136, words, size=16, bold=True)
        for k in range(10):
            h = F((k + 1) / 10) - F(k / 10)
            s.rect(*p(k / 10, h), 28, 380 * h, '#7f9a4a', INK, 1.1, opacity=.75)
        s.line(p(0, 0)[0] - 10, p(0, 0)[1], p(1, 0)[0] + 10, p(0, 0)[1], GREY, 1.5)
        s.line(*p(0, 0), *p(1, .2), ORANGE, 3, '8 6')
        s.text(p(0, 0)[0], p(0, 0)[1] + 20, 0, size=15)
        s.text(p(1, 0)[0], p(0, 0)[1] + 20, 1, size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((heap, sheets, strip, price, heaps)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
