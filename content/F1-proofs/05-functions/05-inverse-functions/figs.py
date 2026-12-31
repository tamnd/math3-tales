"""The six pictures of F1 5.5: there and back, hats on shelves, what each fault breaks, two repairs, the square and its root."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SHELF, SHELVES, hook, ticket

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BRASS, GREEN, LOXENN, RED, TAG, coat, rail  # noqa: E402

HAT = {'black': '#3a3d43', 'brown': '#a57f5b', 'grey': '#a9adb3'}
TEXT = {
    'en': dict(there='there', back='back', ticket='ticket', hook='hook', double='double', less='take one away', more='add one', half='halve',
               shelf=dict(black='black', brown='brown', grey='grey', white='white'), many='three hats, one shelf', none='no hat',
               heads=['a shared hook', 'an empty hook'], coats='coats', hooks='hooks', wrong1='the green coat comes home as red', wrong2='from hook 3 one comes to hook 1',
               fix=['each coat comes home', 'choose one hat'], square='square', root='root',
               road=[('Last step first', 'add one, then halve'), ('Two round trips', 'from both ends'), ('Shared hook', 'which coat was it?'), ('Empty hook', 'nothing to answer'),
                     ('Neither fault', 'then one way back'), ('One fault', 'half a way back')],
               titles=['Ticket 19, doubled 38, less one: hook 37. Below, from 37 one more to 38 and halved to 19. Loxenn stands beside the coat on hook 37',
                       'Four shelves. On the black one lie a large, a round and a flat hat, on the brown one a cap, on the grey one a soft hat, the white one is empty',
                       'Two diagrams of coats and hooks with arrows there and back. On the left the green coat goes to hook 1 and returns as the red one. On the right only one arrow leads back, from the empty hook 3 to the red coat, which leads to hook 1',
                       'Two diagrams. On the left the empty hook 3 sends the red coat by a dashed arrow. On the right three hats lead to one shelf, and only one dashed arrow leads back',
                       'The curve of the square and the curve of the root for numbers from 0 upwards, on both sides of a dashed line. The points 1.5, 2.25 and 2.25, 1.5 are joined',
                       'Six steps: last step first, two round trips, shared hook, empty hook, neither fault, one fault']),
    'vi': dict(there='đi', back='về', ticket='vé', hook='móc', double='nhân đôi', less='bớt một', more='thêm một', half='chia đôi',
               shelf=dict(black='đen', brown='nâu', grey='xám', white='trắng'), many='ba mũ, một ngăn', none='không có mũ',
               heads=['móc chung', 'móc trống'], coats='áo', hooks='móc', wrong1='áo xanh về nhà thành áo đỏ', wrong2='từ móc 3 lại về móc 1',
               fix=['áo nào cũng về được nhà', 'chọn một chiếc mũ'], square='bình phương', root='căn bậc hai',
               road=[('Bước cuối gỡ trước', 'thêm một, rồi chia đôi'), ('Hai vòng đi về', 'từ cả hai đầu'), ('Móc chung', 'áo nào mới đúng?'), ('Móc trống', 'không có gì để trả lời'),
                     ('Không lỗi nào', 'có một đường về'), ('Một lỗi', 'một nửa đường về')],
               titles=['Vé 19, nhân đôi được 38, bớt một: móc 37. Ở dưới, từ 37 thêm một thành 38 và chia đôi thành 19. Ông Loxenn đứng cạnh chiếc áo ở móc 37',
                       'Bốn ngăn kệ. Ngăn đen có mũ cao, mũ tròn và mũ dẹt, ngăn nâu có mũ lưỡi trai, ngăn xám có mũ mềm, ngăn trắng không có gì',
                       'Hai sơ đồ áo và móc với mũi tên đi và về. Bên trái áo xanh tới móc 1 rồi về thành áo đỏ. Bên phải chỉ có một mũi tên đi về, từ móc 3 trống tới áo đỏ, mà áo đỏ dẫn tới móc 1',
                       'Hai sơ đồ. Bên trái móc trống số 3 trả về áo đỏ bằng mũi tên nét đứt. Bên phải ba chiếc mũ dẫn tới một ngăn, và chỉ một mũi tên nét đứt dẫn về',
                       'Đường cong bình phương và đường cong căn bậc hai với các số từ 0 trở lên, ở hai bên nét đứt. Hai điểm 1,5; 2,25 và 2,25; 1,5 được nối với nhau',
                       'Sáu bước: bước cuối gỡ trước, hai vòng đi về, móc chung, móc trống, không lỗi nào, một lỗi']),
}


def hat(s, kind, x, y, k=1.0):
    """A hat that stands on (x, y)."""
    c = HAT[SHELF[kind]]
    if kind == 'cap':
        s.path(f'M{x - 20 * k} {y - 2 * k}c0 -26 {38 * k} -26 {38 * k} 0h{16 * k}v3H{x - 20 * k}z', c, INK, 1.4)
        return
    high, wide, brim = {'top hat': (46, 20, 34), 'round hat': (20, 14, 22), 'flat hat': (12, 20, 32), 'soft hat': (24, 18, 32)}[kind]
    top = f'v{-high * k}h{2 * wide * k}v{high * k}' if kind != 'round hat' else f'c0 {-high * 1.5 * k} {2 * wide * k} {-high * 1.5 * k} {2 * wide * k} 0'
    s.path(f'M{x - wide * k} {y - 4 * k}{top}z', c, INK, 1.4)
    s.rect(x - brim * k, y - 5 * k, 2 * brim * k, 5 * k, c, INK, 1.2, 2)


def there(t):
    s = Sheet(700, 250)
    n, h = 19, 37
    assert hook(n) == h and ticket(h) == n
    xs = (86, 270, 454)
    for x, value, word in zip(xs, (n, 2 * n, h), (t['ticket'], '', t['hook']), strict=True):
        s.rect(x - 38, 96, 76, 48, TAG, BRASS, 2, 8)
        s.text(x, 128, value, size=22, bold=True)
        s.text(x, 166, word, size=15)
    for y, sign, words, colour in ((82, 1, (t['double'], t['less']), BLUE), (158, -1, (t['half'], t['more']), ORANGE)):
        for a, b, word in ((xs[0], xs[1], words[0]), (xs[1], xs[2], words[1])):
            p, q = (a + 34, b - 34) if sign == 1 else (b - 34, a + 34)
            s.arrow(p, y + 14 * sign * (1 if sign == 1 else .3), q, y + 14 * sign * (1 if sign == 1 else .3), colour, 3)
            s.text((a + b) / 2, y + (-2 if sign == 1 else 24), word, bold=True)
    s.text(20, 40, t['there'], BLUE, 'start', 18, True)
    s.text(20, 222, t['back'], ORANGE, 'start', 18, True)
    rail(s, 512, 600, 62, [556], [h])
    coat(s, 556, 84, RED, n)
    s.add(kit.person(LOXENN, 650, 236, 1.0, -1, 20))
    s.line(500, 237, 690, 237, PALE, 3)
    return s


def shelves(t):
    s = Sheet(700, 210)
    for i, name in enumerate(SHELVES):
        x = 20 + 236 * (i > 0) + 142 * max(i - 1, 0)
        w = 224 if i == 0 else 130
        s.rect(x, 24, w, 104, SAND, PALE, 1.5, 6)
        s.line(x, 128, x + w, 128, BRASS, 8)
        hats = [h for h in SHELF if SHELF[h] == name]
        for k, kind in enumerate(hats):
            hat(s, kind, x + w * (k + .5) / len(hats), 122, 1.0)
        s.text(x + w / 2, 160, t['shelf'][name], bold=True)
        if len(hats) != 1:
            s.text(x + w / 2, 188, t['many'] if hats else t['none'], ORANGE, bold=True)
    return s


def pair(s, x, coats, hooks, there_, back, wrong=()):
    """Coats on the left, hooks on the right, arrows there and dashed arrows back."""
    s.rect(x, 42, 290, 186, SAND, PALE, 1.5, 12)
    yc = [42 + 186 * (i + .5) / len(coats) for i in range(len(coats))]
    yh = [42 + 186 * (i + .5) / hooks for i in range(hooks)]
    for i, c in enumerate(coats):
        if c in SHELF:
            hat(s, c, x + 48, yc[i] + 16, .8)
        else:
            coat(s, x + 50, yc[i] - 25, c, k=.6)
    for i in range(hooks):
        hole = i not in {b for _, b in there_}
        s.dot(x + 238, yh[i], '#ffffff', 17)
        s.ring(x + 238, yh[i], 17, None, GREY if hole else INK, 1.8, '4 4' if hole else '')
        if coats[0] not in SHELF:
            s.text(x + 238, yh[i] + 6, i + 1, bold=True)
    for a, b in there_:
        s.arrow(x + 90, yc[a] - 5, x + 214, yh[b] - 5, BLUE, 2.6)
    for b, a in back:
        s.arrow(x + 214, yh[b] + 8, x + 90, yc[a] + 8, ORANGE, 3 if (b, a) in wrong else 2.2, '6 4')


def faults(t):
    s = Sheet(700, 268)
    pair(s, 30, (RED, GREEN), 1, ((0, 0), (1, 0)), ((0, 0),))
    pair(s, 380, (RED, GREEN), 3, ((0, 0), (1, 1)), ((2, 0),), ((2, 0),))
    for x, head, note in ((175, t['heads'][0], t['wrong1']), (525, t['heads'][1], t['wrong2'])):
        s.text(x, 28, head, bold=True)
        s.text(x, 254, note, ORANGE, bold=True)
    return s


def repairs(t):
    s = Sheet(700, 268)
    pair(s, 30, (RED, GREEN), 3, ((0, 0), (1, 1)), ((0, 0), (1, 1), (2, 0)), ((2, 0),))
    pair(s, 380, ('top hat', 'round hat', 'flat hat'), 1, ((0, 0), (1, 0), (2, 0)), ((0, 1),), ((0, 1),))
    s.text(618, 176, t['shelf']['black'], bold=True)
    for x, head, note in ((175, t['heads'][1], t['fix'][0]), (525, t['many'], t['fix'][1])):
        s.text(x, 28, head, bold=True)
        s.text(x, 254, note, ORANGE, bold=True)
    return s


def mirror(t, num):
    s = Sheet(700, 370)
    p = s.plane(210, 334, 88, (0, 3), (0, 3), names=('', ''), num=num)
    s.line(*p(0, 0), *p(3.2, 3.2), GREY, 2, '7 6')
    s.curve([p(x / 100, (x / 100) ** 2) for x in range(0, 176)], BLUE, 3.2)
    s.curve([p((x / 100) ** 2, x / 100) for x in range(0, 176)], ORANGE, 3.2)
    a, b = 1.5, 2.25
    s.line(*p(a, b), *p(b, a), GREY, 1.6)
    s.dot(*p(a, b), BLUE, 7)
    s.dot(*p(b, a), ORANGE, 7)
    x, y = p(a, b)
    s.text(x - 14, y - 6, '(a, b)', BLUE, 'end', bold=True)
    x, y = p(b, a)
    s.text(x + 14, y + 20, '(b, a)', ORANGE, 'start', bold=True)
    s.text(p(1.75, 3.06)[0] - 16, p(0, 3.06)[1], t['square'], BLUE, 'end', bold=True)
    s.text(p(3.12, 0)[0] + 12, p(0, 1.72)[1], t['root'], ORANGE, 'start', bold=True)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((there(t), shelves(t), faults(t), repairs(t), mirror(t, num), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
