"""The seven pictures of A1 7.2, drawn from the numbers of the quarrel, the cards and the four pieces."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import AHEAD, BACK, BASE, HIGH, LOW, PIECES, U, V, add, det

GRASS = '#7fa65a'
TEXT = {
    'en': dict(baker='the baker', tailor='the tailor', miller='the miller', cows='2.5 cows', first='first side', second='second side', area='area', height='height', plus='and', together='end to end',
               before='before', after='after the push', width='same width', high='same height', push='push',
               road=[('Three laws', 'on one board'), ('One side alone', 'grows and adds'), ('Push', 'keeps the area'), ('Exchange', 'turns the sign'), ('One number', 'nobody can choose')],
               titles=['A leaning field with the sides (3, 1) and (1, 2), and three people who say 10.8, 7.07 and 2.5 cows',
                       'Two fields on the side (3, 0) with the areas 3 and 4.5 and the heights 1 and 1.5, and the field with both arrows and the area 7.5',
                       'A leaning field with sides twice as long, cut into four copies of the old field',
                       'An upright pile of cards with a cat, and the same pile after a push', 'A table with four fields: u with u is 0, u with v and v with u cancel, v with v is 0',
                       'An arrow that goes up and an arrow that comes down on the side (3, 0). The lower field counts as minus 3',
                       'Five steps: three laws, one side alone, push, exchange, one number']),
    'vi': dict(baker='ông thợ bánh', tailor='ông thợ may', miller='ông chủ cối xay', cows='2,5 con bò', first='cạnh thứ nhất', second='cạnh thứ hai', area='diện tích', height='cao', plus='và', together='nối đuôi nhau',
               before='trước khi đẩy', after='sau khi đẩy', width='rộng như cũ', high='cao như cũ', push='đẩy',
               road=[('Ba điều luật', 'trên một tấm bảng'), ('Từng cạnh một', 'nhân lên và cộng'), ('Đẩy nghiêng', 'giữ diện tích'), ('Đổi chỗ', 'thì đổi dấu'), ('Một con số', 'không ai được chọn')],
               titles=['Thửa ruộng nghiêng có hai cạnh (3, 1) và (1, 2), và ba người nói 10,8; 7,07 và 2,5 con bò',
                       'Hai thửa ruộng trên cạnh (3, 0) có diện tích 3 và 4,5, chiều cao 1 và 1,5, rồi thửa có cả hai mũi tên với diện tích 7,5',
                       'Thửa ruộng nghiêng có hai cạnh dài gấp đôi, chia thành bốn thửa như cũ',
                       'Chồng thẻ thẳng đứng có con mèo nằm trên, và chồng thẻ ấy sau khi đẩy', 'Bảng bốn thửa: u với u bằng 0, u với v và v với u triệt tiêu nhau, v với v bằng 0',
                       'Một mũi tên đi lên và một mũi tên đi xuống trên cạnh (3, 0). Thửa ở dưới tính là âm 3',
                       'Năm bước: ba điều luật, từng cạnh một, đẩy nghiêng, đổi chỗ, một con số']),
}


def grid(x0, y0, k):
    return lambda x, y: (x0 + x * k, y0 - y * k)


def patch(s, at, u, v, o=(0, 0), fill=GRASS, opacity=.35):
    a, b = add(o, u), add(o, v)
    s.poly([at(*o), at(*a), at(*add(a, v)), at(*b)], fill, fill, 1.5, opacity)
    s.arrow(*at(*o), *at(*a), BLUE, 4, head=13)
    s.arrow(*at(*o), *at(*b), ORANGE, 4, head=13)


def quarrel(t, num):
    s = Sheet(700, 330)
    at = grid(52, 262, 50)
    patch(s, at, U, V)
    s.text(at(*U)[0] + 8, at(*U)[1] + 20, '(3, 1)', at='start', size=15)
    s.text(at(*V)[0] - 8, at(*V)[1] - 8, '(1, 2)', at='end', size=15)
    for x, y, colour, word in ((40, 296, BLUE, t['first']), (40, 318, ORANGE, t['second'])):
        s.rect(x, y, 16, 5, colour)
        s.text(x + 24, y + 7, word, at='start', size=15)
    for x, who, word, trade in ((330, 'edmund', num(10.8), t['baker']), (470, 'dealer', num(7.07), t['tailor']), (615, 'bernard', t['cows'], t['miller'])):
        s.add(kit.person(who, x, 285, 1.15, -1))
        s.rect(x - 52, 62, 104, 40, SAND, INK, r=9)
        s.poly([(x - 10, 101), (x + 10, 101), (x, 116)], SAND)
        s.line(x - 10, 102, x, 116, INK, 1.5)
        s.line(x + 10, 102, x, 116, INK, 1.5)
        s.text(x, 88, word, bold=True, size=17)
        s.text(x, 312, trade, size=15)
    return s


def end_to_end(t, num):
    s, k, both_ = Sheet(700, 290), 40, add(LOW, HIGH)
    for x0, v, words in ((15, LOW, 1), (225, HIGH, 1), (475, both_, 2)):
        at = grid(x0, 218, k)
        if words == 1:
            patch(s, at, BASE, v)
        else:
            s.poly([at(0, 0), at(*BASE), at(*add(BASE, both_)), at(*both_)], GRASS, GRASS, 1.5, .2)
            patch(s, at, BASE, LOW)
            patch(s, at, BASE, HIGH, LOW)
            s.line(*at(0, 0), *at(*both_), INK, 1.5, '6 5')
            s.line(*at(3, 0), *at(*add(BASE, both_)), INK, 1.5, '6 5')
        x = at(3 + v[0], 0)[0] + 12
        s.size(x, 218, x, at(0, v[1])[1], num(v[1]), gap=9)
        s.text(at(1.5, 0)[0], 246, f"{t['area']} {num(det(BASE, v))}", bold=True)
    s.text(204, 160, '+', size=26, bold=True)
    s.text(450, 160, '=', size=26, bold=True)
    s.text(120, 284, f"{t['height']} {num(1)} + {num(1.5)} = {num(2.5)}", at='start')
    s.text(400, 284, f"{t['area']} {num(3)} + {num(4.5)} = {num(7.5)}", at='start')
    s.text(at(3, 0)[0], 100, t['together'], size=15)
    return s


def doubled(t, num):
    s = Sheet(700, 370)
    at = grid(40, 235, 42)
    patch(s, at, U, V)
    s.text(*at(2, 1.4), '5', bold=True, size=18)
    s.text(at(2, 0)[0], 275, f"{t['area']} 5", bold=True)
    at = grid(290, 335, 42)
    for i in (0, 1):
        for j in (0, 1):
            o = add(tuple(i * c for c in U), V, j)
            s.poly([at(*p) for p in (o, add(o, U), add(add(o, U), V), add(o, V))], GRASS, GRASS, 1.5, .42 if (i + j) % 2 else .25)
            s.text(*at(o[0] + 2, o[1] + 1.4), '5', bold=True, size=18)
    s.arrow(*at(0, 0), *at(6, 2), BLUE, 4, head=13)
    s.arrow(*at(0, 0), *at(2, 4), ORANGE, 4, head=13)
    s.text(620, 335, f"{t['area']} 4 × 5 = 20", bold=True)
    s.arrow(228, 200, 280, 200, INK, 4, head=15)
    return s


def cards(t, num):
    s, n, h, w = Sheet(700, 300), 14, 10, 170
    for x0, lean, word in ((70, 0, t['before']), (370, 8, t['after'])):
        for i in range(n):
            s.rect(x0 + i * lean, 235 - (i + 1) * h, w, h - 1, SAND, INK, 1.1, 2)
        s.add(kit.cat(x0 + w / 2 + (n - 1) * lean, 235 - n * h, .8))
        s.text(x0 + w / 2, 288, word, bold=True)
        s.size(x0, 250, x0 + w, 250, '')
    s.text(305, 266, t['width'], size=15)
    s.size(40, 235, 40, 235 - n * h, '')
    s.size(655, 235, 655, 235 - n * h, '')
    s.text(692, 78, t['high'], at='end', size=15)
    s.text(8, 78, t['high'], at='start', size=15)
    s.line(376, 95, 376, 175, INK, 5)
    s.arrow(318, 122, 368, 122, INK, 3)
    s.text(320, 108, t['push'], size=15)
    s.line(370, 235, 370 + n * 8, 235 - n * h, ORANGE, 3)
    s.line(70, 235, 70, 235 - n * h, ORANGE, 3)
    return s


def four(t, num):
    s, w, h = Sheet(700, 370), 210, 120
    u, v, k = U, V, 26
    names = (('u', u), ('v', v))
    for j, (b, _) in enumerate(names):
        s.text(150 + j * (w + 10) + w / 2, 30, b, bold=True, italic=True, size=19)
    for i, (a, p) in enumerate(names):
        y = 44 + i * (h + 10)
        s.text(130, y + h / 2 + 6, a, bold=True, italic=True, size=19)
        for j, (_, q) in enumerate(names):
            x = 150 + j * (w + 10)
            s.rect(x, y, w, h, SAND, r=8, opacity=.55 if i == j else 1)
            at = grid(x + 16, y + h - 16, k)
            if i == j:
                s.arrow(*at(0, 0), *at(*p), BLUE, 7, head=16)
                s.arrow(*at(0, 0), *at(*p), ORANGE, 2.5, head=9)
                s.text(x + 150, y + 74, '0', bold=True, size=22)
            else:
                patch(s, at, p, q)
                s.text(x + 158, y + 82, num(det(p, q), sign=True), bold=True, size=22)
    for x, colour, word in ((180, BLUE, t['first']), (380, ORANGE, t['second'])):
        s.rect(x, 350, 16, 5, colour)
        s.text(x + 24, 357, word, at='start', size=15)
    s.text(365, 330, '0 + 5 − 5 + 0 = 0', bold=True, size=18)
    return s


def below(t, num):
    s, k = Sheet(700, 270), 38
    for x0, v in ((24, AHEAD), (262, BACK), (490, add(AHEAD, BACK))):
        at = grid(x0, 150, k)
        s.line(*at(-.3, 0), *at(4.4, 0), GREY, 1.5)
        down = v[1] < 0
        patch(s, at, BASE, v, fill=GREY if down else GRASS)
        s.text(*at(1.5 + v[0] / 2, v[1] / 2 - .14), num(det(BASE, v)), bold=True, size=19)
        s.text(at(v[0], 0)[0] + (-4 if down else 4), at(0, v[1])[1] + (24 if down else -10), f'({v[0]}, {num(v[1])})', size=15)
    s.text(228, 112, '+', size=26, bold=True)
    s.text(458, 112, '=', size=26, bold=True)
    s.text(350, 252, f"{num(6)} + ({num(-3)}) = {num(3)}", bold=True, size=18)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (quarrel, end_to_end, doubled, cards, four, below, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert PIECES[0][1] == 6
both(draw, TEXT)
