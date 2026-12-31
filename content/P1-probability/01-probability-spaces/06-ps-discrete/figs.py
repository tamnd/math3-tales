"""The six pictures of P1 1.6: equal weights, a slow strip, two boards, two orders, baskets."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ORDER, basket, half, slow

TEXT = {
    'en': dict(
        keys='keys', each='each 1/1000', none='each 0', pound='1 pound', nail='full at key 1000, too much at key 1001',
        rest='rest', key='key', room='room', halves='halves', slow_='the slow board', from10='10 on', pounds='share of the pound',
        old='order of the board', new='order of the floor', basket='basket {}', holds='holds {}',
        road=[('One pound', 'all weights together'), ('Not alike', 'the nail or nothing'), ('Falling weights', 'halves, the slow board'), ('Any order', 'finite bunches'), ('Baskets', 'the third rule'), ('Weights say it all', 'on a list')],
        titles=['A line rises evenly and goes above the height of one pound after 1000 keys. A second line stays at 0',
                'A strip from 0 to 1 that is cut at 1/2, 2/3, 3/4 and 4/5. The rest is grey',
                'Pairs of columns for the rooms 1 to 9 and one pair for all rooms from 10 on. There the slow board has 0.1 and the halves nearly nothing',
                'Two strips with the same pieces for the keys 1 to 6. In the lower one the pieces 2 and 1, 4 and 3, 6 and 5 have changed places',
                'Three baskets with the keys 1, 3, 5, 7, then 2, 6, 10, 14, then 4, 12, 20, 28',
                'Six steps: one pound, not alike, falling weights, any order, baskets, weights say it all']),
    'vi': dict(
        keys='số chìa', each='mỗi chìa 1/1000', none='mỗi chìa 0', pound='1 cân', nail='chìa 1000 thì đầy, chìa 1001 thì quá',
        rest='còn lại', key='chìa', room='phòng', halves='bảng chia đôi', slow_='bảng chậm', from10='từ 10', pounds='phần của một cân',
        old='thứ tự trên bảng', new='thứ tự trên sàn', basket='giỏ {}', holds='giữ {}',
        road=[('Một cân', 'gộp mọi phần nặng'), ('Không chia đều được', 'đinh bật, hoặc chỉ có 0'), ('Nhẹ dần', 'chia đôi, bảng chậm'), ('Thứ tự tùy ý', 'những nắm hữu hạn'), ('Những cái giỏ', 'điều luật thứ ba'), ('Biết hết', 'nhờ từng phần nặng')],
        titles=['Một đường thẳng đi lên đều và vượt qua mức một cân sau 1000 chìa. Đường thứ hai nằm yên ở 0',
                'Dải giấy từ 0 đến 1 bị cắt ở 1/2, 2/3, 3/4 và 4/5. Phần còn lại màu xám',
                'Từng cặp cột cho các phòng 1 đến 9 và một cặp cho mọi phòng từ 10 trở đi. Ở đó bảng chậm có 0,1 còn bảng chia đôi gần như không có gì',
                'Hai dải giấy có cùng các mảnh của chìa 1 đến 6. Ở dải dưới các mảnh 2 và 1, 4 và 3, 6 và 5 đổi chỗ',
                'Ba cái giỏ đựng các chìa 1, 3, 5, 7, rồi 2, 6, 10, 14, rồi 4, 12, 20, 28',
                'Sáu bước: một cân, không chia đều được, nhẹ dần, thứ tự nào cũng được, những cái giỏ, biết hết']),
}


def alike(s, t, _):
    x0, y0, h, w = 90, 226, 160, 400
    s.line(x0, y0, 640, y0, INK, 2)
    s.line(x0, y0, x0, 24, INK, 2)
    s.line(x0, y0 - h, 640, y0 - h, INK, 2, '6 5')
    s.text(x0 - 12, y0 - h + 5, t['pound'], at='end', size=15)
    s.text(x0 - 12, y0 + 5, '0', at='end')
    for n in (250, 500, 750, 1000):
        x = x0 + w * n / 1000
        s.line(x, y0 - 4, x, y0 + 4, INK, 1.5)
        s.text(x, y0 + 22, n, size=15)
    s.text(620, y0 + 22, t['keys'], size=15)
    s.line(x0, y0, x0 + w * 1.2, y0 - h * 1.2, ORANGE, 3)
    s.dot(x0 + w, y0 - h, ORANGE)
    s.text(x0 + w * .5, y0 - h * .5 - 14, t['each'], ORANGE, at='end', bold=True)
    s.text(x0 + w - 10, y0 - h - 14, t['nail'], at='end', size=15)
    s.line(x0, y0 - 3, 640, y0 - 3, BLUE, 4)
    s.text(620, y0 - 16, t['none'], BLUE, at='end', bold=True)


def strip(s, t, _):
    x0, w = 30, 640
    for n in range(1, 5):
        a, b = 1 - 1 / n, 1 - 1 / (n + 1)
        s.rect(x0 + w * a, 40, w * (b - a), 54, BLUE if n % 2 else ORANGE, '#fff', 2, opacity=.5)
        s.text(x0 + w * (a + b) / 2, 72, f'1/{n * (n + 1)}', size=16 if n < 4 else 14, bold=n < 4)
        s.text(x0 + w * (a + b) / 2, 30, n, GREY, size=15)
        s.line(x0 + w * b, 94, x0 + w * b, 104, INK, 1.5)
        s.text(x0 + w * b, 122, f'{n}/{n + 1}', size=16 if n < 3 else 14)
    s.rect(x0 + w * 4 / 5, 40, w / 5, 54, SAND, GREY)
    s.text(x0 + w * 9 / 10, 72, f'{t["rest"]} 1/5', GREY, size=15)
    s.text(x0, 122, '0')
    s.text(x0 + w, 122, '1')
    s.text(x0 + 4, 30, t['key'], GREY, at='start', size=15)


def two(s, t, num):
    x0, y0, h = 80, 240, 400
    s.line(x0, y0, 670, y0, INK, 2)
    for v in (.1, .2, .3, .4, .5):
        s.line(x0, y0 - h * v, 670, y0 - h * v, PALE, 1.5)
        s.text(x0 - 10, y0 - h * v + 5, num(v), at='end', size=14)
    for n in range(1, 11):
        x = x0 + 14 + (n - 1) * 56 + (20 if n == 10 else 0)
        a, b = (float(half(n)), float(slow(n))) if n < 10 else (1 / 512, 1 / 10)
        s.rect(x, y0 - h * a, 20, h * a, BLUE, opacity=.6)
        s.rect(x + 22, y0 - h * b, 20, h * b, ORANGE, opacity=.7)
        s.text(x + 21, y0 + 22, n if n < 10 else t['from10'], size=15, bold=n == 10)
    s.text(x0 - 10, y0 + 22, t['room'], at='end', size=15)
    s.rect(360, 48, 18, 18, BLUE, opacity=.6)
    s.text(388, 63, t['halves'], at='start')
    s.rect(360, 80, 18, 18, ORANGE, opacity=.7)
    s.text(388, 95, t['slow_'], at='start')


def orders(s, t, _):
    x0, w = 40, 620
    for y, order, name in ((36, sorted(ORDER[:6]), t['old']), (122, ORDER[:6], t['new'])):
        s.text(x0, y - 10, name, at='start', bold=True, size=15)
        x = x0
        for n in order:
            p = w * float(half(n))
            s.rect(x, y, p, 46, BLUE if n % 2 else ORANGE, '#fff', 1.5, opacity=.5)
            if n < 6:
                s.text(x + p / 2, y + 29, n, size=16 if n < 5 else 14, bold=True)
            x += p
        s.rect(x, y, x0 + w - x, 46, '#fff', GREY)
        s.line(x0 + w, y - 8, x0 + w, y + 54, INK, 2)
        s.text(x0 + w, y - 12, '1', size=15)


def baskets(s, t, _):
    for k, share in ((1, '2/3'), (2, '4/15'), (3, '16/255')):
        x = 30 + (k - 1) * 205
        s.path(f'M{x} 60H{x + 176}L{x + 156} 170H{x + 20}Z', SAND, INK, 2)
        s.text(x + 88, 34, t['basket'].format(k), bold=True)
        for j, n in enumerate([n for n in range(1, 40) if basket(n) == k][:4]):
            s.dot(x + 38 + j * 33, 96 if j % 2 else 126, BLUE if k % 2 else ORANGE, 15, n)
        s.text(x + 88, 158, '. . .', GREY)
        s.text(x + 88, 196, t['holds'].format(share))
    s.text(660, 116, '. . .', GREY, size=20)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(alike, 262), (strip, 138), (two, 276), (orders, 190), (baskets, 212)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
