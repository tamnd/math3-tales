"""The six pictures of F1 5.2: the rail of the orchestra and the chorus, its arrows, and the way there and back."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COATS, HOOK, HOOKS, WARM, WET, image, preimage

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BROWN, FOG, FUR, GREEN, NAVY, RED, arrows, coat, drops, rail  # noqa: E402

COLOURS = dict(zip(COATS, [NAVY, FOG, BROWN, RED, FUR, GREEN], strict=True))
TEXT = {
    'en': dict(names=['drum', 'harp', 'trumpet', 'tenor', 'soprano', 'alto'], orchestra='orchestra', chorus='chorus', coats='coats', hooks='hooks',
               both='on both notes', warm='warm', wet='wet', wetwarm='warm and wet', start='start', there='there', back='back again', hook='hook', more='one coat more',
               fewer='one hook fewer', stretch='from −1 to 2', result='from 0 to 4',
               road=[('Two notes', 'hook 4 on both'), ('Image', 'where the coats go'), ('A shared hook', '"and" can be lost'), ('Preimage', 'who came to the hook'),
                     ('One coat, one hook', '"and", "or", "not" stay'), ('There and back', 'more coats, fewer hooks')],
               titles=['A rail with six hooks: drum on 1, harp on 3, trumpet and tenor on 4, soprano and alto on 5. Oliver sits behind the stove, which stands below hooks 3 and 4',
                       'An arrow diagram: drum to 1, harp to 3, trumpet and tenor to 4, soprano and alto to 5. Hook 4 is marked',
                       'Six hooks with their coats. A warm frame surrounds hooks 3 and 4 above a stove, and drops fall from a pipe on hooks 4 and 5',
                       'Above: trumpet goes to hook 4, and trumpet and tenor come back. Below: hooks 5 and 6 give soprano and alto, and only hook 5 comes back',
                       'The curve of the squares from −1 to 2 with a thick stretch from 0 to 4 on the upright axis',
                       'Six steps: two notes, image, a shared hook, preimage, one coat one hook, there and back']),
    'vi': dict(names=['trống', 'đàn hạc', 'kèn', 'nam cao', 'nữ cao', 'nữ trầm'], orchestra='dàn nhạc', chorus='hợp xướng', coats='áo', hooks='móc',
               both='có trên cả hai mảnh giấy', warm='ấm', wet='ướt', wetwarm='vừa ấm vừa ướt', start='bắt đầu', there='tới nơi', back='quay về', hook='móc', more='thừa một áo',
               fewer='thiếu một móc', stretch='từ −1 đến 2', result='từ 0 đến 4',
               road=[('Hai mảnh giấy', 'cùng có móc 4'), ('Ảnh', 'các áo đi tới đâu'), ('Móc chung', 'có thể mất chữ "và"'), ('Tạo ảnh', 'áo nào đến móc này'),
                     ('Mỗi áo một móc', 'giữ "và", "hoặc", "không"'), ('Đi rồi về', 'thừa áo, thiếu móc')],
               titles=['Thanh treo có sáu móc: trống ở 1, đàn hạc ở 3, kèn và nam cao ở 4, nữ cao và nữ trầm ở 5. Oliver ngồi sau bếp lò, đặt dưới móc 3 và 4',
                       'Sơ đồ mũi tên: trống tới 1, đàn hạc tới 3, kèn và nam cao tới 4, nữ cao và nữ trầm tới 5. Móc 4 được đánh dấu',
                       'Sáu cái móc và những chiếc áo. Khung ấm bao quanh móc 3 và 4 phía trên bếp lò, giọt nước từ đường ống rơi xuống móc 4 và 5',
                       'Ở trên: kèn tới móc 4, khi quay về có kèn và nam cao. Ở dưới: móc 5 và 6 cho nữ cao và nữ trầm, chỉ có móc 5 quay về',
                       'Đường cong bình phương từ −1 đến 2, có một đoạn đậm từ 0 đến 4 trên trục đứng',
                       'Sáu bước: hai mảnh giấy, ảnh, móc chung, tạo ảnh, mỗi áo một móc, đi rồi về']),
}


def hang(s, t, xs, y, size=14):
    for h, x in zip(HOOKS, xs, strict=True):
        here = [c for c in COATS if HOOK[c] == h]
        for k, c in enumerate(here):
            coat(s, x + 2 + (14 if len(here) == 2 and k == 0 else -10 if len(here) == 2 else 0), y + 22 + 4 * (1 - k), COLOURS[c])
        for k, c in enumerate(here):
            s.text(x, y + 130 + 20 * k, t['names'][COATS.index(c)], size=size)


def stove(s, x, y, k):
    """An iron stove with a glowing window. It stands on (x, y)."""
    s.rect(x - 50 * k, y - 88 * k, 100 * k, 78 * k, '#5b5f66', INK, 2, 8 * k)
    s.rect(x - 30 * k, y - 64 * k, 60 * k, 34 * k, '#e08a3c', INK, 1.6, 5 * k)
    s.rect(x - 44 * k, y - 10 * k, 10 * k, 10 * k, INK)
    s.rect(x + 34 * k, y - 10 * k, 10 * k, 10 * k, INK)


def scene(t):
    s = Sheet(700, 410)
    xs = [130 + 88 * i for i in range(6)]
    rail(s, 90, 614, 58, xs, HOOKS)
    hang(s, t, xs, 58)
    s.rect(xs[3] - 22, 16, 44, 36, 'none', ORANGE, 2.4, 6)
    s.text(xs[3], 232, t['both'], bold=True, size=15)
    s.add(kit.person('oliver', (xs[2] + xs[3]) / 2, 394, 1.15, 1, 20))
    stove(s, (xs[2] + xs[3]) / 2, 394, 1.0)
    s.add(kit.person('alice', 190, 394, 1.05, 1, 50), kit.cat(520, 394, .85))
    s.line(16, 394, 684, 394, PALE, 3)
    return s


def diagram(t):
    s = Sheet(700, 330)
    pairs = [(i, HOOKS.index(HOOK[c])) for i, c in enumerate(COATS)]
    ys, _ = arrows(s, t['names'], HOOKS, pairs, 250, 560, 48, 40, (t['coats'], t['hooks']), marks=(3,))
    for a, word in ((0, 'orchestra'), (3, 'chorus')):
        s.path(f'M182 {ys[a] - 14}h-10v{2 * 40 + 28}h10', 'none', INK, 1.8)
        s.text(160, ys[a + 1] + 5, t[word], at='end', bold=True)
    s.line(182, (ys[2] + ys[3]) / 2, 316, (ys[2] + ys[3]) / 2, GREY, 1.5, '6 5')
    return s


def weather(t):
    s = Sheet(700, 336)
    xs = [80 + 108 * i for i in range(6)]
    s.rect(xs[2] - 50, 32, 108 + 104, 216, '#fbe3cc', ORANGE, 2, 12)
    s.rect(xs[3] - 48, 38, 108 + 100, 204, '#dbe8f6', BLUE, 2, 12, .55)
    s.line(xs[3] - 60, 16, xs[4] + 64, 16, GREY, 12)
    rail(s, 24, 676, 84, xs, HOOKS)
    hang(s, t, xs, 84)
    for x in (xs[3] - 34, xs[3] + 34, xs[4] - 34, xs[4] + 34):
        drops(s, x, 26, 2)
        drops(s, x, 100, 3)
    s.text(xs[2] - 12, 272, t['warm'], bold=True)
    s.text(xs[3], 272, t['wetwarm'], bold=True)
    s.text(xs[4] + 28, 272, t['wet'], bold=True)
    stove(s, (xs[2] + xs[3]) / 2, 330, .5)
    assert (WARM, WET) == ({3, 4}, {4, 5})
    return s


def back(t):
    s = Sheet(700, 300)
    cols = (120, 350, 580)
    for x, head in zip(cols, ('start', 'there', 'back'), strict=True):
        s.text(x, 24, t[head], bold=True)
    name = dict(zip(COATS, t['names'], strict=True))
    rows = [([name['trumpet']], [f"{t['hook']} {h}" for h in sorted(image(HOOK, {'trumpet'}))],
             [name[c] for c in COATS if c in preimage(HOOK, image(HOOK, {'trumpet'}))], t['more'], 1),
            ([f"{t['hook']} {h}" for h in (5, 6)], [name[c] for c in COATS if c in preimage(HOOK, {5, 6})],
             [f"{t['hook']} {h}" for h in sorted(image(HOOK, preimage(HOOK, {5, 6})))], t['fewer'], None)]
    for r, (*cells, note, extra) in enumerate(rows):
        y = 44 + 128 * r
        for x, words in zip(cols, cells, strict=True):
            s.rect(x - 80, y, 160, 84, SAND, PALE, 1.5, 12)
            for k, word in enumerate(words):
                line = y + (48 if len(words) == 1 else 34 + 30 * k)
                if x == cols[2] and k == extra:
                    s.rect(x - 60, line - 20, 120, 28, '#fbe3cc', ORANGE, 1.6, 6)
                s.text(x, line, word)
        for a, b in ((cols[0], cols[1]), (cols[1], cols[2])):
            s.arrow(a + 86, y + 42, b - 86, y + 42, BLUE)
        s.text(cols[2], y + 104, note, bold=True, size=15)
    return s


def curve(t, num):
    s = Sheet(700, 330)
    p = s.plane(300, 270, 62, (-2, 3), (0, 4), unit_y=54, names=('x', ''), num=num)
    s.curve([p(x / 50, (x / 50) ** 2) for x in range(-50, 101)], BLUE, 3)
    s.line(*p(-1, 0), *p(2, 0), INK, 6)
    s.line(*p(0, 0), *p(0, 4), ORANGE, 6)
    for x in (-1, 2):
        s.line(*p(x, 0), *p(x, x * x), GREY, 1.6, '5 5')
        s.line(*p(0, x * x), *p(x, x * x), GREY, 1.6, '5 5')
        s.dot(*p(x, x * x), BLUE, 6)
    s.dot(*p(0, 0), BLUE, 7)
    s.text(p(.5, 0)[0], 316, t['stretch'], bold=True)
    s.text(p(0, 2.5)[0] - 34, p(0, 2.5)[1], t['result'], at='end', bold=True)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((scene(t), diagram(t), weather(t), back(t), curve(t, num), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
