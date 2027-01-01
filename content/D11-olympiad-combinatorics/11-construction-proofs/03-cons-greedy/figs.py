"""The pictures of tale 11.3."""
from fractions import Fraction as F

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LOAF, SHARE, greedy

NOLBREN = ('bernard', dict(coat='#7c8a4a', hair='#a8713c'))
CRUST = '#c98f4e'
TEXT = {
    'en': dict(
        titles=['The loaf in fifteen parts and the box of flags', 'Three halvings and the rest', 'The share in three pieces', 'Three portions laid along one loaf', 'The numerators go down', 'The flags on the edge of the loaf', 'Coins for the amount 6', 'The road of this tale'],
        name='Nolbren', loaf='one loaf: 1,200 g', share='7/15 = 560 g', box='flags, one of each kind', rest='rest 35 g', zoom='rest 35 g, 16 times larger', same='16 × 35 = 560', lastg='10 g', third='the piece 1/3',
        portion='portion {}', out='sticks out: 6/15', one='one loaf = 15/15', first='share {}', below='a rest below 1/6', greedy='greedy', best='fewest', stuck='without the 1', coins='{} coins', open='2 is left', zero='nothing left',
        road=[('Halving', 'less, but never nothing'), ('The largest flag', '1/3, 1/8, 1/120'), ('What falls?', 'the numerator'), ('Why?', 'less than one portion'), ('No flag twice', 'the next one is smaller'), ('Is it the best?', 'not always: 3 + 3')]),
    'vi': dict(
        titles=['Ổ bánh chia mười lăm phần và hộp cờ', 'Ba lần chia đôi và phần còn thiếu', 'Suất bánh ghép từ ba miếng', 'Ba suất bánh đặt dọc theo một ổ', 'Các tử số đi xuống', 'Các lá cờ trên mép ổ bánh', 'Những đồng xu để trả 6', 'Con đường của truyện này'],
        name='bác Nolbren', loaf='một ổ bánh: 1200 g', share='7/15 = 560 g', box='cờ, mỗi loại một lá', rest='thiếu 35 g', zoom='phần thiếu 35 g, phóng to 16 lần', same='16 × 35 = 560', lastg='10 g', third='miếng 1/3',
        portion='suất {}', out='thò ra: 6/15', one='một ổ = 15/15', first='suất bánh {}', below='chỗ trống dưới 1/6', greedy='tham lam', best='ít nhất', stuck='không có đồng 1', coins='{} đồng', open='còn phải trả 2', zero='hết',
        road=[('Chia đôi', 'ít dần mà không hết'), ('Cờ lớn nhất', '1/3, 1/8, 1/120'), ('Cái gì giảm?', 'tử số'), ('Vì sao?', 'thò ra chưa tới một suất'), ('Không cờ nào lặp', 'cờ sau luôn nhỏ hơn'), ('Có tốt nhất không?', 'chưa chắc: 3 + 3')]),
}


def flag(s, x, y, words, h=46, w=54):
    """A paper flag on a stick. The stick stands at (x, y)."""
    s.line(x, y, x, y - h, INK, 2)
    s.rect(x, y - h, w, 24, '#fff', INK, 1.5, 2)
    s.text(x + w / 2, y - h + 18, words, bold=True, size=15)


def loaf(s, x, y, w, h):
    s.rect(x, y, w, h, SAND, CRUST, 4, 14)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 300)
    x, w = 30, 480
    loaf(s, x, 60, w, 70)
    s.rect(x + 2, 62, w * 7 / 15 - 2, 66, ORANGE, r=12, opacity=.55)
    for i in range(1, 15):
        s.line(x + i * w / 15, 62, x + i * w / 15, 128, CRUST, 1.5, '4 4')
    s.text(x + w / 2, 40, t['loaf'])
    s.text(x + w * 7 / 30, 156, t['share'], bold=True)
    s.line(x, 138, x + w * 7 / 15, 138, INK, 2)
    s.rect(x, 246, w, 34, '#a88a5c', INK, 2, 4)
    for i in range(7):
        flag(s, x + 16 + i * 66, 246, f'1/{i + 2}' if i < 6 else '...', 42, 48)
    s.text(x + w - 8, 196, t['box'], at='end', size=15)
    s.add(person(NOLBREN, 610, 262, 1.35, -1, 25))
    s.text(610, 288, t['name'], bold=True)
    s.save('01', lang, next(names))

    s = Sheet(700, 290)
    for row, (x0, width, unit) in enumerate(((30, 560, 1), (30, 560, 16))):
        y = 50 + row * 130
        x = x0
        for i, g in enumerate((300, 150, 75)):
            piece = width * g / 560
            s.rect(x, y, piece, 56, SAND, CRUST, 2.5, 5)
            words = f'1/{2 ** (i + 2) * unit}'
            s.text(x + piece / 2, y + 34, words, bold=True)
            x += piece
        s.rect(x, y, width * 35 / 560, 56, '#fff', ORANGE, 2.5, 3)
    s.text(30, 36, t['share'], bold=True, at='start')
    s.text(590, 36, t['rest'], bold=True, at='end')
    s.line(555, 108, 30, 176, ORANGE, 1.5, '6 5')
    s.line(590, 108, 590, 176, ORANGE, 1.5, '6 5')
    s.text(30, 264, t['zoom'], at='start', bold=True)
    s.text(590, 264, t['same'], at='end')
    s.save('02', lang, next(names))

    flags, rests = greedy(SHARE)
    s = Sheet(700, 210)
    x = 50
    for n in flags:
        piece = LOAF / n
        s.rect(x, 90, piece, 70, SAND if n < 100 else ORANGE, CRUST, 2.5, 4)
        if n < 100:
            s.text(x + piece / 2, 132, num(LOAF // n) + ' g')
        flag(s, x + piece / 2, 90, f'1/{n}', 52, 62)
        x += piece
    s.text(x + 8, 132, t['lastg'], at='start')
    s.line(50, 174, 610, 174, GREY, 1.5)
    s.text(50, 198, t['share'], at='start', bold=True)
    s.save('03', lang, next(names))

    s = Sheet(700, 250)
    unit, x = 28, 50
    loaf(s, x, 150, 15 * unit, 46)
    s.text(x + 7.5 * unit, 180, t['one'], bold=True)
    for i in range(3):
        a = x + i * 7 * unit
        s.rect(a, 70, 7 * unit, 46, BLUE if i % 2 else ORANGE, INK, 2, 3, opacity=.35)
        for j in range(1, 7):
            s.line(a + j * unit, 70, a + j * unit, 78, INK, 1.5)
        s.text(a + 3.5 * unit - (30 if i == 2 else 0), 102, t['portion'].format(i + 1))
    end = x + 15 * unit
    s.line(end, 50, end, 216, INK, 2.5, '7 5')
    s.line(end, 128, x + 21 * unit, 128, ORANGE, 5)
    s.text(end + 3 * unit, 156, t['out'], bold=True)
    for i, n in ((1, 7), (2, 14), (3, 21)):
        s.text(x + i * 7 * unit, 58, f'{n}/15', size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 290)
    for k, share in enumerate((SHARE, F(4, 13))):
        rests = [share] + greedy(share)[1]
        tops, labels = [F(r).numerator for r in rests], [str(r) for r in rests]
        x0 = 50 + k * 340
        s.line(x0 - 20, 240, x0 + 280, 240, INK, 2)
        for i, top in enumerate(tops):
            s.bar(x0 + i * 70, 240 - top * 24, 46, top * 24, ORANGE if k == 0 else BLUE, .7)
            s.text(x0 + i * 70 + 23, 230 - top * 24, str(top), bold=True, size=20)
            s.text(x0 + i * 70 + 23, 264, labels[i], size=15)
        s.text(x0 + 180, 50, t['first'].format(share), bold=True)
    s.save('05', lang, next(names))

    s = Sheet(700, 240)
    x, w = 40, 1160
    s.rect(x, 110, w * .5 + 40, 50, SAND, CRUST, 3, 4)
    s.line(x, 110, x, 184, INK, 2)
    s.text(x, 204, '0', size=15)
    for n in (2, 3, 4, 5):
        flag(s, x + w / n, 110, f'1/{n}', 62, 44)
    for n, step in ((3, '1/6'), (4, '1/12'), (5, '1/20')):
        a, b = x + w / n, x + w / (n - 1)
        y = 128
        s.line(a + 2, y, b - 2, y, ORANGE if n == 3 else BLUE, 5)
        s.text((a + b) / 2, y + 22, step, bold=True, size=15)
    s.line(x + 2, 184, x + w / 3, 184, INK, 3)
    s.text(x + w / 6, 204, t['third'], bold=True)
    s.line(x + 2, 220, x + w / 6, 220, ORANGE, 5)
    s.text(x + w / 6 + 12, 226, t['below'], at='start', size=15)
    s.save('06', lang, next(names))

    s = Sheet(700, 270)
    unit = 62
    for i, (label, coins, end) in enumerate(((t['greedy'], (4, 1, 1), t['coins'].format(3)), (t['best'], (3, 3), t['coins'].format(2)), (t['stuck'], (4,), t['open']))):
        y, x = 26 + i * 80, 150
        s.text(138, y + 34, label, at='end', bold=True, size=15)
        for c in coins:
            s.rect(x + 2, y, c * unit - 4, 54, {4: ORANGE, 3: BLUE, 1: SAND}[c], INK, 2, 24, opacity=.6)
            s.text(x + c * unit / 2, y + 35, str(c), bold=True, size=20)
            x += c * unit
        if x < 150 + 6 * unit:
            s.path(f'M{x + 2} {y}h{2 * unit - 4}v54h-{2 * unit - 4}Z', 'none', INK, 2, extra='stroke-dasharray="6 5"')
            s.text(x + unit, y + 35, '?', bold=True, size=20)
        s.text(534, y + 34, end, at='start')
    s.save('07', lang, next(names))

    s = Sheet(700, 205)
    s.road(t['road'])
    s.save('08', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
