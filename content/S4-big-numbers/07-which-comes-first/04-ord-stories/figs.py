"""The pictures of In One Breath: a busy tube, apples for four bowls, napkins for three colds, and a pot that asks."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import DARK, RED, ROOMS, guest, tube
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import apple, bowl, mouth, napkin, pot, visitor  # noqa: E402

RED_ONES, GREEN, BOWLS = 15, 9, 4
EACH = (RED_ONES + GREEN) // BOWLS
assert (EACH * BOWLS, divmod(GREEN, BOWLS)) == (RED_ONES + GREEN, (2, 1))
NAPKINS, COLDS, TAKEN = 50, 3, 8
assert NAPKINS - COLDS * TAKEN == 26

TEXT = {
    'en': dict(div='÷',
               busy='The lamp room at the top. Vesta calls into the brass tube. Behind the window a ship lies between rocks. Oliver stands beside her and waits.',
               start='Fifteen red apples and nine green apples on a table, and four empty bowls.',
               ask='Tibor stands at the top of the stairs and holds up his red pot. A question mark is on it in chalk. Oliver looks at it with his mouth open.',
               heard='The fifteen red apples still lie on the table. In each of the four bowls are two green apples, and one green apple lies beside them.',
               heap='The line (15 + 9) ÷ 4. Under it the fifteen red and nine green apples lie in one heap, and an arrow goes to four bowls with six apples each.',
               napkins='Fifty napkins in five rows of ten. Below them stand three visitors with red noses.',
               end='Tibor stands at the top of the stairs again and holds up his red pot. This time an exclamation mark is on it. Oliver laughs.'),
    'vi': dict(div=':',
               busy='Phòng đèn trên đỉnh tháp. Bác Vesta đang gọi vào ống đồng. Ngoài cửa sổ có con tàu nằm giữa những tảng đá. Oliver đứng cạnh bác, chờ đến lượt.',
               start='Mười lăm quả táo đỏ và chín quả táo xanh trên bàn, cùng bốn cái bát còn trống.',
               ask='Bác Tibor đứng ở đầu cầu thang, giơ cái nồi đỏ lên. Trên nồi có dấu hỏi viết bằng phấn. Oliver há miệng nhìn.',
               heard='Mười lăm quả táo đỏ vẫn nằm trên bàn. Trong mỗi bát có hai quả táo xanh, bên cạnh còn một quả táo xanh lẻ ra.',
               heap='Dòng tính (15 + 9) : 4. Phía dưới, mười lăm quả táo đỏ và chín quả táo xanh nằm chung một đống, mũi tên chỉ sang bốn cái bát, mỗi bát sáu quả.',
               napkins='Năm mươi chiếc khăn giấy xếp thành năm hàng, mỗi hàng mười chiếc. Phía dưới là ba người khách mũi đỏ.',
               end='Bác Tibor lại đứng ở đầu cầu thang, giơ cái nồi đỏ lên. Lần này trên nồi có dấu chấm than. Oliver cười.'),
}


def busy(lang, t):
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, ROOMS[1000])
    s.rect(40, 26, 300, 190, '#dff0f4', DARK, 5)
    s.rect(43, 120, 294, 93, '#9dcbd8')
    s.path('M120 142 L134 168 H232 L250 142 Z', '#8a5a3a', DARK, 2)          # the ship
    s.path('M184 142 V52 M184 58 L226 122 H184 Z M178 66 L146 122 H178 Z', '#fffdf6', DARK, 2)
    for x, y, r in ((74, 176, 24), (288, 160, 20), (262, 206, 22), (110, 210, 18)):
        s.path(f'M{x - r} {y} Q{x - r * .6} {y - r * 1.3} {x} {y - r} T{x + r} {y} Z', '#8d8f8c', DARK, 2)
    s.rect(0, 318, 700, 62, '#dcbb8c', DARK, 2)
    tube(s, [(655, 380), (655, 158), (586, 158)], 1.0)
    s.add(guest('vesta', 500, 356, 1.5, 1, 40))
    s.add(kit.person('oliver', 392, 360, 1.5, 1, 20))
    s.save('01', lang, t['busy'])


def red_ones(s, x, y, dx=46, dy=46, k=1.15):
    for i in range(RED_ONES):
        s.add(apple(x + (i % 5) * dx, y + (i // 5) * dy, k))


def fruit(lang, t):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#e9d3a8')
    red_ones(s, 56, 64, 62, 58, 1.45)
    for i in range(GREEN):
        s.add(apple(470 + (i % 3) * 70, 64 + (i // 3) * 58, 1.45, red=False))
    for i in range(BOWLS):
        s.add(bowl(98 + i * 168, 322, 1.35))
    s.save('02', lang, t['start'])


def top_of_stairs(lang, t, num, sign, mood):
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, ROOMS[1000])
    s.rect(0, 322, 700, 58, '#dcbb8c', DARK, 2)
    s.path('M150 322 V112 Q150 38 224 38 H316 Q390 38 390 112 V322 Z', '#b9a98a', DARK, 3)
    for i in range(6):                                                      # the last steps, which come up in the door
        s.rect(153, 300 - i * 17, 234, 17, ('#efe2c4', '#e2d2b0')[i % 2], DARK, 1.2)
    s.add(guest('tibor', 250, 360, 1.5, 1, 0))
    s.add(pot(312, 262, 1.25, sign))
    s.add(kit.person('oliver', 566, 362, 1.7, -1, 24 if mood else 70))
    if mood:
        s.add(mouth(566, 362, 1.7, -1, 118, mood))
    s.save(num, lang, t['ask' if mood else 'end'])


def heard(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e9d3a8')
    red_ones(s, 50, 62, 54, 54, 1.3)
    each, over = divmod(GREEN, BOWLS)
    for i in range(BOWLS):
        s.add(bowl(98 + i * 168, 306, 1.35, (False,) * each))
    for _ in range(over):
        s.add(apple(500, 116, 1.45, red=False))
    s.save('04', lang, t['heard'])


def one_heap(lang, t):
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, '#fbf3e2')
    s.text(350, 62, f'({RED_ONES} + {GREEN}) {t["div"]} {BOWLS}', size=48, bold=True)
    order = [(i * 5) % 8 > 2 for i in range(RED_ONES + GREEN)]
    assert order.count(True) == RED_ONES
    i = 0
    for row, many in enumerate((7, 6, 5, 4, 2)):                            # a heap of 24, each apple free
        for j in range(many):
            s.add(apple(148 + (j - (many - 1) / 2) * 38, 396 - row * 50, 1.1, order[i]))
            i += 1
    assert i == RED_ONES + GREEN
    s.arrow(302, 300, 372, 300, DARK, 5, head=18)
    for b in range(BOWLS):
        s.add(bowl(456 + (b % 2) * 156, 246 + (b // 2) * 160, 1.25, order[b * EACH:(b + 1) * EACH]))
    s.save('05', lang, t['heap'])


def fifty(lang, t):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, ROOMS[0])
    for i in range(NAPKINS):
        s.add(napkin(80 + (i % 10) * 60, 40 + (i // 10) * 44, 1.2))
    for i in range(COLDS):
        x, y, k = 170 + i * 180, 382, 1.75
        s.add(visitor(x, y, i + 1, k))
        s.add(f'<circle cx="{x + 6.5 * k}" cy="{y - 43.5 * k}" r="{3.1 * k}" fill="{RED}"/>')
    s.rect(0, 370, 700, 30, '#dcbb8c', DARK, 2)
    s.save('06', lang, t['napkins'])


def draw(lang, t, num):
    for picture in (busy, fruit, heard, one_heap, fifty):
        picture(lang, t)
    top_of_stairs(lang, t, '03', '?', 'oh')
    top_of_stairs(lang, t, '07', '!', '')


both(draw, TEXT)
