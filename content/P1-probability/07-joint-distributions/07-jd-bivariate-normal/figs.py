"""The six pictures of P1 7.7, drawn from the list of pairs, the error of a rule and the coin in sums.py."""
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import MEAN, RHO, coin, pairs, square

TEXT = {
    'en': dict(
        cook='189 cm', father='father X (cm)', son='son Y (cm)', oliver='as tall as the father', best='best line', strip='187 to 191',
        slope='slope t', error='mean squared error', rules=['do not ask', 'best', "Oliver's rule"], low='bottom at 0.5: 0.75',
        far='furthest to the right', first='first kite X', second='second kite Y', same='the same', other='the opposite',
        road=[('A thousand pairs', 'a cloud like an egg'), ('A strip', 'father 14, son 7'), ('The best line', 'slope ρ'),
              ('A recipe', 'two independent numbers'), ('Both directions', 'the tall do not die out'), ('A coin', 'a cross, no egg')],
        titles=['A man stands at a door post with a pencil mark at 189 centimetres. The kite maker, Oliver and the cat stand in front of him, and an outline of a kite with a question mark hangs on the wall',
                'A slanting cloud of a thousand points with an upright strip at 189. A dashed line is as steep as the diagonal, a solid line is half as steep and passes through the middle of the strip',
                'A parabola of the mean squared error for slopes from minus 0.2 to 1.4, with the value 1 at 0 and at 1 and the lowest value 0.75 at 0.5',
                'A slanting ellipse with its long axis dashed. A less steep solid line goes through the points furthest to the right and to the left, where the edge is upright',
                'Points on two crossing diagonals, dense in the middle and thin outside, with the names the same and the opposite',
                'Six steps: a thousand pairs, a strip, the best line, a recipe, both directions, a coin']),
    'vi': dict(
        cook='189 cm', father='chiều cao cha X (cm)', son='chiều cao con Y (cm)', oliver='cao bằng cha', best='đường tốt nhất', strip='187 đến 191',
        slope='hệ số góc t', error='sai số bình phương trung bình', rules=['không hỏi', 'tốt nhất', 'quy tắc của Oliver'], low='đáy ở 0,5: 0,75',
        far='xa nhất về bên phải', first='diều thứ nhất X', second='diều thứ hai Y', same='giống hệt', other='ngược lại',
        road=[('Một nghìn cặp', 'đám mây như quả trứng'), ('Một dải', 'cha hơn 14, con hơn 7'), ('Đường tốt nhất', 'hệ số góc ρ'),
              ('Một công thức', 'hai số độc lập'), ('Cả hai chiều', 'người cao không hết dần'), ('Một đồng xu', 'dấu nhân, không có trứng')],
        titles=['Một người đàn ông đứng bên khung cửa có vạch bút chì ở 189 xentimét. Bác thợ diều, Oliver và con mèo ở phía trước, trên tường treo hình viền một con diều có dấu hỏi',
                'Đám mây nghiêng gồm một nghìn điểm và một dải thẳng đứng ở 189. Đường nét đứt dốc như đường chéo, đường liền dốc bằng một nửa và đi qua trung bình của dải',
                'Một parabol của sai số bình phương trung bình với hệ số góc từ âm 0,2 đến 1,4, bằng 1 ở 0 và ở 1, thấp nhất là 0,75 ở 0,5',
                'Một elip nghiêng có trục dài vẽ nét đứt. Một đường liền ít dốc hơn đi qua các điểm xa nhất về bên phải và bên trái, nơi mép dựng đứng',
                'Các điểm nằm trên hai đường chéo cắt nhau, dày ở giữa và thưa ở ngoài, với tên giống hệt và ngược lại',
                'Sáu bước: một nghìn cặp, một dải, đường tốt nhất, một công thức, cả hai chiều, một đồng xu']),
}
MAKER = ('clara', dict(coat='#2f7a78', hair='#4a3528'))
COOK = ('edmund', dict(coat='#8c8f96', hair='#5b4632'))


def post(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 285, '#f3ead8')
    s.rect(0, 285, 700, 45, '#c9a77c')
    s.rect(44, 52, 100, 234, '#dfe7ec', '#8a6a45', 3)
    s.rect(144, 40, 22, 247, '#b98d5c', INK, 1.5)
    s.line(140, 94, 178, 94, INK, 3)
    s.text(180, 84, t['cook'], at='start', size=17, bold=True)
    s.add(kit.person(COOK, 194, 292, 1.52, 1, -70))
    s.add(kit.person(MAKER, 312, 294, 1.2, -1, 48), kit.person('oliver', 412, 296, 1.1, -1, 25), kit.cat(478, 298, .9, INK, 1))
    s.add(f'<path d="M590 98 L656 152 L590 290 L524 152 Z" fill="#fffdf7" stroke="{INK}" stroke-width="2" stroke-dasharray="7 6"/>')
    s.text(590, 188, '?', size=44, bold=True)
    return s


def up(s, x, y, words, size=15):
    s.add(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{INK}" transform="rotate(-90 {x} {y})">{words}</text>')


def egg(t, num):
    s = Sheet(700, 482)
    u, x0, y0 = 7.6, 330, 226
    p = lambda x, y: (x0 + (x - MEAN) * u, y0 - (y - MEAN) * u)  # noqa: E731
    (a, top), (b, low) = p(147, 201), p(203, 149)
    s.rect(p(187, 0)[0], top, 4 * u, low - top, ORANGE, opacity=.2)
    for v in range(150, 201, 10):
        s.line(p(v, 0)[0], low, p(v, 0)[0], low + 5, GREY, 1.5)
        s.text(p(v, 0)[0], low + 21, v, size=14)
        s.line(a - 5, p(0, v)[1], a, p(0, v)[1], GREY, 1.5)
        s.text(a - 9, p(0, v)[1] + 5, v, at='end', size=14)
    s.line(a, low, b, low, GREY, 1.5)
    s.line(a, low, a, top, GREY, 1.5)
    for x, y in pairs():
        s.dot(*p(x, y), BLUE, 2)
    s.line(*p(151, 151), *p(200, 200), INK, 2.5, '9 6')
    s.line(*p(149, 162), *p(202, 188.5), INK, 3)
    for y, c in ((189, '#fff'), (182, ORANGE)):
        s.dot(*p(189, y), INK, 5)
        s.dot(*p(189, y), c, 3.5)
    s.text(p(200, 200)[0] + 8, p(200, 200)[1] + 6, t['oliver'], at='start', size=15)
    s.text(p(202, 188.5)[0] + 8, p(202, 188.5)[1] + 6, t['best'], at='start', size=15, bold=True)
    s.text(p(189, 0)[0], top - 8, t['strip'], size=14)
    s.text((a + b) / 2, low + 44, t['father'], size=15)
    up(s, 58, y0, t['son'])
    return s


def bowl(t, num):
    s = Sheet(700, 320)
    x0, y0, w, h = 190, 262, 270, 165
    s.line(x0 - .3 * w, y0, x0 + 1.5 * w, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - 1.4 * h, GREY, 1.5)
    s.curve([(x0 + w * k / 100, y0 - h * square(k / 100)) for k in range(-20, 141)], BLUE, 3)
    s.line(x0, y0 - h, x0 + w, y0 - h, GREY, 1.5, '6 5')
    for k, (v, words) in enumerate(zip((0, RHO, 1), t['rules'], strict=True)):
        x, y = x0 + v * w, y0 - h * square(v)
        s.line(x, y0 + 4, x, y + (36 if k == 1 else 0), GREY, 1.2, '4 4')
        s.dot(x, y, ORANGE if v == RHO else INK, 7)
        s.text(x, y0 + 22, num(v), size=15)
        if k == 1:
            s.text(x, y + 26, words, size=15, bold=True)
        else:
            s.text(x + (10 if k == 0 else 14), y - (16 if k == 0 else -18), words, at='start', size=15)
    s.text(x0 - 12, y0 - h + 22, 1, at='end', size=15)
    s.text(x0 + 1.5 * w + 8, y0 + 5, t['slope'], at='start', size=15)
    s.text(x0 + 6, y0 - 1.4 * h - 10, t['error'], size=15)
    s.text(x0 + w / 2, y0 + 48, t['low'], size=15)
    return s


def ellipse(t, num):
    s = Sheet(700, 360)
    x0, y0, u = 320, 180, 78
    h = sqrt(1 - RHO * RHO)
    r = 1.95
    s.line(x0 - 2.3 * u, y0, x0 + 2.3 * u, y0, PALE, 1.5)
    s.line(x0, y0 - 2.15 * u, x0, y0 + 2.15 * u, PALE, 1.5)
    q = [2 * pi * k / 120 for k in range(120)]
    s.poly([(x0 + u * r * cos(v), y0 - u * r * (RHO * cos(v) + h * sin(v))) for v in q], '#dce8f4', BLUE, 3)
    s.line(x0 - 2 * u, y0 + 2 * u, x0 + 2.05 * u, y0 - 2.05 * u, INK, 2.5, '9 6')
    s.line(x0 - 2.3 * u, y0 + 2.3 * RHO * u, x0 + 2.4 * u, y0 - 2.4 * RHO * u, INK, 3)
    for z in (-1, 1):
        s.line(x0 + z * r * u, y0 - z * r * RHO * u - 56, x0 + z * r * u, y0 - z * r * RHO * u + 56, ORANGE, 3)
        s.dot(x0 + z * r * u, y0 - z * r * RHO * u, ORANGE, 7)
    s.text(x0 + 2.05 * u + 10, y0 - 2.05 * u + 8, t['oliver'], at='start', size=15)
    s.text(x0 + 2.4 * u + 8, y0 - 2.4 * RHO * u + 4, t['best'], at='start', size=15, bold=True)
    s.text(x0 + r * u + 10, y0 - r * RHO * u + 52, t['far'], at='start', size=15)
    s.text(x0 + 2.3 * u + 8, y0 + 5, 'x', at='start', size=16, italic=True)
    s.text(x0 - 10, y0 - 2.15 * u + 12, 'y', at='end', size=16, italic=True)
    return s


def cross(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 350, 176, 44
    s.line(x0 - 3.2 * u, y0, x0 + 3.2 * u, y0, GREY, 1.2)
    s.line(x0, y0 - 3.1 * u, x0, y0 + 3.1 * u, GREY, 1.2)
    for x, y in coin():
        if abs(x) < 2.3:
            s.dot(x0 + x * u, y0 - y * u, BLUE if x == y else ORANGE, 3)
    s.text(x0 + 2.4 * u + 12, y0 - 2.4 * u + 5, t['same'], at='start', size=16)
    s.text(x0 + 2.4 * u + 12, y0 + 2.4 * u + 5, t['other'], at='start', size=16)
    s.text(x0 + 3.2 * u + 8, y0 + 5, t['first'], at='start', size=15)
    s.text(x0, y0 - 3.1 * u - 8, t['second'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((post, egg, bowl, ellipse, cross, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
