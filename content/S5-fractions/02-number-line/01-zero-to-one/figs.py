"""The pictures of S5 2.1: one note, two candles, and half a cake that decides where the number one half lives."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from pathlib import Path

import kit
from cakes import CREAM, DARK, FULL, INK, NAILS, TRAY, cake, cloth, counter, fraction, guest, point, shop, string, strip
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import BLUE, YELLOW, candle, peg  # noqa: E402

HALF, MIDDLE = Fraction(1, 2), Fraction(NAILS, 2)
assert HALF * TRAY == 30 and MIDDLE * TRAY == 150 and 2 < MIDDLE < 3 and 0 < HALF < 1
ROSE = '#e7a0ae'

TEXT = {
    'en': dict(note='A note in large letters, signed by Berta: Put the candle at 1/2; beside it two candles lie on the cloth', put='Put the candle at', sign='Berta',
               two='The whole counter with the nails 0 to 5: Alice stands at a yellow candle between nail 0 and nail 1, Oliver at a blue candle in the middle of the counter',
               half='Berta holds half a long cake over the counter, and its left end is over nail 0', end='The half cake lies on the counter from nail 0, and its right end is at the yellow candle',
               plates='The first two cakes of the counter are marked in thirds, and Oliver holds two plates', blow='Alice, Oliver, Anton and Berta lean over the counter and blow at two candles',
               home='A string with four knots, 0, 1, 2 and 3, a folded strip of paper as long as one step, and three clothes pegs with the cards 1/2, 1/3 and 1/4'),
    'vi': dict(note='Mẩu giấy viết chữ to, ký tên bác Berta: Đặt nến ở 1/2; bên cạnh là hai cây nến', put='Đặt nến ở', sign='Berta',
               two='Cả chiếc quầy với các đinh từ 0 đến 5: Alice đứng cạnh cây nến vàng giữa đinh 0 và đinh 1, Oliver đứng cạnh cây nến xanh ở chính giữa quầy',
               half='Bác Berta cầm nửa chiếc bánh dài phía trên quầy, đầu bên trái của bánh ở ngay trên đinh 0', end='Nửa chiếc bánh nằm trên quầy, bắt đầu từ đinh 0, đầu bên phải ở đúng chỗ cây nến vàng',
               plates='Hai đoạn đầu của quầy có vạch chia ba, Oliver cầm hai chiếc đĩa', blow='Alice, Oliver, bác Anton và bác Berta cúi xuống quầy thổi hai cây nến',
               home='Sợi dây có bốn nút 0, 1, 2, 3, dải giấy gấp dài bằng một bước, và ba chiếc kẹp phơi đồ với ba tấm thẻ 1/2, 1/3, 1/4'),
}


def dish(x, y, r=24):
    return f'<ellipse cx="{x:.1f}" cy="{y}" rx="{r}" ry="{r * .3:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.2"/><ellipse cx="{x:.1f}" cy="{y}" rx="{r * .6:.1f}" ry="{r * .15:.1f}" fill="none" stroke="#7fa8c9" stroke-width="2"/>'


def draw(lang, t, num):
    # 1: the note
    s = Sheet(700, 300)
    cloth(s)
    s.rect(60, 44, 410, 206, CREAM, DARK, 2.4, r=4)
    s.text(232, 148, t['put'], size=32, bold=True)
    s.add(fraction(412, 138, (1, 2), 42))
    s.text(390, 232, t['sign'], size=24)
    s.add(f'<g transform="rotate(64 560 110)">{candle(560, 140, YELLOW, 1.5)}</g>', f'<g transform="rotate(64 560 200)">{candle(560, 222, BLUE, 1.5)}</g>')
    s.save('01', lang, t['note'])

    # 2: the whole counter
    s = Sheet(700, 430)
    shop(s, 380)
    s.add(kit.person('alice', 168, 346, 1.35, -1, -14), kit.person('oliver', 428, 346, 1.35, -1, -14))
    at = counter(s, 40, 280, 124)
    s.add(candle(at(HALF), 280, YELLOW, 1.2), candle(at(MIDDLE), 280, BLUE, 1.2))
    s.save('02', lang, t['two'])

    # 3: half a cake in the air
    s = Sheet(700, 430)
    shop(s, 380)
    s.add(guest('berta', 176, 350, 1.4, -1, 32))
    at = counter(s, 40, 280, 124)
    s.add(candle(at(HALF), 280, YELLOW, 1.2), candle(at(MIDDLE), 280, BLUE, 1.2))
    cake(s, at(0), 196, 124, 2, here=1, k=.62, gone='none', tray=False)
    s.path(f'M{at(0)} 204 V264', stroke=INK, width=3, opacity=0, extra='stroke-dasharray="3 8" stroke-linecap="round"')
    s.save('03', lang, t['half'])

    # 4: it ends at the candle
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#f8ead0')
    at = counter(s, 50, 200, 300, last=2, front=100, size=28)
    cake(s, at(0), 200, 300, 2, here=1, k=1.5, tray=True)
    s.add(candle(at(HALF), 110, YELLOW, 1.15))
    point(s, at(HALF), 114, 226)
    s.rect(at(HALF) - 27, 228, 54, 66, CREAM, DARK, 2, r=5)
    s.add(fraction(at(HALF), 259, (1, 2), 25))
    s.save('04', lang, t['end'])

    # 5: two plates
    s = Sheet(700, 420)
    shop(s, 380)
    s.add(kit.person('oliver', 470, 352, 1.45, -1, 4))
    at = counter(s, 50, 270, 250, last=2, steps=3, front=90, size=27)
    for i in (1, 2, 4, 5):
        s.line(at(Fraction(i, 3)), 271, at(Fraction(i, 3)), 294, DARK, 4)
    s.add(candle(at(HALF), 270, YELLOW, 1.1), dish(402, 190, 34), dish(402, 178, 34))
    s.save('05', lang, t['plates'])

    # 6: all blow
    s = Sheet(700, 430)
    shop(s, 380)
    at = lambda v: 40 + 124 * float(v)                                              # noqa: E731
    s.add(kit.person('alice', 150, 346, 1.35, -1, -40), guest('berta', 222, 356, 1.3, -1, -50), kit.person('oliver', 404, 346, 1.35, -1, -40), guest('anton', 500, 356, 1.3, -1, -50))
    counter(s, 40, 280, 124)
    s.add(candle(at(HALF), 280, YELLOW, 1.2), candle(at(MIDDLE), 280, BLUE, 1.2))
    for x, y in ((118, 219), (368, 205)):
        s.path(f'M{x} {y} q-7 -7 -14 0 M{x} {y + 9} q-9 -7 -18 0', stroke='#6d8f9c', width=3, opacity=0, extra='stroke-linecap="round"')
    s.save('06', lang, t['blow'])

    # 7: at home
    s = Sheet(700, 360)
    cloth(s, '#dfe8d2')
    at = lambda v: 50 + 200 * float(v)                                              # noqa: E731
    string(s, at(0), at(3), 90)
    for n in range(4):
        s.add(f'<circle cx="{at(n)}" cy="90" r="9" fill="#8a2f12" stroke="{INK}" stroke-width="2"/>')
        s.text(at(n), 62, str(n), size=28, bold=True)
    strip(s, 50, 130, 200, 2, h=46)
    for i, n in enumerate((2, 3, 4)):
        x = 330 + 130 * i
        s.add(peg(x, 190, ('#c9503f', '#4f86c0', '#4d7c5a')[i], 1.5))
        s.rect(x - 32, 248, 64, 78, '#fffdf4', DARK, 2, r=5)
        s.add(fraction(x, 285, (1, n), 28))
    s.save('07', lang, t['home'])


both(draw, TEXT)
