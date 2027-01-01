"""The seven pictures of P1 8.5: five cards, the curve of one soil, the deductions, the shadow of three trees, the right triangle, two ways to pay, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BEST, CARDS, SOILS, TREES, extra, loam

GREEN = '#5b8a3c'
GROUND = {'sand': '#ecd9a0', 'clay': '#d9a587', 'loam': '#b79b7c'}
TEXT = {
    'en': dict(soil=dict(sand='sand', clay='clay', loam='loam'), who=['Oliver', 'the cook', 'the buyer', 'the gardener', 'the weaver'], price='20 coins minus the square of the miss', guess='guess for the loam',
               cost='mean square of the miss', bottom='2 is left', trees='the trees (1, 3, 4)', shadow='the shadow (2, 2, 4)', other='the card (1, 1, 5)', plane='all cards (a, a, b)', left='inside the soils, 1',
               base='between the soils, 4.5', whole='all, 5.5', four='the card 4, 4, 4', card='the card 2, 5, 7', book='the book', first='a, for sand', second='b, for clay', squares='squares: the 4 is better', sizes='sizes: the 1 is better',
               sum='sum {}', cards=['4, 4, 4', '3, 5, 8', '1, 6, 9', '2, 6, 7', '2, 5, 7'], road=[('Five cards', 'who loses least?'), ('One soil', 'the mean is the bottom'), ('All soils', '1 and something more'), ('The shadow', 'a right angle'), ('Pythagoras', '5.5 = 4.5 + 1'), ('Best for what?', 'squares, and only the soil')],
               titles=['Five cards with guesses for sand, clay and loam: Oliver 4, 4, 4, the cook 3, 5, 8, the buyer 1, 6, 9, the gardener 2, 6, 7, the weaver 2, 5, 7',
                       'A curve over the guess for the loam. It is lowest at 7, where the mean square of the miss is 2, and one step to each side it is 3',
                       'Five bars. Each has a part of the length 1, and behind it an extra part of 4.5, 0.75, 1.75, 0.25 and 0',
                       'The plane of the cards as a floor with crossing lines. The point of the trees hangs above the card 2, 2, 4, its shadow. The climb has the square 2, the way along the floor to the card 1, 1, 5 the square 3, the direct way the square 5',
                       'A right triangle. The two short sides have the squares 4.5 and 1, the long side has the square 5.5',
                       'The numbers 1, 1 and 10 with two guesses, 4 and 1. With squares the sums are 54 and 81, with the sizes 12 and 9',
                       'The road of the tale in six steps, from five cards to the question what best means']),
    'vi': dict(soil=dict(sand='đất cát', clay='đất sét', loam='đất thịt'), who=['Oliver', 'bà bếp', 'người mua', 'bác làm vườn', 'bà đan giỏ'], price='20 xu trừ đi bình phương sai số', guess='số đoán cho đất thịt',
               cost='sai số bình phương trung bình', bottom='còn lại 2', trees='các cây (1; 3; 4)', shadow='cái bóng (2; 2; 4)', other='tấm thẻ (1; 1; 5)', plane='mọi tấm thẻ (a; a; b)', left='trong từng loại đất, 1',
               base='giữa các loại đất, 4,5', whole='tất cả, 5,5', four='tấm thẻ 4, 4, 4', card='tấm thẻ 2, 5, 7', book='cuốn sổ', first='a, cho đất cát', second='b, cho đất sét', squares='bình phương: số 4 tốt hơn', sizes='độ lớn: số 1 tốt hơn',
               sum='tổng {}', cards=['4, 4, 4', '3, 5, 8', '1, 6, 9', '2, 6, 7', '2, 5, 7'], road=[('Năm tấm thẻ', 'ai mất ít nhất?'), ('Một loại đất', 'đáy nằm ở trung bình'), ('Mọi loại đất', '1 và một phần thêm'), ('Cái bóng', 'một góc vuông'), ('Pythagoras', '5,5 = 4,5 + 1'), ('Tốt nhất về mặt nào?', 'bình phương, chỉ biết đất')],
               titles=['Năm tấm thẻ đoán cho đất cát, đất sét và đất thịt: Oliver 4, 4, 4, bà bếp 3, 5, 8, người mua 1, 6, 9, bác làm vườn 2, 6, 7, bà đan giỏ 2, 5, 7',
                       'Đường cong theo số đoán cho đất thịt. Chỗ thấp nhất ở 7, tại đó sai số bình phương trung bình là 2, lệch sang mỗi bên một bước thì là 3',
                       'Năm thanh. Thanh nào cũng có một phần dài 1, sau đó là phần thêm 4,5, 0,75, 1,75, 0,25 và 0',
                       'Mặt phẳng các tấm thẻ vẽ như mặt sàn có kẻ ô. Điểm của các cây lơ lửng trên tấm thẻ 2, 2, 4, cái bóng của nó. Đoạn leo có bình phương 2, đoạn dọc sàn đến tấm thẻ 1, 1, 5 có bình phương 3, đường đi thẳng có bình phương 5',
                       'Một tam giác vuông. Hai cạnh góc vuông có bình phương 4,5 và 1, cạnh huyền có bình phương 5,5',
                       'Các số 1, 1 và 10 với hai số đoán là 4 và 1. Tính bình phương thì tổng là 54 và 81, tính độ lớn thì tổng là 12 và 9',
                       'Sáu bước của câu chuyện, từ năm tấm thẻ đến câu hỏi tốt nhất nghĩa là gì']),
}


def cards(t, num):
    s = Sheet(700, 300)
    for k, (who, card) in enumerate(zip(t['who'], CARDS, strict=True)):
        x = 14 + 106 * k
        s.rect(x, 40, 98, 160, '#fffdf5', INK, 1.5, r=8)
        s.text(x + 49, 28, who, size=13, bold=True)
        for i, (soil, c) in enumerate(zip(SOILS, card, strict=True)):
            s.rect(x + 8, 50 + 49 * i, 82, 41, GROUND[soil], r=5)
            s.text(x + 14, 75 + 49 * i, t['soil'][soil], at='start', size=14)
            s.text(x + 82, 78 + 49 * i, c, at='end', size=21, bold=True)
    s.add(kit.person('dealer', 630, 282, 1.3, -1, 20))
    s.text(280, 246, t['price'], size=18, bold=True)
    s.line(20, 284, 684, 284, GREY, 1.4)
    s.add(kit.cat(520, 284, .6))
    return s


def curve(t, num):
    s = Sheet(700, 340)
    x0, u, y0, v = 60, 104, 280, 36

    def X(c):
        return x0 + (c - 4.4) * u
    s.line(X(4.4), y0, X(9.7), y0, INK, 2)
    s.line(X(4.4), y0, X(4.4), 24, INK, 2)
    for c in range(5, 10):
        s.text(X(c), y0 + 22, c, size=15)
    for c in (0, 2, 3, 6):
        s.text(X(4.4) - 10, y0 - c * v + 5, c, at='end', size=15)
    s.rect(X(4.4), y0 - 2 * v, 5.3 * u, 2 * v, ORANGE, opacity=.2)
    s.line(X(4.4), y0 - 2 * v, X(9.7), y0 - 2 * v, ORANGE, 2, '6 5')
    s.curve([(X(c / 20), y0 - (2 + (7 - c / 20) ** 2) * v) for c in range(95, 186)], BLUE, 3)
    for c in range(5, 10):
        s.dot(X(c), y0 - float(loam(c)) * v, BLUE, 6)
    s.text(X(7), y0 - v + 5, t['bottom'], bold=True)
    s.text(X(7), 328, t['guess'], size=15)
    s.text(X(7), 24, t['cost'], size=15)
    return s


def bars(t, num):
    s = Sheet(700, 290)
    x0, u = 200, 84
    for k, (who, card, words) in enumerate(zip(t['who'], CARDS, t['cards'], strict=True)):
        y, e = 16 + 52 * k, float(extra(card))
        s.text(118, y + 25, who, at='end', size=15, bold=True)
        s.text(188, y + 25, words, at='end', size=15)
        s.rect(x0, y, u, 38, ORANGE, INK, 1.3, opacity=.65)
        s.text(x0 + u / 2, y + 26, 1, bold=True)
        if e:
            s.rect(x0 + u, y, e * u, 38, BLUE, INK, 1.3, opacity=.75)
            if e > .5:                                              # the shortest bar has no room for its number
                s.text(x0 + u + e * u / 2, y + 26, num(e), '#fff', bold=True)
        s.text(x0 + u + e * u + 10, y + 26, num(1 + e), at='start', bold=True)
    return s


def shadow(t, num):
    s = Sheet(700, 302)
    u = 80                                                         # one unit of length along the floor and straight up

    def p(x, y, z):                                                # a list of three numbers; the cards (a, a, b) lie on the floor
        a, up = (x + y) / 2, (y - x) / 2 ** .5
        return 196 + u * 2 ** .5 * a - 34 * (z - 2), 112 + 32 * (z - 2) - u * up
    edge = [p(0, 0, 2), p(4, 4, 2), p(4, 4, 6), p(0, 0, 6)]
    s.poly(edge, BLUE, BLUE, 1.2, opacity=.15)
    for k in range(5):
        s.line(*p(k, k, 2), *p(k, k, 6), GREY, 1)
        s.line(*p(0, 0, 2 + k), *p(4, 4, 2 + k), GREY, 1)
        s.text(p(k, k, 6)[0] - 6, p(k, k, 6)[1] + 20, k, GREY, size=14)
        s.text(p(4, 4, 2 + k)[0] + 14, p(4, 4, 2 + k)[1] + 5, 2 + k, GREY, at='start', size=14)
    s.text(p(2, 2, 6)[0], p(2, 2, 6)[1] + 42, t['first'], GREY, size=15)
    s.text(p(4, 4, 5)[0] + 34, p(4, 4, 5)[1] + 5, t['second'], GREY, at='start', size=15)
    a, b, c = p(1, 3, 4), p(2, 2, 4), p(1, 1, 5)
    s.poly([a, b, c], '#fff', opacity=.45)
    s.line(*a, *b, ORANGE, 4)
    s.line(*b, *c, BLUE, 3)
    s.line(*a, *c, INK, 2, '7 5')
    h = ((c[0] - b[0]) * .12, (c[1] - b[1]) * .12)
    s.poly([(b[0], b[1] - 16), (b[0] + h[0], b[1] - 16 + h[1]), (b[0] + h[0], b[1] + h[1]), b], stroke=INK, width=1.4)
    s.dot(*a, ORANGE, 8)
    s.dot(*b, BLUE, 8)
    s.dot(*c, INK, 6)
    s.text(a[0] + 14, a[1] + 4, t['trees'], ORANGE, at='start', bold=True)
    s.text(b[0] + 14, b[1] + 22, t['shadow'], BLUE, at='start', bold=True)
    s.text(c[0] - 6, c[1] + 24, t['other'], INK, size=15, bold=True)
    s.text(a[0] + 12, (a[1] + b[1]) / 2 + 6, 2, ORANGE, at='start', bold=True)
    s.text((b[0] + c[0]) / 2 + 4, (b[1] + c[1]) / 2 + 20, 3, BLUE, bold=True)
    s.text((a[0] + c[0]) / 2 - 12, (a[1] + c[1]) / 2 - 4, 5, INK, at='end', bold=True)
    s.text(p(4, 4, 2)[0], p(4, 4, 2)[1] - 12, t['plane'], BLUE, at='end', size=15)
    return s


def triangle(t, num):
    s = Sheet(700, 320)
    u = 150
    a, b = (140, 236), (140 + u * 4.5 ** .5, 236)
    c = (b[0], 236 - u)
    s.poly([(10, 290), (610, 290), (680, 200), (80, 200)], BLUE, opacity=.12)
    s.line(*a, *b, BLUE, 4)
    s.line(*b, *c, ORANGE, 4)
    s.line(*a, *c, INK, 3)
    s.poly([(b[0] - 16, b[1]), (b[0] - 16, b[1] - 16), (b[0], b[1] - 16)], stroke=INK, width=1.5)
    for q, colour in ((a, INK), (b, BLUE), (c, ORANGE)):
        s.dot(*q, colour, 8)
    s.text(a[0], a[1] + 28, t['four'], bold=True)
    s.text(b[0] + 10, b[1] + 28, t['card'], BLUE, bold=True)
    s.text(c[0], c[1] - 16, t['book'], ORANGE, bold=True)
    s.text((a[0] + b[0]) / 2, 226, t['base'], BLUE)
    s.text(b[0] + 14, (b[1] + c[1]) / 2 + 5, t['left'], at='start')
    s.text((a[0] + c[0]) / 2 - 16, (a[1] + c[1]) / 2 - 12, t['whole'], at='end')
    return s


def pay(t, num):
    s = Sheet(700, 300)
    for x0, words, power, best in ((20, t['squares'], 2, 4), (370, t['sizes'], 1, 1)):
        s.rect(x0, 40, 310, 246, PALE, r=8)
        s.text(x0 + 155, 28, words, bold=True)
        for r, guess in enumerate((4, 1)):
            y, u = 120 + 110 * r, 26
            colour = BLUE if guess == best else GREY
            s.line(x0 + 20, y, x0 + 296, y, INK, 1.6)
            for x, up in ((1, 0), (1, 15), (10, 0)):
                s.dot(x0 + 18 + x * u, y - 9 - up, GREEN, 7)
                if x == guess:
                    continue
                s.line(x0 + 18 + x * u, y - 9 - up, x0 + 18 + guess * u, y - 9 - up, colour, 3)
            for x in (1, 4, 10):
                s.text(x0 + 18 + x * u, y + 18, x, size=14)
            s.poly([(x0 + 18 + guess * u, y + 22), (x0 + 11 + guess * u, y + 34), (x0 + 25 + guess * u, y + 34)], colour)
            total = sum(abs(x - guess) ** power for x in (1, 1, 10))
            s.text(x0 + 296, y - 42, t['sum'].format(total), BLUE if guess == best else INK, at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert BEST == CARDS[-1] and len(TREES) == 3
    for n, (picture, title) in enumerate(zip((cards, curve, bars, shadow, triangle, pay, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
