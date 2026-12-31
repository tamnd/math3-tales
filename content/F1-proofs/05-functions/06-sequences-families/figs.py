"""The six pictures of F1 5.6: the rail to the harbour, its graph, two rows of signs, boxes for each day and eight ways to hang three coats."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LOST, first, place, second, ways

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BRASS, BROWN, GREEN, RED, TAG, coat, rail, umbrella  # noqa: E402

BUILDER = ('edmund', dict(coat='#4c6b8a', hair='#6b4a2f'))
TEXT = {
    'en': dict(places=['foyer', 'church', 'fish market', 'harbour bridge'], slip='hooks 1, 2, 3 and so on', hook='hook', cm='centimetres',
               days=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], empty='empty',
               road=[('Sequence', 'an answer for each n'), ('Row and heap', 'place by place'), ('Finite list', 'up to forty'), ('Family', 'a set for each tag'),
                     ('Each coat chooses', 'n to the power m'), ('Stay or go home', 'the subsets')],
               titles=['A rail that starts at the opera, goes past a church and a fish market and ends on a bridge, where the builder stands at hook 700. Above it is the slip: hooks 1, 2, 3 and so on',
                       'Six single points above the numbers 1 to 6, at the heights 20, 40, 60, 80, 100 and 120',
                       'Two rows of six signs. The upper one is coat, umbrella, coat, umbrella and so on, the lower one begins with the umbrella. The first pair is framed',
                       'Five boxes with the names of the days from Monday to Friday. They hold a glove, nothing, an umbrella and a key, a glove, a hat',
                       'Eight small rails with two hooks. Each shows one way to hang a red, a green and a brown coat',
                       'Six steps: sequence, row and heap, finite list, family, each coat chooses, stay or go home']),
    'vi': dict(places=['tiền sảnh', 'nhà thờ', 'chợ cá', 'cầu bến cảng'], slip='móc 1, 2, 3, cứ thế', hook='móc', cm='xentimét',
               days=['thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm', 'thứ Sáu'], empty='trống',
               road=[('Dãy', 'mỗi n một câu trả lời'), ('Hàng và đống', 'so từng chỗ'), ('Bộ hữu hạn', 'đến bốn mươi'), ('Họ tập hợp', 'mỗi biển tên một tập'),
                     ('Mỗi áo tự chọn móc', 'n mũ m'), ('Ở lại hay về nhà', 'các tập con')],
               titles=['Thanh treo bắt đầu từ nhà hát, qua nhà thờ và chợ cá, kết thúc trên cây cầu, nơi bác thợ đứng ở móc 700. Phía trên là mẩu giấy: móc 1, 2, 3, cứ thế',
                       'Sáu điểm rời nhau bên trên các số từ 1 đến 6, ở các độ cao 20, 40, 60, 80, 100 và 120',
                       'Hai hàng sáu tấm biển. Hàng trên là áo, ô, áo, ô và tiếp tục như thế, hàng dưới bắt đầu bằng ô. Cặp đầu tiên được đóng khung',
                       'Năm chiếc hộp mang tên các ngày từ thứ Hai đến thứ Sáu. Trong hộp có găng tay, không có gì, ô và chìa khóa, găng tay, mũ',
                       'Tám thanh treo nhỏ, mỗi thanh hai móc. Mỗi thanh cho thấy một cách treo áo đỏ, áo xanh và áo nâu',
                       'Sáu bước: dãy, hàng và đống, bộ hữu hạn, họ tập hợp, mỗi áo tự chọn móc, ở lại hay về nhà']),
}


def harbour(t):
    s = Sheet(700, 290)
    # the opera, the church, the market and the bridge stand on one ground line
    s.rect(14, 104, 116, 132, '#efe6d2', BRASS, 2)
    s.poly([(6, 104), (72, 62), (138, 104)], '#d9c39a', BRASS, 2)
    for x in (32, 60, 88, 112):
        s.rect(x - 5, 116, 10, 120, '#ffffff', BRASS, 1.4)
    s.rect(196, 120, 62, 116, '#e3e6ea', GREY, 2)
    s.poly([(190, 120), (227, 44), (264, 120)], '#aeb5bd', GREY, 2)
    for k, colour in enumerate((RED, '#f2d9a6', GREEN)):
        s.path(f'M{322 + 40 * k} 160h38v14a19 12 0 0 1 -38 0z', colour, INK, 1.3)
        s.line(324 + 40 * k, 174, 324 + 40 * k, 236, INK, 1.6)
    s.line(440, 174, 440, 236, INK, 1.6)
    s.path('M486 236c30 -26 170 -26 200 0v10h-34a66 34 0 0 0 -132 0h-34z', '#c9bda8', INK, 1.6)
    s.path('M478 257q14 -10 28 0t28 0t28 0t28 0t28 0t28 0t28 0t18 0', 'none', BLUE, 2.5)
    s.line(10, 237, 486, 237, INK, 2)
    s.line(20, 196, 640, 196, BRASS, 6)
    for i in range(30):
        x = 28 + 21 * i
        s.path(f'M{x} 196v7a4 4 0 1 0 5 5', 'none', '#8b6a2f', 2)
    s.add(kit.person(BUILDER, 664, 226, .82, -1, 12))
    for x, n in ((34, 1), (57, 2), (80, 3)):
        s.rect(x - 11, 170, 22, 20, TAG, BRASS, 1, 3)
        s.text(x, 185, n, size=14, bold=True)
    # the slip, as Oliver wrote it
    s.poly([(424, 34), (612, 26), (614, 66), (426, 74)], '#ffffff', INK, 1.4)
    s.text(519, 56, t['slip'], italic=True)
    s.rect(606, 168, 40, 22, TAG, BRASS, 1.4, 3)
    s.text(626, 185, 700, bold=True)
    for x, word in zip((72, 227, 382, 586), t['places'], strict=True):
        s.text(x, 282, word, bold=True)
    return s


def points(t, num):
    s = Sheet(700, 310)
    p = s.plane(180, 256, 62, (0, 6), (0, 6), unit_y=36, names=('', ''), numbers=False)
    for n in range(1, 7):
        s.dot(*p(n, place(n) / 20), BLUE, 7)
        s.text(p(n, 0)[0], 278, n)
        s.text(170, p(0, n)[1] + 5, place(n), at='end')
    s.text(p(3, 0)[0], 302, t['hook'], bold=True)
    s.text(196, 22, t['cm'], at='start', bold=True)
    return s


def signs(t):
    s = Sheet(700, 250)
    xs = [130 + 88 * i for i in range(6)]
    s.rect(xs[0] - 42, 8, 84, 232, '#fbe3cc', ORANGE, 2, 10)
    for y, rule in ((36, first), (146, second)):
        for i, x in enumerate(xs):
            s.rect(x - 32, y, 64, 82, TAG, BRASS, 1.6, 6)
            if rule(i + 1) == 'coat':
                coat(s, x, y + 10, RED, k=.72)
            else:
                umbrella(s, x - 3, y + 6, BLUE, .8)
        for k in range(3):
            s.dot(612 + 16 * k, y + 41, INK, 3)
    for i, x in enumerate(xs):
        s.text(x, 28, i + 1, bold=True)
    s.text(62, 142, '≠', ORANGE, size=28, bold=True)
    return s


def thing(s, what, x, y):
    if what == 'glove':
        s.path(f'M{x - 14} {y}v-24q0 -5 4 -5t4 5v-10q0 -5 4 -5t4 5v2q0 -5 4 -5t4 5v14q5 -8 9 -4t-1 10l-8 12z', GREEN, INK, 1.5)
    elif what == 'umbrella':
        umbrella(s, x, y - 74, RED, .85)
    elif what == 'key':
        s.ring(x, y - 34, 9, None, BRASS, 4, '')
        s.path(f'M{x} {y - 25}v24M{x} {y - 4}h9M{x} {y - 13}h7', 'none', BRASS, 4)
    else:
        s.path(f'M{x - 18} {y - 4}v-26h36v26z', '#3a3d43', INK, 1.4)
        s.rect(x - 30, y - 6, 60, 6, '#3a3d43', INK, 1.2, 2)


def boxes(t):
    s = Sheet(700, 160)
    for i, (day, things) in enumerate(LOST.items()):
        x = 16 + 136 * i
        s.rect(x, 44, 124, 96, SAND, BRASS, 2, 6)
        s.rect(x + 14, 28, 96, 28, TAG, BRASS, 1.4, 5)
        s.text(x + 62, 48, t['days'][i], bold=True)
        items = sorted(things, reverse=True)
        for k, what in enumerate(items):
            thing(s, what, x + 124 * (k + .5) / len(items), 134)
        if not items:
            assert day == 'Tuesday'
            s.text(x + 62, 104, t['empty'], GREY, italic=True)

    return s


def eight(t):
    s = Sheet(700, 330)
    colours = (RED, GREEN, BROWN)
    every = ways(3, 2)
    assert len(every) == 8
    for i, way in enumerate(every):
        x, y = 20 + 170 * (i % 4), 46 + 160 * (i // 4)
        hooks = (x + 38, x + 112)
        rail(s, x, x + 150, y, hooks, (1, 2))
        for h in (1, 2):
            here = [c for c, w in enumerate(way) if w == h]
            for k, c in enumerate(here):
                shift = (k - (len(here) - 1) / 2) * (22 if len(here) == 3 else 28)
                coat(s, hooks[h - 1] + shift, y + 18 + 7 * k, colours[c], k=.78)
    s.line(20, 174, 680, 174, PALE, 1.5)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((harbour(t), points(t, num), signs(t), boxes(t), eight(t), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
