"""The seven pictures of P1 6.3, drawn from the hill and the list of cups in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EDGES, FOUND, MU, SIGMA, hill

GREEN, WALL, TEA = '#398d76', '#eef2ea', '#c98b3c'
TEXT = {
    'en': dict(
        meant='200 was meant', ml='ml', below='below', over='over', tea='millilitres of tea', cups='cups in the class', curve='the curve',
        bands=['683', '954', '997'], steps='steps from the mean', within='of 1000 cups', bend='bend',
        hills=['N(200, 64)', 'N(240, 64)', 'N(200, 256)'], move='moved by 40', wide=['twice as wide,', 'half as high'],
        hill='the hill', para='the parabola', three='three points in common',
        two=['Oliver', 'the tea mistress'], day='all the cups', wrong=['the hill with', 'mean 175'], mean='175',
        road=[('A thousand cups', 'few are exactly right'), ('The hill of Z', 'e to the minus z²/2'), ('Bands', '683, 954, 997 of 1000'),
              ('Move and stretch', 'two numbers fix it'), ('The full cup', '2.5 steps, 6 of 1000'), ('Two hands', 'two hills are no hill')],
        titles=['Three glasses with a scale stand on a table. They are filled to 207, 196 and 189, and a dashed line marks 200. Professor Abel looks at them, and the tea mistress holds the pot',
                'Six bars with 31, 139, 320, 364, 119 and 27 cups, and a smooth hill that passes near their tops',
                'A hill over the numbers from minus 4 to 4 with three coloured bands, one, two and three steps wide on each side. The bend of the curve is marked at one step',
                'Three hills over one line. Two have the same shape at 200 and at 240, the third stands at 200 and is twice as wide and half as high',
                'The hill from minus 1 to 2 and a dashed parabola that meets it at 0, one half and 1. The area between 0 and 1 is coloured',
                'A curve with two hills at 150 and 200 and a valley at 175. A dashed wide hill has its top over the valley',
                'Six steps: a thousand cups, the hill of Z, bands, move and stretch, the full cup, two hands']),
    'vi': dict(
        meant='định rót 200', ml='ml', below='dưới', over='trên', tea='số mililít trà', cups='số tách trong nhóm', curve='đường cong',
        bands=['683', '954', '997'], steps='số bước tính từ kỳ vọng', within='trong 1000 tách', bend='đổi chiều cong',
        hills=['N(200; 64)', 'N(240; 64)', 'N(200; 256)'], move='dời đi 40', wide=['rộng gấp đôi,', 'thấp đi một nửa'],
        hill='ngọn đồi', para='parabol', three='ba điểm chung',
        two=['Oliver', 'bà chủ quán'], day='tất cả các tách', wrong=['ngọn đồi có', 'kỳ vọng 175'], mean='175',
        road=[('Một nghìn tách trà', 'ít tách đúng hẳn 200'), ('Ngọn đồi của Z', 'e mũ trừ z²/2'), ('Ba dải màu', '683, 954, 997 trên 1000'),
              ('Dời và kéo giãn', 'hai số là đủ'), ('Tách trà đầy', '2,5 bước, 6 trên 1000'), ('Hai người rót', 'hai đồi không thành một')],
        titles=['Ba cốc đong đứng trên bàn, đầy đến 207, 196 và 189, vạch nét đứt chỉ mức 200. Giáo sư Abel ngắm nghía, bà chủ quán cầm ấm',
                'Sáu cột có 31, 139, 320, 364, 119 và 27 tách, và một ngọn đồi trơn đi gần sát đầu các cột',
                'Ngọn đồi trên các số từ trừ 4 đến 4 với ba dải màu, mỗi bên rộng một, hai và ba bước. Chỗ đổi chiều cong nằm ở bước thứ nhất',
                'Ba ngọn đồi trên cùng một trục. Hai ngọn cùng dáng ở 200 và 240, ngọn thứ ba đứng ở 200, rộng gấp đôi và thấp đi một nửa',
                'Ngọn đồi từ trừ 1 đến 2 và một parabol nét đứt gặp đồi ở 0, một phần hai và 1. Diện tích từ 0 đến 1 được tô màu',
                'Đường cong có hai ngọn đồi ở 150 và 200, thung lũng ở 175. Một ngọn đồi rộng nét đứt có đỉnh ngay trên thung lũng',
                'Sáu bước: một nghìn tách trà, ngọn đồi của Z, ba dải màu, dời và kéo giãn, tách trà đầy, hai người rót']),
}


def cups(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, WALL)
    s.rect(0, 278, 700, 22, SAND)
    s.rect(180, 222, 340, 12, '#8a6a4a')
    for x in (196, 492):
        s.rect(x, 234, 12, 44, '#8a6a4a')
    top = lambda v: 222 - v * .72
    for k, v in enumerate((207, 196, 189)):
        x = 210 + 100 * k
        s.rect(x + 2, top(v), 56, 222 - top(v), TEA, opacity=.75)
        s.path(f'M{x} {top(225)}V222H{x + 60}V{top(225)}', 'none', INK, 2.5)
        for m in range(20, 221, 20):
            s.line(x + 2, top(m), x + (14 if m % 100 else 26), top(m), INK, 1.2)
        s.text(x + 30, 46, f"{v} {t['ml']}", size=17, bold=True)
    for m in (0, 100, 200):
        s.text(204, top(m) + (5 if m else -2), m, at='end', size=14)
    s.line(212, top(200), 514, top(200), BLUE, 2, '6 5')
    s.text(522, top(200) + 5, t['meant'], BLUE, 'start', 15, True)
    s.add(kit.person('abel', 82, 278, 1.12, 1), kit.person(('clara', dict(coat='#4f6d7a', hair='#5c4a42')), 634, 278, 1.12, -1, -5))
    s.add(f'<g transform="translate(543 206) scale(-.6 .6)"><path d="M-34 0C-46 -14 -38 -46 0 -46C38 -46 46 -14 34 0Z" fill="#c08a57" stroke="{INK}" stroke-width="2.5"/>'
          f'<path d="M36 -14L62 -42L54 -48L28 -30Z" fill="#c08a57" stroke="{INK}" stroke-width="2.5"/><path d="M-34 -36C-64 -40 -64 -4 -36 -8" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="-50" r="5" fill="{INK}"/></g>')
    return s


def floor(s, x, y, marks, words, name=None, right=660):
    for v in marks:
        s.line(x(v), y, x(v), y + 5, GREY, 1.5)
    for v, w in zip(marks, words, strict=True):
        s.text(x(v), y + 22, w, size=14)
    if name:
        s.text(right, y + 44, name, at='end', size=14)


def draw_hill(s, x, y, high, m, d, a, b, colour, width=3.5, fill=None):
    pts = [(x(a + (b - a) * k / 160), y - high * hill((a + (b - a) * k / 160 - m) / d) / d) for k in range(161)]
    if fill:
        s.poly([(x(a), y)] + pts + [(x(b), y)], fill, opacity=.55)
    s.curve(pts, colour, width)


def bars(t, num):
    s = Sheet(700, 340)
    x, y = lambda v: 60 + (v - 168) * 9, 280
    s.line(60, y, 640, y, GREY, 2)
    lows = [176, 184, 192, 200, 208, 216]
    for a, n in zip(lows, FOUND, strict=True):
        s.rect(x(a), y - n * .56, 72, n * .56, '#f0dcc0', INK, 1.5)
        s.text(x(a) + 36, y - 10 if n > 60 else y - n * .56 - 12, n, size=15, bold=True)
    draw_hill(s, x, y, 8000 * .56, MU, SIGMA, 170, 230, BLUE)
    s.text(x(212), 104, t['curve'], BLUE, 'start', 16, True)
    s.text(60, 30, t['cups'], at='start', size=15, bold=True)
    floor(s, x, y, EDGES[1:-1], EDGES[1:-1], t['tea'], 640)
    return s


def bands(t, num):
    s = Sheet(700, 340)
    x, y, high = lambda v: 350 + 75 * v, 232, 480
    for k, c in ((3, '#dfe9f5'), (2, '#a9c6e6'), (1, '#6f9fd2')):
        pts = [(x(-k + 2 * k * j / 80), y - high * hill(-k + 2 * k * j / 80)) for j in range(81)]
        s.poly([(x(-k), y)] + pts + [(x(k), y)], c)
    s.line(40, y, 660, y, GREY, 2)
    draw_hill(s, x, y, high, 0, 1, -4, 4, INK, 2.5)
    for v in (-1, 1):
        s.dot(x(v), y - high * hill(v), ORANGE)
    s.text(x(1) + 14, y - high * hill(1), t['bend'], ORANGE, 'start', 15, True)
    floor(s, x, y, range(-4, 5), [f'−{-v}' if v < 0 else v for v in range(-4, 5)])
    for k, w in enumerate(t['bands'], 1):
        h = y + 32 + 21 * k
        s.line(x(-k), h, x(-.42), h, INK, 1.5)
        s.line(x(.42), h, x(k), h, INK, 1.5)
        for v in (-k, k):
            s.line(x(v), h - 5, x(v), h + 5, INK, 1.5)
        s.text(350, h + 5, w, size=16, bold=True)
    s.text(x(-1) - 14, y + 58, t['within'], at='end', size=14)
    s.text(660, y + 44, t['steps'], at='end', size=14)
    return s


def three(t, num):
    s = Sheet(700, 310)
    x, y = lambda v: 60 + (v - 150) * 4.6, 246
    draw_hill(s, x, y, 4000, 200, 16, 150, 282, GREEN)
    draw_hill(s, x, y, 4000, 200, 8, 165, 240, BLUE)
    draw_hill(s, x, y, 4000, 240, 8, 205, 280, ORANGE)
    s.line(50, y, 670, y, GREY, 2)
    s.text(x(200), 34, t['hills'][0], BLUE, size=16, bold=True)
    s.text(x(240), 34, t['hills'][1], ORANGE, size=16, bold=True)
    s.text(x(180) - 28, 166, t['hills'][2], GREEN, 'end', 16, True)
    for k, words in enumerate(t['wide']):
        s.text(x(180) - 28, 186 + 18 * k, words, GREEN, 'end', 14)
    s.arrow(x(212), 74, x(228), 74, INK, 2)
    s.text(x(220), 64, t['move'], size=14)
    floor(s, x, y, range(160, 281, 20), range(160, 281, 20), t['tea'])
    return s


def parabola(t, num):
    s = Sheet(700, 330)
    x, y, high = lambda v: 70 + (v + 1) * 190, 270, 540
    f0, f1, f2 = hill(0), hill(.5), hill(1)
    para = lambda v: f0 * (1 - v) * (1 - 2 * v) + f1 * 4 * v * (1 - v) + f2 * v * (2 * v - 1)
    s.poly([(x(0), y)] + [(x(k / 40), y - high * para(k / 40)) for k in range(41)] + [(x(1), y)], '#f7dcc0')
    for v in (0, .5, 1):
        s.line(x(v), y, x(v), y - high * hill(v), GREY, 1.5, '4 4')
    s.line(50, y, 660, y, GREY, 2)
    draw_hill(s, x, y, high, 0, 1, -1, 2, BLUE, 4)
    pts = [(x(-1 + k / 40), y - high * para(-1 + k / 40)) for k in range(int(40 * 2.75) + 1)]
    for a, b in zip(pts[::2], pts[1::2], strict=False):
        s.line(*a, *b, ORANGE, 2.5)
    for v in (0, .5, 1):
        s.dot(x(v), y - high * hill(v), INK, 5)
    s.text(x(1.72), y - high * hill(1.72) - 22, t['hill'], BLUE, 'start', 16, True)
    s.text(x(1) + 8, y - 12, t['para'], ORANGE, 'start', 15, True)
    s.text(x(.55), 32, t['three'], at='start', size=15)
    floor(s, x, y, (-1, 0, .5, 1, 2), ('−1', 0, num(.5), 1, 2))
    return s


def hands(t, num):
    s = Sheet(700, 310)
    x, y, high = lambda v: 60 + (v - 105) * 4.3, 246, 7200
    mix = lambda v: (hill((v - 150) / 8) + hill((v - 200) / 8)) / 16
    s.line(50, y, 670, y, GREY, 2)
    s.line(x(175), y, x(175), 60, GREY, 1.5, '4 4')
    pts = [(x(110 + k * .5), y - high * mix(110 + k * .5)) for k in range(261)]
    s.poly([(x(110), y)] + pts + [(x(240), y)], '#f7dcc0', opacity=.7)
    s.curve(pts, ORANGE, 3.5)
    wide = [(x(108 + k), y - high * hill((108 + k - 175) / 26.25) / 26.25) for k in range(136)]
    for a, _b, c in zip(wide[::3], wide[1::3], wide[2::3], strict=False):
        s.line(*a, *c, BLUE, 2.5)
    s.text(x(150), 50, t['two'][0], size=16, bold=True)
    s.text(x(200), 50, t['two'][1], size=16, bold=True)
    s.text(x(213), 104, t['day'], ORANGE, 'start', 14, True)
    for k, words in enumerate(t['wrong']):
        s.text(x(216), 158 + 18 * k, words, BLUE, 'start', 14, True)
    floor(s, x, y, (125, 150, 175, 200, 225), (125, 150, 175, 200, 225), t['tea'])
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((cups, bars, bands, three, parabola, hands, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
