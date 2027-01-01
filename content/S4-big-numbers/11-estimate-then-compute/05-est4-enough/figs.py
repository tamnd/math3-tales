"""The pictures of S4 11.5: the lighthouse with eleven places for a lantern, the coins on the counter, and the tea at the top. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import GOLD, RUST, WOOD
from lighthouse import RED, guest, lantern, room, tower
from sheet import INK, Sheet, both
from sums import PLACES, PRICE, PURSE, SHOP, down, up

sys.path.append(str(Path(__file__).parents[1]))
from office import cat, coin, desk, eleanor, sheet, small_lantern

TEXT = {
    'en': dict(sum='{n} × {p} = {r}', each='coins each', rest='left', titles=(
        'The lighthouse in the dusk with eleven empty places on the stairs, and Vesta at a tea table at the top', "Lanterns on Clara's shelf for 43 coins each, and a slip with 480", 'Coins in twelve rows of 43; in the last row 16 are missing', 'Ten rows of 50 coins, 43 and 7 in each row', 'Eleven lanterns, and 27 coins that are left', 'The lighthouse with eleven shining lanterns', 'Many people drink tea at the top of the lighthouse', 'A loaf for 28, a cheese for 33 and apples for 24, and ten coins worth ten each')),
    'vi': dict(sum='{p} × {n} = {r}', each='đồng một chiếc', rest='còn lại', titles=(
        'Ngọn hải đăng lúc nhá nhem có mười một chỗ trống trên cầu thang, trên đỉnh có bà Vesta bên bàn trà', 'Đèn lồng trên kệ của bà Clara giá 43 đồng một chiếc, và mẩu giấy ghi 480', 'Đồng xu xếp thành mười hai hàng, mỗi hàng 43; hàng cuối thiếu 16 đồng', 'Mười hàng, mỗi hàng 50 đồng xu, gồm 43 đồng và 7 đồng', 'Mười một chiếc đèn lồng và 27 đồng còn lại', 'Ngọn hải đăng với mười một chiếc đèn lồng sáng', 'Nhiều người uống trà trên đỉnh hải đăng', 'Bánh mì giá 28, phô mai giá 33, táo giá 24 và mười tờ 10')),
}
DUSK = '#b9c4d3'


def pot(x, y, k=1.0):
    """A round teapot with steam, about 60 x 46 times k. (x, y) is the middle of its base."""
    g = f'<path d="M20 -22 Q34 -24 36 -38 M-20 -28 Q-38 -32 -34 -16 Q-30 -6 -18 -10" fill="none" stroke="{INK}" stroke-width="7"/><path d="M20 -22 Q34 -24 36 -38 M-20 -28 Q-38 -32 -34 -16 Q-30 -6 -18 -10" fill="none" stroke="{RUST}" stroke-width="3.6"/>'
    g += f'<ellipse cy="-20" rx="24" ry="20" fill="{RUST}" stroke="{INK}" stroke-width="2"/><ellipse cy="-38" rx="11" ry="4" fill="{RED}" stroke="{INK}" stroke-width="2"/><circle cy="-44" r="3.4" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
    g += '<path d="M38 -46 q-7 -8 0 -16 t0 -16" fill="none" stroke="#fff" stroke-width="3.4"/>'
    return f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round">{g}</g>'


def cup(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M10 -12 h5 q4 5 -6 8" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-11 -16 H11 Q11 0 4 0 H-4 Q-11 0 -11 -16 Z" fill="#fffdf7" stroke="{INK}" stroke-width="2"/></g>'


def house(s, lit):
    """The lighthouse with the eleven places. lit: lanterns hang there."""
    s.rect(0, 0, 700, 640, DUSK)
    s.rect(0, 612, 700, 28, '#8d93a0')
    at = tower(s, 190, 620, 470, on=lit, size=20)
    places = [at(n) for n in range(0, 1001, 100)]
    assert len(places) == PLACES
    for x, y in places:
        if lit:
            s.add(small_lantern(x + 13, y - 1, .56))
        else:
            s.add(f'<circle cx="{x + 13}" cy="{y - 17}" r="13" fill="#fffdf7" stroke="{RUST}" stroke-width="3" stroke-dasharray="5 4"/>')


def draw(lang, t, num):
    title = iter(t['titles'])
    eq = lambda n, p: t['sum'].format(n=n, p=p, r=n * p)          # noqa: E731

    s = Sheet(700, 640)
    house(s, False)
    s.poly([(240, 116), (308, 60), (308, 330)], fill='#fff', opacity=.45)
    s.rect(306, 50, 380, 290, '#fff3d6', INK, 2.6, r=8)
    desk(s, 316, 250, 256, 74)
    s.add(pot(354, 250, 1.0), *[cup(408 + 27 * i, 250, .85) for i in range(6)], guest('vesta', 640, 326, 1.4, -1))
    s.save('01', lang, next(title))

    s = Sheet(700, 400)
    room(s, 700, 290, None)
    s.rect(30, 190, 400, 12, WOOD, INK, 2)
    s.rect(30, 90, 400, 12, WOOD, INK, 2)
    for i in range(12):
        s.add(small_lantern(62 + 67 * (i % 6), 90 + 100 * (i // 6), .95, False))
    sheet(s, 130, 220, 200, 74, '#fff8df')
    s.add(coin(166, 257, 15))
    s.text(204, 269, PRICE, size=36, bold=True, at='start')
    sheet(s, 440, 26, 240, 78, turn=2)
    s.text(560, 76, eq(12, down(PRICE)), size=29, bold=True)
    s.add(guest('clara', 470, 384, 1.45, 1), kit.person('oliver', 606, 384, 1.5, -1, 70))
    s.save('02', lang, next(title))

    a, x0, y0 = 15.4, 24, 30
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#e6d3b3')
    for i in range(12 * PRICE):
        r, c = divmod(i, PRICE)
        x, y = x0 + a * c + (12 if c >= 40 else 0), y0 + 27 * r
        s.add(coin(x, y, 7) if i < PURSE else f'<circle cx="{x:.1f}" cy="{y}" r="6.4" fill="#fff" stroke="{RUST}" stroke-width="2"/>')
    s.save('03', lang, next(title))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e6d3b3')
    a = 12.6
    for r in range(10):
        y = 32 + 30 * r
        for c in range(up(PRICE)):
            x = 22 + a * c + (28 if c >= PRICE else 0)
            s.add(coin(x, y, 5.8) if c < PRICE else f'<circle cx="{x:.1f}" cy="{y}" r="5.8" fill="#f7efc8" stroke="#8a6238" stroke-width="1.6"/>')
    s.save('04', lang, next(title))

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#ece6dc')
    for i in range(PLACES):
        s.add(small_lantern(40 + 62 * i, 120, 1.25, False))
    s.rect(0, 120, 700, 12, WOOD, INK, 2)
    left = PURSE - PLACES * PRICE
    for i in range(left):
        s.add(coin(238 + 25 * (i % 10), 184 + 32 * (i // 10), 11))
    s.save('05', lang, next(title))

    s = Sheet(700, 640)
    house(s, True)
    s.add(guest('clara', 380, 628, 1.15, -1), kit.person('abel', 466, 628, 1.15, -1), eleanor(552, 628, 1.15, -1), cat(636, 628, 1.05, -1))
    s.save('06', lang, next(title))

    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#26365e')
    for i in range(30):
        s.dot((i * 137 + 40) % 700, (i * 53 + 14) % 200, '#fdf3d0', 1.6 + (i % 3) * .6)
    s.add(lantern(350, 300, 2.1, True, 190))
    s.rect(0, 300, 700, 120, '#9a8d7c', INK, 2.4)
    for who, x, look, high, top, reach in (('clara', 34, 1, 124, 7, 42), ('abel', 128, 1, 146, 7, 42), ('vesta', 234, 1, 124, 16, 42), ('oliver', 472, -1, 118, 7, 34), ('alice', 560, -1, 104, 7, 34), ('eleanor', 662, -1, 146, 5, 42)):
        s.add((guest if who in ('clara', 'vesta', 'eleanor') else kit.person)(who, x, 372, 1.15, look, 0), cup(x + look * 1.15 * (top + reach), 372 + 1.15 * (42 - high) - 2, .95))
    desk(s, 304, 326, 110, 70)
    s.add(pot(358, 326, 1.05), cat(600, 410, 1.0, -1))
    s.save('07', lang, next(title))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe2e3')
    things = (
        f'<path d="M-52 0 Q-66 -44 -30 -46 H30 Q66 -44 52 0 Z" fill="#d79a52" stroke="{INK}" stroke-width="2.4"/><path d="M-24 -40 l10 18 M0 -40 l10 18 M24 -40 l10 18" stroke="#8a5a2b" stroke-width="4" fill="none"/>',
        f'<path d="M-56 0 V-22 L44 -50 Q58 -36 56 0 Z" fill="#f2cb57" stroke="{INK}" stroke-width="2.4"/><circle cx="-20" cy="-13" r="6" fill="#d9a63a"/><circle cx="16" cy="-24" r="8" fill="#d9a63a"/><circle cx="36" cy="-9" r="5" fill="#d9a63a"/>',
        ''.join(f'<circle cx="{x}" cy="{y}" r="18" fill="{RED}" stroke="{INK}" stroke-width="2.4"/><path d="M{x} {y - 16} q2 -8 8 -10" fill="none" stroke="{INK}" stroke-width="3"/>' for x, y in ((-36, -18), (0, -18), (36, -18))))
    for i, (g, p) in enumerate(zip(things, SHOP, strict=True)):
        x = 122 + 228 * i
        sheet(s, x - 100, 18, 200, 170)
        s.add(f'<g transform="translate({x} 92)">{g}</g>')
        s.text(x, 162, p, size=48, bold=True)
    for i in range(10):
        x = 50 + 66.5 * i
        if lang == 'en':
            s.add(coin(x, 258, 28))
        else:
            s.rect(x - 30, 236, 60, 44, '#f3dfa0', '#8a6238', 1.8, r=3)
        s.text(x, 267, 10, size=26, bold=True)
    s.save('08', lang, next(title))


both(draw, TEXT)
