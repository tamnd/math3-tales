"""The pictures of T1 1.2."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PAIRS, heaps, orbit, units


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def hook(s, x, y, k, colour='#fff', r=16, size=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="1.8"/>')
    s.text(x, y + 6, k, '#fff' if colour in (BLUE, ORANGE) else INK, bold=True, size=size)


TEXT = {
    'en': dict(t1='The coat stand under two rules', by5='ticket times 5', by4='ticket times 4', one='one coat on each hook', three='three heaps, nine empty hooks', empty='empty',
               t2='A rope from hook to hook', step='steps of {} hooks', all='touches all 12 hooks', miss='touches {} hooks',
               t3='Products at twelve hooks', unit='unit', zero='zero divisor', t4='Four coats change places', before='before', after='after', times='times 5',
               t5='Pairs of inverses at twenty hooks', join='the product is 1', self='undoes itself',
               t6='The road of this tale', road=[('Times 5', 'one coat on each hook'), ('Times 4', 'heaps and empty hooks'), ('Hook 1', 'reached if gcd is 1'),
                                                 ('1 or 0 in the row', 'unit or zero divisor'), ('Counting', 'the units: φ(n)'), ('Euler', 'the same hooks again')]),
    'vi': dict(t1='Chiếc giá treo áo theo hai quy tắc', by5='số vé nhân 5', by4='số vé nhân 4', one='mỗi móc một chiếc áo', three='ba đống áo, chín móc trống', empty='trống',
               t2='Sợi dây đi từ móc này sang móc kia', step='mỗi bước {} móc', all='chạm đủ 12 móc', miss='chạm {} móc',
               t3='Các tích với mười hai móc', unit='khả nghịch', zero='ước của 0', t4='Bốn chiếc áo đổi chỗ', before='trước', after='sau', times='nhân 5',
               t5='Các cặp nghịch đảo với hai mươi móc', join='tích bằng 1', self='tự gỡ được mình',
               t6='Con đường của truyện này', road=[('Nhân 5', 'mỗi móc một chiếc áo'), ('Nhân 4', 'đống áo và móc trống'), ('Móc số 1', 'tới được nếu ƯCLN là 1'),
                                                    ('Hàng có 1 hoặc 0', 'khả nghịch, ước của 0'), ('Đếm', 'có φ(n) số khả nghịch'), ('Định lý Euler', 'vẫn những móc ấy')]),
}


def draw(lang, t, num):
    s = Sheet(700, 372)
    for cx, a, head, foot in ((180, 5, t['by5'], t['one']), (520, 4, t['by4'], t['three'])):
        s.text(cx, 24, head, bold=True)
        s.ring(cx, 188, 92, 92, GREY, 6, dash=None)
        for h, who in enumerate(heaps(a)):
            hook(s, *place(cx, 188, 92, h, 12), h, BLUE if len(who) == 1 else ORANGE if who else '#fff')
            x, y = place(cx, 188, 126, h, 12)
            at = 'middle' if len(who) < 2 or h == 0 else 'start' if h == 4 else 'end'
            if at != 'middle':
                x, y = place(cx, 188, 116, h, 12)
            s.text(x, y + 6, ', '.join(map(str, who)), size=16, at=at)
        s.text(cx, 360, foot, size=15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 290)
    for cx, a, c in ((120, 5, BLUE), (350, 4, ORANGE), (580, 3, ORANGE)):
        way = orbit(a)
        s.text(cx, 24, t['step'].format(a), bold=True)
        s.ring(cx, 146, 88, 88, GREY, 1.2, dash=None)
        s.poly([place(cx, 146, 88, k, 12) for k in way], 'none', c, 2.6)
        for k in range(12):
            hook(s, *place(cx, 146, 88, k, 12), k, c if k in way else '#fff', 13, 14)
        s.text(cx, 276, t['all'] if len(way) == 12 else t['miss'].format(len(way)), size=15)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 388)
    x0, y0, w, h = 60, 40, 39, 29
    for k in range(1, 12):
        s.text(x0 + w * k + w / 2 - 12, 28, k, bold=True, size=15)
        s.text(x0 + 10, y0 + h * k - 9, k, bold=True, size=15)
        u = k in units(12)
        s.text(x0 + w * 12 + 2, y0 + h * k - 9, t['unit'] if u else t['zero'], BLUE if u else ORANGE, at='start', size=15, bold=u)
        for j in range(1, 12):
            v = k * j % 12
            x, y = x0 + w * j - 12, y0 + h * (k - 1)
            s.rect(x, y, w - 3, h - 3, {0: ORANGE, 1: BLUE}.get(v, SAND), INK if v < 2 else None, 1.5, 3)
            s.text(x + (w - 3) / 2, y + 19, v, '#fff' if v < 2 else INK, size=15, bold=v < 2)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 230)
    xs = {1: 200, 5: 330, 7: 460, 11: 590}
    s.text(120, 52, t['before'], at='end')
    s.text(120, 186, t['after'], at='end')
    s.text(120, 119, t['times'], BLUE, at='end', bold=True)
    for k, x in xs.items():
        s.arrow(x, 66, xs[5 * k % 12], 156, BLUE, 2.4)
    for k, x in xs.items():
        hook(s, x, 46, k, '#fff', 19, 17)
        hook(s, x, 180, k, '#fff', 19, 17)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 350)
    cx, cy, r = 260, 175, 132
    s.ring(cx, cy, r, r, GREY, 1.2, dash=None)
    for a, b in PAIRS:
        if a != b:
            s.line(*place(cx, cy, r, a, 20), *place(cx, cy, r, b, 20), BLUE, 3)
    for k in range(20):
        x, y = place(cx, cy, r, k, 20)
        if k in units(20):
            hook(s, x, y, k, BLUE, 15, 15)
            if (k, k) in PAIRS:
                s.ring(x, y, 21, 21, BLUE, 2.4, dash=None)
        else:
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#fff"/>')
            s.text(x, y + 5, k, GREY, size=14)
    s.line(470, 140, 520, 140, BLUE, 3)
    s.text(534, 145, t['join'], at='start', size=15)
    hook(s, 495, 200, 9, BLUE, 15, 15)
    s.ring(495, 200, 21, 21, BLUE, 2.4, dash=None)
    s.text(534, 205, t['self'], at='start', size=15)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
