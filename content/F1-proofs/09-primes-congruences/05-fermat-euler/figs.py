"""The 7 pictures of tale 9.5: the crank at 3, the crank at 2 on ten hours, six letters, the same with ten hours, the inverses, the clock of the turns, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from postoffice import BLUE, BRASS, GREY, INK, ORANGE, SAND, SOFT, chart, clock, hop, place
from sheet import Sheet, both
from sums import partner, path

TEXT = {
    'en': dict(
        titles=['Six turns by 3', 'Ten hours and no way home', 'Six letters change places', 'Two letters in one hole', 'Who is inverse to whom', 'A hundred turns by 3', 'What lies on what in tale 9.5'],
        turn='turn', hour='hour', crank='crank: {}', before='before', after='after', times='each goes to 3 times its number, on the clock', twice='each goes to 2 times its number, on the clock', empty='empty', self='its own inverse',
        none='no inverse', hours=['7 hours', '10 hours'], turns='turns', full='100 turns = 16 full rounds + 4 turns', stand='hour {}',
        boxes=[('One may cancel', 'if a and n are coprime'), ('The letters', 'the same hours again'), ('Fermat', 'n prime: n - 1 turns'), ('Euler', 'only hours with an inverse'),
               ('The inverse', 'one step before home')]),
    'vi': dict(
        titles=['Sáu vòng quay với số 3', 'Mặt số mười giờ và không có đường về', 'Sáu lá thư đổi chỗ', 'Hai lá thư chung một ngăn', 'Ai là nghịch đảo của ai', 'Một trăm vòng quay với số 3',
                'Điều gì dựa vào điều gì trong truyện 9.5'],
        turn='vòng quay', hour='giờ', crank='tay quay: {}', before='trước', after='sau', times='mỗi lá sang ngăn có số gấp 3, tính trên đồng hồ', twice='mỗi lá sang ngăn có số gấp 2, tính trên đồng hồ', empty='trống', self='là nghịch đảo của chính mình',
        none='không có nghịch đảo', hours=['mặt số 7 giờ', 'mặt số 10 giờ'], turns='vòng quay', full='100 vòng = 16 lần về nhà + 4 vòng', stand='giờ {}',
        boxes=[('Giản ước được', 'khi a, n nguyên tố cùng nhau'), ('Những lá thư', 'vẫn những giờ ấy'), ('Fermat', 'n nguyên tố: n - 1 vòng'), ('Euler', 'chỉ các giờ có nghịch đảo'),
               ('Nghịch đảo', 'cách nhà một bước')]),
}


def strip(s, x, y, hours, t, w=44, mark=(1,)):
    """The turns and, below them, the hours."""
    s.text(x - 12, y + 6, t['turn'], SOFT, 'end', 15)
    s.text(x - 12, y + 40, t['hour'], INK, 'end', 16, bold=True)
    for k, h in enumerate(hours):
        s.text(x + w * k + w / 2, y + 6, k, SOFT, size=15)
        s.rect(x + w * k, y + 18, w, 32, ORANGE if h in mark else SAND, INK, 1.2, opacity=.55 if h in mark else 1)
        s.text(x + w * k + w / 2, y + 40, h, size=18, bold=True)


def rounds(t, num, n, a, hours, mark):
    s = Sheet(700, 262)
    clock(s, 140, 130, 116, n, None, mark, size=18)
    steps = list(zip(hours, hours[1:], strict=False))
    for i, j in steps:
        hop(s, 140, 130, 78, n, i, j, ORANGE if j in mark or i in mark else BLUE)
    for k, (i, j) in enumerate(steps, 1):
        (x1, y1), (x2, y2) = place(140, 130, 78, n, i), place(140, 130, 78, n, j)
        x, y = .66 * x1 + .28 * x2 + .06 * 140, .66 * y1 + .28 * y2 + .06 * 130
        s.dot(x, y, '#fff', 9)
        s.ring(x, y, 9, 9, GREY, 1.2, None)
        s.text(x, y + 4.5, k, size=13, bold=True)
    s.text(370, 62, t['crank'].format(a), at='start', size=18, bold=True)
    return s


def seven(t, num):
    hours = path(3, 7, 6)
    s = rounds(t, num, 7, 3, hours, (1,))
    strip(s, 370, 112, hours, t)
    return s


def ten(t, num):
    hours = path(2, 10, 6)
    s = rounds(t, num, 10, 2, hours[:6], (1,))
    strip(s, 370, 112, hours, t)
    return s


def letters(t, holes, a, n, land, words, wide):
    s = Sheet(700, 262)
    left = 350 - wide * len(land) / 2 + 24
    where = {h: left + wide * k for k, h in enumerate(land)}
    for y, word in ((52, t['before']), (182, t['after'])):
        s.text(left - 12, y + 26, word, at='end', size=16)
    got = {h: 0 for h in land}
    for h in holes:
        got[a * h % n] += 1
    for h, x in where.items():
        if h in holes:
            s.rect(x + 3, 52, wide - 6, 38, BLUE, INK, 1.4, 3, .3)
            s.text(x + wide / 2, 78, h, size=18, bold=True)
        bad = got[h] != 1
        s.rect(x + 3, 182, wide - 6, 38, (ORANGE if got[h] else 'none') if bad else BLUE, INK if got[h] else GREY, 1.4, 3, .5 if bad else .3)
        s.text(x + wide / 2, 208, h, INK if got[h] else SOFT, size=18, bold=bool(got[h]))
        if not got[h]:
            s.text(x + wide / 2, 240, t['empty'], SOFT, size=14)
    for h in holes:
        x, z = where[h] + wide / 2, where[a * h % n] + wide / 2
        s.arrow(x, 93, z + (x - z) * .05, 178, INK if got[a * h % n] == 1 else ORANGE, 2, head=10)
    s.text(350, 28, words, size=17, bold=True)
    return s


def six(t, num):
    return letters(t, range(1, 7), 3, 7, range(1, 7), t['times'], 78)


def nine(t, num):
    return letters(t, range(1, 10), 2, 10, range(10), t['twice'], 58)


def friends(t, num):
    s = Sheet(700, 322)
    for cx, n, words in ((180, 7, t['hours'][0]), (520, 10, t['hours'][1])):
        clock(s, cx, 160, 116, n, size=18)
        s.text(cx, 26, words, size=17, bold=True)
        for a in range(n):
            b = partner(a, n)
            x, y = place(cx, 160, 95, n, a)
            if b is None:
                s.dot(x, y, '#d4d4d4', 14)
                s.text(x, y + 6, a, SOFT, size=18)
            elif b == a:
                s.ring(x, y, 14, 14, ORANGE, 2.5, None)
            elif a < b:
                (x1, y1), (x2, y2) = place(cx, 160, 78, n, a), place(cx, 160, 78, n, b)
                s.line(x1, y1, x2, y2, BLUE, 4)
    s.ring(100, 306, 9, 9, ORANGE, 2.5, None)
    s.text(116, 311, t['self'], at='start', size=16)
    s.dot(400, 306, '#d4d4d4', 9)
    s.text(416, 311, t['none'], at='start', size=16)
    return s


def turns(t, num):
    s, cx, cy = Sheet(700, 300), 200, 150
    s.ring(cx, cy, 92, 92, BRASS, 4, None)
    for k, h in enumerate(path(3, 7, 5)):
        x, y = place(cx, cy, 92, 6, k)
        s.dot(x, y, ORANGE if k == 4 else '#fff', 17)
        s.ring(x, y, 17, 17, INK, 1.5, None)
        s.text(x, y + 6, k, '#fff' if k == 4 else INK, size=18, bold=True)
        x, y = place(cx, cy, 126, 6, k)
        s.text(x, y + 6 + (k == 3) * 4, t['stand'].format(h), ORANGE if k == 4 else INK, 'middle' if k in (0, 3) else ('start' if k < 3 else 'end'), 16, bold=k == 4)
    s.text(cx, cy + 5, t['turns'], SOFT, size=16)
    s.text(500, 140, t['full'], size=17, bold=True)
    s.text(500, 172, '3 · 3 · 3 · 3 = 81 = 11 · 7 + 4', size=17)
    return s


def chain(t, num):
    s = Sheet(700, 276)
    spots = {'cancel': (245, 12), 'letters': (245, 108), 'fermat': (478, 204), 'euler': (245, 204), 'inverse': (12, 204)}
    colour = {'letters': BLUE, 'fermat': ORANGE, 'euler': ORANGE}
    chart(s, {k: (*spots[k], *box, colour.get(k)) for k, box in zip(spots, t['boxes'], strict=True)},
          [('cancel', 'letters'), ('letters', 'fermat'), ('letters', 'euler'), ('inverse', 'euler', 'side')], w=210)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((seven, ten, six, nine, friends, turns, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
