"""The eight pictures of F1 4.1: lists, one box, and boxes of numbers."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both  # noqa: E402
from sums import ABEL, ALICE, IN_N, IN_Z, OLIVER  # noqa: E402
from things import CARD, EDGE, SHAPES, at, block, carton, paper, piece, ruler, thing  # noqa: E402

TEXT = {
    'en': dict(
        words=dict(kettle='kettle', spoon='spoon', string='string', duck='duck', candle='candle', teapot='teapot'),
        abel=ABEL, list='In the kitchen box', box='kitchen box', owners=['Oliver', 'Alice', 'Professor Abel'], yes='yes', no='no', ask='Is it in the box?', same='one and the same box',
        old='The box A', rolls='rolls?', new='The new box', stays='stays in the old box only', question='x² less than 5?', many='no list is possible', real='and all that lies between them',
        empty='empty', one='1 element', two='2 elements', zero='0 elements', small='the box {1, 2}',
        road=[('One question', 'in or not in?'), ('A list', 'order and repeats do not count'), ('A question picks', 'from a box that is there'), ('Always the answer no', 'the empty set'), ('Intervals', 'what about the ends?'), ('A box is a thing', 'it can be an element')],
        titles=['A list with six lines, on which the spoon stands twice, and a box with five things',
                'Three questions to the box: spoon yes, duck yes, teapot no',
                'The lists of Oliver, Alice and Professor Abel with arrows to one box',
                'Five things on a table that leans. The candle and the ball of string roll into a new box, the kettle, the spoon and the duck stay',
                'The question whether the square is less than 5, asked of the natural numbers, of the integers and of the real numbers',
                'Four intervals between 1 and 3 with full and empty dots at their ends',
                'An empty box, a box with the empty box in it, and a box with the number 1 and the box of 1 and 2',
                'The one question at the bottom, and five ideas that rest on it']),
    'vi': dict(
        words=dict(kettle='ấm đun nước', spoon='thìa', string='cuộn dây', duck='vịt gỗ', candle='nến', teapot='ấm trà'),
        abel=['kettle', 'string', 'candle', 'spoon', 'duck'], list='Trong hộp đồ bếp', box='hộp đồ bếp', owners=['Oliver', 'Alice', 'Giáo sư Abel'], yes='có', no='không', ask='Có trong hộp không?', same='cùng một chiếc hộp',
        old='Hộp A', rolls='biết lăn?', new='Hộp mới', stays='chỉ ở trong hộp cũ', question='x² nhỏ hơn 5?', many='không liệt kê hết được', real='và mọi số nằm giữa hai đầu',
        empty='rỗng', one='1 phần tử', two='2 phần tử', zero='0 phần tử', small='hộp {1, 2}',
        road=[('Câu hỏi duy nhất', 'có trong hộp không?'), ('Danh sách', 'không kể thứ tự, không kể lặp'), ('Câu hỏi chọn đồ', 'lấy từ hộp đã có'), ('Hỏi gì cũng đáp: không', 'tập rỗng'), ('Đoạn và khoảng', 'nửa khoảng lấy một đầu mút'), ('Hộp cũng là một vật', 'nên làm phần tử được')],
        titles=['Danh sách sáu dòng, có hai dòng ghi thìa, và chiếc hộp đựng năm món',
                'Ba câu hỏi dành cho hộp: thìa có, vịt gỗ có, ấm trà không',
                'Danh sách của Oliver, của Alice và của giáo sư Abel cùng trỏ vào một chiếc hộp',
                'Năm món trên chiếc bàn nghiêng. Nến và cuộn dây lăn vào hộp mới, ấm đun nước, thìa và vịt gỗ đứng yên',
                'Câu hỏi bình phương có nhỏ hơn 5 không, hỏi các số tự nhiên, các số nguyên và các số thực',
                'Bốn khúc của trục số từ 1 đến 3, đầu mút là chấm đặc hoặc chấm rỗng',
                'Một hộp rỗng, một hộp đựng hộp rỗng, và một hộp đựng số 1 với hộp gồm 1 và 2',
                'Câu hỏi duy nhất nằm dưới cùng, năm ý khác đứng trên câu hỏi ấy']),
}


def draw(lang, t, num):
    w = t['words']

    s = Sheet(700, 290)
    s.add(person('oliver', 60, 270, 1.15, 1, 20))
    paper(s, 120, 40, 190, [w[x] for x in OLIVER], t['list'], 27, 16, (1, 5))
    s.rect(400, 130, 270, 130, CARD, EDGE, 2, r=2, opacity=.55)
    for i, x in enumerate(ALICE):
        thing(s, x, 428 + 52 * i, 206, 1, None)
    s.text(535, 246, t['box'], bold=True)
    s.text(215, 268, '6', ORANGE, size=22, bold=True)
    s.text(535, 110, '5', BLUE, size=22, bold=True)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 270)
    for i, (x, ok) in enumerate((('spoon', 1), ('duck', 1), ('teapot', 0))):
        x0 = 70 + 215 * i
        thing(s, x, x0, 120, 1.35, None)
        s.text(x0, 145, w[x])
        s.arrow(x0 + 45, 90, x0 + 84, 90, INK, 2)
        s.rect(x0 + 90, 66, 66, 48, BLUE if ok else ORANGE, r=8, opacity=.2)
        s.text(x0 + 123, 96, t['yes'] if ok else t['no'], BLUE if ok else ORANGE, size=18, bold=True)
    s.text(350, 34, t['ask'], size=18, bold=True)
    s.rect(60, 180, 580, 66, CARD, EDGE, 2, r=2, opacity=.55)
    s.text(350, 220, 'A = {' + ', '.join(w[x] for x in ALICE) + '}', size=18)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 400)
    for i, (who, items) in enumerate(zip(t['owners'], (OLIVER, ALICE, t['abel']), strict=True)):
        x0 = 26 + 226 * i
        high = paper(s, x0, 16, 196, [w[x] for x in items], who, 25, 16, (5,) if i == 0 else (), 196)
        s.arrow(x0 + 98, 16 + high + 6, 350 + 90 * (i - 1), 262, INK, 2)
    s.rect(200, 270, 300, 116, CARD, EDGE, 2, r=2, opacity=.55)
    for i, x in enumerate(ALICE):
        thing(s, x, 236 + 57 * i, 342, 1, None)
    s.text(350, 372, t['same'], bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 330)
    s.poly([(40, 96), (470, 176), (470, 190), (40, 110)], '#c9a574', EDGE, 1.5)
    s.line(50, 112, 50, 290, EDGE, 8)
    s.line(450, 188, 450, 290, EDGE, 8)
    s.line(20, 290, 680, 290, GREY, 1.5)
    for x, x0 in (('kettle', 112), ('spoon', 190), ('duck', 262)):
        thing(s, x, x0, 98 + (x0 - 40) * 80 / 430, 1.15, None)
        s.text(x0, 146 + (x0 - 40) * 80 / 430, w[x], size=15)
    s.add(at(345, 98 + 305 * 80 / 430, f'<g transform="rotate(10.5)">{SHAPES["candle"]}</g>', 1.15))
    thing(s, 'string', 425, 98 + 385 * 80 / 430, 1.15, None)
    s.path('M455 130 C500 120 520 140 540 176', stroke=ORANGE, width=3)
    s.arrow(536, 168, 543, 184, ORANGE, 3)
    s.text(505, 104, t['rolls'], ORANGE, size=17, bold=True)
    s.text(200, 226, t['stays'], size=15)
    s.rect(500, 200, 180, 88, CARD, EDGE, 2, r=2, opacity=.55)
    thing(s, 'candle', 550, 262, 1, None)
    thing(s, 'string', 625, 262, 1, None)
    s.text(550, 280, w['candle'], size=14)
    s.text(625, 280, w['string'], size=14)
    s.text(590, 312, t['new'], bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 360)
    s.text(350, 26, t['question'], bold=True, size=18)
    for i, (name, inside) in enumerate((('ℕ', IN_N), ('ℤ', IN_Z), ('ℝ', None))):
        y = 76 + 100 * i
        s.text(40, y + 8, name, size=26, bold=True)
        s.line(330 if name == 'ℕ' else 80, y, 640, y, GREY, 1.5)
        for k in range(-4, 5):
            x = 360 + 62 * k
            if name == 'ℕ' and k < 0:
                continue
            ok = k * k < 5
            if name != 'ℝ':
                s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{BLUE if ok else "#fff"}" stroke="{BLUE if ok else GREY}" stroke-width="1.5"/>')
                s.text(x, y + 5.5, num(k), '#fff' if ok else GREY, size=15, bold=ok)
            else:
                s.line(x, y - 5, x, y + 5, GREY, 1.5)
                s.text(x, y + 28, num(k), GREY, size=14)
        words = '{' + ', '.join(num(k) for k in inside) + '}' if inside else t['many']
        if inside:
            s.text(360, y + 42, words, BLUE, size=16, bold=True)
        else:
            piece(s, lambda v: 360 + 62 * v, y, -5 ** .5, 5 ** .5, False, False)
            for v, end in ((-1, '−√5'), (1, '√5')):
                s.text(360 + v * 62 * 5 ** .5, y - 14, end, BLUE, size=15, bold=True)
            s.text(360, y + 58, words, BLUE, size=16, bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 300)
    place = ruler(s, 210, 250, 100, 0, 4, num)
    for v in (1, 3):
        s.line(place(v), 20, place(v), 244, PALE, 1.5, '4 5')
    sep = ',' if lang == 'en' else ';'
    for i, (words, b, left, right) in enumerate(((f'[1{sep} 3]', 3, True, True), (f'(1{sep} 3)', 3, False, False), (f'[1{sep} 3)', 3, True, False), (f'[1{sep} {"+" if sep == ";" else ""}∞)', 4.2, True, None))):
        y = 40 + 50 * i
        s.text(100, y + 7, words, size=20, bold=True)
        piece(s, place, y, 1, b, left, right)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 250)
    for x0, title, words in ((20, '∅', 'zero'), (245, '{∅}', 'one'), (470, '{1, {1, 2}}', 'two')):
        carton(s, x0 + 22, 80, 166, 110)
        s.text(x0 + 105, 40, title, size=20, bold=True)
        s.text(x0 + 105, 222, t[words], BLUE, size=17, bold=True)
    thing(s, 'flat', 350, 172, 1.7)
    s.text(350, 166, t['empty'], size=14)
    s.text(528, 150, '1', size=28, bold=True)
    s.rect(568, 112, 78, 62, '#fff', EDGE, 2)
    s.text(607, 150, '1    2', size=20, bold=True)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 290)
    r = t['road']
    ground, _ = block(s, 180, 218, 340, *r[0], fill='#dbe8f5')
    for x0, k in ((12, 1), (240, 2), (468, 3)):
        top, foot = block(s, x0, 118, 220, *r[k])
        s.arrow(350 + (x0 - 240) * .5, 214, foot[0], 182, INK, 2)
    for x0, k, up in ((240, 4, 350), (468, 5, 578)):
        block(s, x0, 18, 220, *r[k])
        s.arrow(up, 114, up, 82, INK, 2)
    s.save('08', lang, t['titles'][7])


if __name__ == '__main__':
    both(draw, TEXT)
