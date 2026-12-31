"""The six pictures of F1 5.4: four evenings, two names for one hook, the seventh coat, a rail without an end, the square twice."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EVENINGS, GUESTS, HOOKS, empty, shared

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BROWN, FOG, FUR, GREEN, LOXENN, NAVY, RED, coat, rail  # noqa: E402

WINE = '#7a2f3a'
TEXT = {
    'en': dict(head=['no hook shared', 'no hook empty', 'both', 'neither'], names=['ticket a', 'ticket b'], hook='one hook',
               guests='six coats of guests', his='no ticket', before='before', after='after', gone='empty', all='all numbers', half='from 0 upwards', two='hit twice', one='hit once',
               road=[('Two wishes', 'four cases'), ('No hook shared', 'same hook, same coat'), ('No hook empty', 'name a coat for each'), ('To refute', 'one pair, or one hook'),
                     ('Counting', 'more coats than hooks'), ('From where to where?', 'the answer depends on it')],
               titles=['Four arrow diagrams from coats to hooks. In the first hook 3 is empty, in the second hook 2 is shared, in the third each hook has one coat, in the fourth hook 3 is shared and hook 2 empty',
                       'Two tickets with the names a and b lead to the same hook. Beside it one ticket that carries both names',
                       'A rail with seven hooks and seven coats. Six carry the numbers 1 to 6, the last one is dark red and carries a question mark. Loxenn stands beside it',
                       'Two rails without an end. Above, a coat on each hook. Below, each coat one hook further to the right, and hook 1 empty',
                       'Two curves of the square. On the left the level line at height 1 meets the whole curve twice, on the right it meets the half curve once',
                       'Six steps: two wishes, no hook shared, no hook empty, how to refute, counting, from where to where']),
    'vi': dict(head=['không móc chung', 'không móc trống', 'được cả hai', 'hỏng cả hai'], names=['vé a', 'vé b'], hook='một cái móc',
               guests='sáu chiếc áo của khách', his='không có vé', before='trước', after='sau', gone='trống', all='mọi số', half='từ 0 trở lên', two='gặp hai lần', one='gặp một lần',
               road=[('Hai điều ước', 'bốn trường hợp'), ('Không móc chung', 'cùng móc thì cùng áo'), ('Không móc trống', 'móc nào cũng nói được áo'), ('Để bác bỏ', 'một cặp, hoặc một móc'),
                     ('Đếm', 'áo nhiều hơn móc'), ('Từ đâu đến đâu?', 'câu trả lời tùy vào đó')],
               titles=['Bốn sơ đồ mũi tên từ áo đến móc. Ở sơ đồ đầu móc 3 trống, sơ đồ hai móc 2 chung, sơ đồ ba mỗi móc một áo, sơ đồ bốn móc 3 chung và móc 2 trống',
                       'Hai tấm vé mang tên a và b dẫn tới cùng một cái móc. Bên cạnh là một tấm vé mang cả hai tên',
                       'Thanh treo có bảy móc và bảy chiếc áo. Sáu chiếc mang số từ 1 đến 6, chiếc cuối màu đỏ sẫm mang dấu hỏi. Ông Loxenn đứng bên cạnh',
                       'Hai thanh treo không có điểm cuối. Ở trên móc nào cũng có áo. Ở dưới mỗi áo dời sang phải một móc và móc 1 trống',
                       'Hai đường cong của phép bình phương. Bên trái đường ngang ở độ cao 1 gặp cả đường cong hai lần, bên phải gặp nửa đường cong một lần',
                       'Sáu bước: hai điều ước, không móc chung, không móc trống, cách bác bỏ, đếm, từ đâu đến đâu']),
}


def evenings(t):
    s = Sheet(700, 270)
    colours = (RED, GREEN, BROWN, NAVY)
    for k, ((values, hooks), head) in enumerate(zip(EVENINGS, t['head'], strict=True)):
        x = 20 + 172 * k
        s.rect(x, 40, 144, 214, SAND, PALE, 1.5, 12)
        s.text(x + 72, 28, head, bold=True)
        yc = [40 + 214 * (i + .5) / len(values) for i in range(len(values))]
        yh = [40 + 214 * (i + .5) / hooks for i in range(hooks)]
        for h in range(1, hooks + 1):
            crowd = values.count(h) > 1
            hole = h in empty(values, hooks)
            s.dot(x + 116, yh[h - 1], '#fbe3cc' if crowd else '#ffffff', 16)
            s.ring(x + 116, yh[h - 1], 16, None, ORANGE if crowd else GREY if hole else INK, 2.6 if crowd else 1.6, '4 4' if hole else '')
            s.text(x + 116, yh[h - 1] + 5, h, bold=True)
        for i, h in enumerate(values):
            coat(s, x + 28, yc[i] - 20, colours[i], k=.48)
            s.arrow(x + 50, yc[i], x + 98, yh[h - 1], ORANGE if values.count(h) > 1 else BLUE, 2.4, '', 10)
    assert [shared(v) for v, _ in EVENINGS] == [False, True, False, True]
    return s


def ticket(s, x, y, word, w=110):
    s.rect(x - w / 2, y - 22, w, 44, '#fbf3df', '#b58b45', 1.8, 8)
    s.text(x, y + 6, word, bold=True)


def names(t):
    s = Sheet(700, 210)
    for y, word in zip((58, 152), t['names'], strict=True):
        ticket(s, 90, y, word)
        s.arrow(150, y, 252, 105 + (y - 105) * .14, BLUE)
    s.path('M286 60v14a22 22 0 1 0 24 24', 'none', INK, 6)
    s.line(236, 60, 336, 60, '#b58b45', 7)
    s.text(286, 158, t['hook'], bold=True)
    s.arrow(362, 105, 440, 105, INK)
    ticket(s, 560, 96, 'a = b', 150)
    s.text(560, 158, '2a − 1 = 2b − 1', size=16)
    return s


def seventh(t):
    s = Sheet(700, 270)
    xs = [58 + 76 * i for i in range(HOOKS)]
    rail(s, 22, 552, 58, xs, list(range(1, HOOKS + 1)))
    for i, colour in enumerate((FOG, GREEN, FUR, NAVY, BROWN, RED)):
        coat(s, xs[i], 80, colour, i + 1)
    assert GUESTS == 6
    coat(s, xs[-1], 80, WINE, '?')
    s.path(f'M{xs[0] - 30} 180v10H{xs[5] + 16}v-10', 'none', INK, 1.8)
    s.text((xs[0] + xs[5]) / 2, 214, t['guests'], bold=True)
    s.text(xs[-1], 190, t['his'], ORANGE, bold=True)
    s.add(kit.person(LOXENN, 626, 252, 1.0, -1, 20))
    s.line(16, 253, 684, 253, PALE, 3)
    return s


def endless(t):
    s = Sheet(700, 330)
    xs = [130 + 88 * i for i in range(6)]
    colours = (RED, GREEN, BROWN, NAVY, FUR, FOG)
    for y, word, shift in ((52, t['before'], 0), (214, t['after'], 1)):
        rail(s, 92, 640, y, xs, list(range(1, 7)))
        for k in range(3):
            s.dot(656 + 14 * k, y, '#b58b45', 3)
        s.text(44, y + 6, word, bold=True)
        for i in range(6 - shift):
            coat(s, xs[i + shift], y + 20, colours[i], f'{i + 1}', .9)
    s.text(xs[0], 268, t['gone'], ORANGE, bold=True)
    return s


def square(t, num):
    s = Sheet(700, 300)
    for k, (word, low, hits) in enumerate(((t['all'], -2, (-1, 1)), (t['half'], 0, (1,)))):
        p = s.plane(180 + 340 * k, 240, 60, (-2, 2), (0, 3), unit_y=56, names=('', ''), num=num, step=1)
        s.curve([p(x / 50, (x / 50) ** 2) for x in range(max(low * 50, -92), 93)], BLUE, 3.2)
        s.line(*p(-2.2, 1), *p(2.2, 1), ORANGE, 2.6, '7 5')
        for x in hits:
            assert x * x == 1
            s.dot(*p(x, 1), ORANGE, 7)
        s.text(180 + 340 * k, 26, word, bold=True)
        s.text(180 + 340 * k, 288, t['two'] if len(hits) == 2 else t['one'], ORANGE, bold=True)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((evenings(t), names(t), seventh(t), endless(t), square(t, num), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
