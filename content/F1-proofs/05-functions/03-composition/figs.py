"""The six pictures of F1 5.3: three boxes, the pairs of the long rail in both orders, Euclid's two walks and the way back."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import OWNER, PLACE, coat_hook, double, less, umbrella_hook, wrong_hook

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BROWN, GREEN, NAVY, RED, coat, drops, rail, umbrella  # noqa: E402

COLOURS = [RED, GREEN, BROWN, NAVY]
TEXT = {
    'en': dict(guest=['doctor', 'baker', 'painter'], coat=['black', 'green', 'striped'], heads=['guests', 'coats', 'hooks'], whole='g after f',
               ticket='ticket', wall='wall', none='no hook 0', puddle='puddle', cape='cape', wet='the cape is wet', dry='the cape is dry', first='first', then='then',
               hook='hooks', before='before "take one away"', doubled='before "double"', nothing='none',
               road=[('Two lists', 'guest, coat, hook'), ('One rule', 'the middle must fit'), ('Two orders', 'one away, or two'), ('Wet cape, dry cape', 'the order counts'),
                     ('Brackets', 'they do not count'), ('The way back', 'last step off first')],
               titles=['Three boxes: doctor, baker, painter, then their coats, then the hooks 5, 2 and 4. A long arrow leads from the first box to the last',
                       'Eight hooks in four pairs. Each pair has a coat with the number of the ticket and an umbrella beside it',
                       'The same eight hooks. The coats of tickets 2, 3 and 4 hang on hooks 2, 4 and 6 together with the umbrellas of tickets 1, 2 and 3. The coat of ticket 1 lies in front of a wall',
                       'Two rows. Above, a clean cape and then a puddle. Below, a puddle and then a cape with paw prints',
                       'Three columns: the hooks 5, 6, 7, then 6, 7, 8, then 3, none, 4',
                       'Six steps: two lists, one rule, two orders, wet cape and dry cape, brackets, the way back']),
    'vi': dict(guest=['bác sĩ', 'thợ bánh', 'họa sĩ'], coat=['áo đen', 'áo xanh', 'áo kẻ sọc'], heads=['khách', 'áo', 'móc'], whole='g sau f',
               ticket='vé', wall='tường', none='không có móc 0', puddle='vũng nước', cape='áo choàng', wet='áo choàng ướt', dry='áo choàng khô', first='trước', then='sau',
               hook='các móc', before='trước khi bớt một', doubled='trước khi nhân đôi', nothing='chẳng có',
               road=[('Hai danh sách', 'khách, áo, móc'), ('Một quy tắc', 'khúc giữa phải khớp'), ('Hai thứ tự', 'bớt một, hay bớt hai'), ('Áo ướt, áo khô', 'thứ tự quan trọng'),
                     ('Dấu ngoặc', 'không quan trọng'), ('Đường về', 'gỡ bước cuối trước')],
               titles=['Ba chiếc hộp: bác sĩ, thợ bánh, họa sĩ, rồi áo của họ, rồi các móc 5, 2 và 4. Một mũi tên dài đi từ hộp đầu tới hộp cuối',
                       'Tám cái móc thành bốn đôi. Mỗi đôi có một chiếc áo mang số vé và một chiếc ô bên cạnh',
                       'Vẫn tám cái móc ấy. Áo của vé 2, 3 và 4 treo ở móc 2, 4 và 6, chung với ô của vé 1, 2 và 3. Áo của vé 1 nằm trước bức tường',
                       'Hai hàng. Ở trên là áo choàng sạch rồi tới vũng nước. Ở dưới là vũng nước rồi tới áo choàng có dấu chân',
                       'Ba cột: các móc 5, 6, 7, rồi 6, 7, 8, rồi 3, chẳng có, 4',
                       'Sáu bước: hai danh sách, một quy tắc, hai thứ tự, áo ướt và áo khô, dấu ngoặc, đường về']),
}


def boxes(t):
    s = Sheet(700, 270)
    xs, ys = (110, 350, 590), (72, 114, 156)
    for x, head in zip(xs, t['heads'], strict=True):
        s.rect(x - 70, 44, 140, 138, SAND, PALE, 1.5, 12)
        s.text(x, 30, head, bold=True)
    hooks = sorted(PLACE.values())
    for i, (guest, name) in enumerate(OWNER.items()):
        assert list(PLACE).index(name) == i and list(OWNER).index(guest) == i
        s.text(xs[0], ys[i], t['guest'][i])
        s.text(xs[1], ys[i], t['coat'][i])
        s.text(xs[2], ys[i], hooks[i])
        s.arrow(xs[0] + 62, ys[i] - 6, xs[1] - 62, ys[i] - 6, BLUE)
        s.arrow(xs[1] + 62, ys[i] - 6, xs[2] - 62, ys[hooks.index(PLACE[name])] - 6, ORANGE)
    s.text(230, 58, 'f', italic=True, bold=True, size=18)
    s.text(470, 58, 'g', italic=True, bold=True, size=18)
    s.path(f'M{xs[0]} 190v34H{xs[2]}', 'none', INK, 2.5)
    s.arrow(xs[2], 224, xs[2], 188, INK)
    s.text(350, 250, t['whole'], bold=True)
    return s


def pairs(t, rule, wrong=False):
    s = Sheet(700, 268 if wrong else 250)
    left = 118 if wrong else 60
    step = 74 if wrong else 82
    xs = {h: left + step * (h - 1) for h in range(1, 9)}
    rail(s, left - 34 if not wrong else 82, 690 if wrong else 670, 52, list(xs.values()), list(xs))
    if wrong:
        s.rect(4, 8, 74, 250, '#d9cdbb', GREY, 1.5)
        for k in range(8):
            s.line(4, 8 + 31 * k, 78, 8 + 31 * k, '#ffffff', 2)
        s.rect(11, 92, 60, 26, '#ffffff', GREY, 1, 4)
        s.text(41, 110, t['wall'], bold=True)
    for n in range(1, 5):
        h = rule(n)
        if h:
            coat(s, xs[h] + (21 if wrong else 0), 74, COLOURS[n - 1], n)
    for n in range(1, 5):
        u = umbrella_hook(n)
        umbrella(s, xs[u] - (4 if wrong else 0), 62, '#4d5663', 1.05)
        if wrong and n < 4:
            drops(s, xs[u] + 4, 166, 3)
    if wrong:
        coat(s, xs[1] + 6, 132, COLOURS[0], 1)
        s.text(xs[1] - 30, 246, t['none'], bold=True, at='start', size=15)
    else:
        for n in range(1, 5):
            a, b = xs[2 * n - 1] - 34, xs[2 * n] + 22
            s.path(f'M{a} 178v10H{b}v-10', 'none', INK, 1.8)
            s.text((a + b) / 2, 212, f"{t['ticket']} {n}", bold=True)
    return s


def puddle(s, x, y):
    s.path(f'M{x - 62} {y}c4 -18 40 -20 62 -14c26 -8 60 -2 62 12c0 16 -40 20 -62 14c-26 8 -62 4 -62 -12z', '#bcd6ef', BLUE, 1.8)


def cape(s, x, y, wet):
    s.path(f'M{x - 66} {y + 24}c-6 -34 20 -52 66 -52s72 18 66 52c-20 12 -40 -4 -62 4c-22 10 -46 6 -70 -4z', '#a5587c', INK, 1.6)
    if wet:
        for a, b in ((-34, -2), (-6, -12), (22, 2), (44, -10)):
            s.add(kit.paw(x + a, y + b, 1.05, '#ffffff'))


def walks(t):
    s = Sheet(700, 300)
    for r, wet in enumerate((False, True)):
        y = 80 + 146 * r
        s.add(kit.cat(66, y + 34, 1.0))
        spots = [(250, 'puddle'), (480, 'cape')] if wet else [(250, 'cape'), (480, 'puddle')]
        for (x, what), word in zip(spots, (t['first'], t['then']), strict=True):
            if what == 'puddle':
                puddle(s, x, y + 14)
            else:
                cape(s, x, y + 6, wet)
            s.text(x, y - 38, word, size=15)
            s.text(x, y + 58, t[what])
        s.arrow(108, y + 10, 174, y + 10, INK)
        s.arrow(326, y + 10, 402, y + 10, INK)
        s.text(622, y + 14, t['wet'] if wet else t['dry'], bold=True)
    s.line(20, 152, 680, 152, PALE, 2)
    return s


def way_back(t):
    s = Sheet(700, 250)
    xs, hooks = (590, 350, 110), (5, 6, 7)
    for x, head in zip(xs, (t['hook'], t['before'], t['doubled']), strict=True):
        s.rect(x - 60, 44, 120, 190, SAND, PALE, 1.5, 12)
        s.text(x, 28, head, bold=True)
    for i, h in enumerate(hooks):
        y = 84 + 58 * i
        m = h + 1
        assert less(m) == h
        s.text(xs[0], y + 6, h, size=18)
        s.text(xs[1], y + 6, m, size=18)
        s.arrow(xs[0] - 66, y, xs[1] + 66, y, ORANGE)
        if m % 2 == 0:
            assert double(m // 2) == m and coat_hook(m // 2) == h
            s.text(xs[2], y + 6, m // 2, size=18, bold=True)
            s.arrow(xs[1] - 66, y, xs[2] + 66, y, BLUE)
        else:
            s.line(xs[1] - 66, y, xs[1] - 104, y, GREY, 2, '5 5')
            s.text(xs[2] + 116, y + 6, '×', bold=True, size=20)
            s.text(xs[2], y + 6, t['nothing'])
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((boxes(t), pairs(t, coat_hook), pairs(t, wrong_hook, True), walks(t), way_back(t), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
