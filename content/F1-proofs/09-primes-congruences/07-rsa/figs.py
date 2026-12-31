"""The 6 pictures of tale 9.7: the padlock, the way of the card, the 46801 turns, two small clocks, who knows what, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import person
from postoffice import BLUE, BRASS, INK, ORANGE, SAND, SOFT, chart, padlock, place
from sheet import Sheet, both
from sums import HOME, MESSAGE, SEALED, N, P, Q

TEXT = {
    'en': dict(
        titles=['Shut with a thumb, open with a key', 'The way of the postcard', 'Fifteen times home and one more step', 'The message on two small clocks', 'Who knows what', 'What lies on what in tale 9.7'],
        open='open', shut='shut', thumb='with a thumb', key='with the key', anyone='anybody', king='only the king', alice='Alice writes', rule='17 turns', all='everybody reads', wall='on the wall', back='the king',
        lap='home', step='one more turn: the message', of='15 times 3120 turns', clocks=['61 hours', '53 hours'], msg='message 65', card='card 2790', all2='everybody knows', only='the king keeps secret', split='split',
        find='2753 turns', boxes=[('Primes', 'Monday'), ('One recipe', 'Wednesday'), ('Clocks and remainders', 'Thursday'), ('Home', 'Friday morning'), ('Two clocks', 'Friday night'), ('The lock', 'it opens for 2753')]),
    'vi': dict(
        titles=['Đóng bằng ngón cái, mở bằng chìa', 'Đường đi của tấm bưu thiếp', 'Mười lăm lần về nhà, thêm một bước', 'Lời nhắn trên hai đồng hồ nhỏ', 'Ai biết điều gì', 'Điều gì dựa vào điều gì trong truyện 9.7'],
        open='mở', shut='đóng', thumb='ấn ngón cái', key='dùng chìa', anyone='ai cũng làm được', king='chỉ nhà vua', alice='Alice viết', rule='17 vòng quay', all='ai cũng đọc được', wall='trên tường',
        back='nhà vua', lap='về nhà', step='thêm một vòng: lời nhắn', of='15 lần 3120 vòng', clocks=['61 giờ', '53 giờ'], msg='lời nhắn 65', card='bưu thiếp 2790', all2='ai cũng biết', only='nhà vua giữ kín',
        split='phân tích', find='2753 vòng quay',
        boxes=[('Số nguyên tố', 'thứ Hai'), ('Một công thức', 'thứ Tư'), ('Đồng hồ và số dư', 'thứ Năm'), ('Về nhà', 'sáng thứ Sáu'), ('Hai đồng hồ', 'tối thứ Sáu'), ('Ổ khóa', 'mở được bằng 2753')]),
}


def thumb(t, num):
    s = Sheet(700, 214)
    padlock(s, 150, 88, 96, BLUE, True)
    padlock(s, 550, 88, 96, BLUE)
    for x, word in ((150, t['open']), (550, t['shut'])):
        s.text(x, 192, word, size=18, bold=True)
        s.dot(x, 116, INK, 7)
        s.path(f'M{x - 4} 118L{x - 6} 142H{x + 6}L{x + 4} 118Z', INK, INK, 1)
    s.arrow(230, 84, 470, 84, INK, 3)
    s.text(350, 48, t['thumb'], size=17, bold=True)
    s.text(350, 70, t['anyone'], SOFT, size=16)
    s.arrow(470, 138, 230, 138, ORANGE, 3, '8 5')
    s.text(350, 164, t['key'], ORANGE, size=17, bold=True)
    s.text(350, 186, t['king'], SOFT, size=16)
    return s


def note(s, x, y, words, colour=SAND, w=104):
    s.rect(x - w / 2, y, w, 52, colour, INK, 2, 4, .5 if colour != SAND else 1)
    s.text(x, y + 34, words, size=22, bold=True)


def road(t, num):
    s = Sheet(700, 236)
    s.add(person('alice', 60, 214, 1.15))
    note(s, 176, 116, MESSAGE)
    s.text(176, 194, t['alice'], size=16)
    s.arrow(234, 142, 346, 142, INK, 3)
    s.text(290, 128, t['rule'], size=16, bold=True)
    note(s, 406, 116, SEALED, BLUE)
    s.text(406, 194, t['all'], size=16)
    s.rect(290 - 82, 14, 164, 58, '#fff', INK, 2, 4)
    s.text(258, 38, N, size=20, bold=True)
    s.text(334, 38, 17, size=20, bold=True)
    s.text(290, 60, t['wall'], SOFT, size=15)
    s.line(290, 76, 290, 106, SOFT, 1.5, '4 4')
    s.arrow(466, 142, 562, 142, ORANGE, 3, '8 5')
    s.text(514, 128, '?', ORANGE, size=24, bold=True)
    note(s, 624, 116, '?')
    s.text(624, 194, t['back'], size=16)
    return s


def laps(t, num):
    s, x0, w = Sheet(700, 190), 26, 38
    for k in range(15):
        x = x0 + w * k
        s.path(f'M{x + 2} 96Q{x + w / 2} 34 {x + w - 5} 92', stroke=BLUE, width=3)
        s.arrow(x + w - 8, 86, x + w - 3, 95, BLUE, 3, head=9)
    s.line(x0, 100, x0 + 15 * w + 8, 100, INK, 2)
    for k in range(16):
        s.dot(x0 + w * k, 100, INK, 4)
        s.text(x0 + w * k, 124, 1, size=16, bold=True)
    s.text(x0 + 7.5 * w, 30, t['of'], BLUE, size=17, bold=True)
    x = x0 + 15 * w
    s.arrow(x + 7, 100, x + 58, 100, ORANGE, 4)
    s.dot(x + 76, 100, ORANGE, 16)
    s.text(x + 76, 106, MESSAGE, '#fff', size=17, bold=True)
    s.text(674, 158, t['step'], ORANGE, 'end', 17, bold=True)
    s.text(26, 158, f'15 · {HOME} + 1 = 17 · 2753', at='start', size=17, bold=True)
    return s


def clocks(t, num):
    s = Sheet(700, 330)
    for cx, n, words in ((180, P, t['clocks'][0]), (520, Q, t['clocks'][1])):
        cy = 158
        s.text(cx, 24, words, size=17, bold=True)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="120" fill="#fff" stroke="{BRASS}" stroke-width="5"/>')
        for k in range(n):
            (x1, y1), (x2, y2) = place(cx, cy, 116, n, k), place(cx, cy, 104 if k % 5 == 0 else 110, n, k)
            s.line(x1, y1, x2, y2, INK, 1)
        for number, colour, dash, r in ((MESSAGE, ORANGE, None, 68), (SEALED, BLUE, '8 5', 68)):
            x, y = place(cx, cy, r, n, number % n)
            s.arrow(cx, cy, x, y, colour, 4.5, dash, head=13)
            x, y = place(cx, cy, 86, n, number % n)
            s.text(x, y + 6, number % n, colour, size=18, bold=True)
        s.dot(cx, cy, INK, 6)
    s.line(150, 312, 196, 312, ORANGE, 4.5)
    s.text(206, 318, t['msg'], ORANGE, 'start', 17, bold=True)
    s.line(400, 312, 446, 312, BLUE, 4.5, '8 5')
    s.text(456, 318, t['card'], BLUE, 'start', 17, bold=True)
    return s


def knows(t, num):
    s = Sheet(700, 250)
    s.rect(20, 44, 212, 186, SAND, INK, 2, 8)
    s.rect(330, 44, 350, 186, ORANGE, INK, 2, 8, .16)
    s.text(126, 30, t['all2'], size=17, bold=True)
    s.text(505, 30, t['only'], size=17, bold=True)
    note(s, 126, 72, N)
    note(s, 126, 154, 17)
    note(s, 408, 72, '61, 53', ORANGE, 112)
    note(s, 602, 72, '60 · 52', ORANGE, 112)
    note(s, 602, 154, 2753, ORANGE, 112)
    s.arrow(182, 98, 346, 98, INK, 3, '3 5')
    s.text(281, 86, t['split'], size=15, bold=True)
    s.arrow(468, 98, 542, 98, INK, 3)
    s.arrow(602, 127, 602, 151, INK, 3)
    s.arrow(182, 180, 542, 180, INK, 2)
    return s


def chain(t, num):
    s = Sheet(700, 316)
    spots = dict(primes=(135, 12), hours=(375, 12), recipe=(20, 128), home=(255, 128), two=(490, 128), lock=(255, 244))
    boxes = dict(zip(('primes', 'recipe', 'hours', 'home', 'two', 'lock'), t['boxes'], strict=True))
    chart(s, {k: (*xy, *boxes[k], ORANGE if k == 'lock' else BLUE if k == 'primes' else None) for k, xy in spots.items()},
          [('primes', 'recipe'), ('primes', 'home'), ('hours', 'home'), ('hours', 'two'), ('recipe', 'lock'), ('home', 'lock'), ('two', 'lock')], w=190)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((thumb, road, laps, clocks, knows, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
