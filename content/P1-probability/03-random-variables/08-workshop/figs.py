"""The four pictures of the workshop of P1 Chapter 3."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import HEAD, WHEEL

TEXT = {
    'en': dict(
        rules=('u · u', '√u', 'middle of u and v', 'larger of u and v'), want='wanted: this slope', sheet=('first sheet', 'second sheet'), third='at least 1/3', less='less than 1/3', cm='cm', slip='slip 7', people='passengers', each='the same sum each noon',
        titles=['Ten boxes from 0 to 1 with a wanted line that climbs evenly, and the names of four rules', 'Two sheets of paper with eight rows of four arrival times each',
                'A strip of 20 centimetres. The part from 5 to 15 is dark, and a fold stands at 6.5', 'Four bars over 0, 1, 2 and 3 passengers, and a coin with a question mark']),
    'vi': dict(
        rules=('u · u', '√u', 'chính giữa u và v', 'số lớn hơn: u hay v'), want='cần tìm: đường dốc này', sheet=('tờ thứ nhất', 'tờ thứ hai'), third='ít nhất 1/3', less='chưa tới 1/3', cm='cm', slip='mẩu số 7', people='số khách', each='trưa nào cũng cùng một số tiền',
        titles=['Mười ô từ 0 đến 1 với một đường cần tìm cao dần đều, và tên bốn quy tắc', 'Hai tờ giấy, mỗi tờ tám hàng, mỗi hàng bốn giờ vào bến',
                'Băng giấy dài 20 xentimét. Quãng từ 5 đến 15 tô đậm, và một nếp gấp ở 6,5', 'Bốn cột trên 0, 1, 2 và 3 khách, và một đồng xu có dấu hỏi']),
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
            s.text(x + 48 + (j % 4) * 68, 78 + (j // 4) * 37, w, size=17)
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
    s.text(x0 + 6.5 * u, 50, f"{t['slip']}: {num(6.5, 1)}", size=16)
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


def draw(lang, t, num):
    for i, picture in enumerate((heap, sheets, strip, price)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
