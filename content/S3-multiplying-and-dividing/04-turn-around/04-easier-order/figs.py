"""The pictures of S3 4.4: eight customers with two eggs each, and the tray that Alice turns in her head.

Two eggs for each of eight customers: a tray with 8 rows of 2. After a quarter turn: 2 rows of 8. Picture 8 stands between 5 and 6 in the tale.
"""
# ruff: noqa: E501
import sys
from math import cos, radians, sin
from pathlib import Path

import kit
from market import INK, RUST, basket, cloth, egg, guest, hall, label, tray
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from turning import beans, customer, mouth  # noqa: E402

PEOPLE, EACH = 8, 2
STEPS = [EACH * n for n in range(1, 6)]                                            # Oliver is at the fifth customer when the bell is silent
CUPS = 9
assert STEPS == [2, 4, 6, 8, 10] and PEOPLE * EACH == EACH * PEOPLE == 16 and 2 * 8 + 6 * 0 == 16 and CUPS * 2 == 18
RIBBONS = ('red', 'blue', 'yellow', 'green', 'purple', 'pink', 'red', 'blue')

TEXT = {
    'en': dict(wish='Eight customers stand in a row in the market hall, and each of them thinks of two eggs; Mina rings her hand bell and Oliver is ready', stop='Oliver stands under the fifth of the eight customers; five labels have the numbers 2, 4, 6, 8 and 10, and three are empty; Alice watches him',
               think='Alice thinks of a narrow tray with eight rows of two eggs, and an arrow shows that the tray begins to turn', two='The same tray after a quarter turn, with two rows of eight eggs; the eight customers stand above its columns',
               wrong='Two customers have a basket with eight eggs each, and the baskets of the other six are empty; these six are not glad, and all of them look at Oliver', nothing='The last customer holds her basket upside down by its handle and looks up into it; it is empty, and the black cat looks up too', right='Each of the eight customers has a basket with two eggs', home='Nine cups on a table cloth, and in each of them two beans'),
    'vi': dict(wish='Tám người khách đứng thành hàng trong chợ, ai cũng nghĩ đến hai quả trứng; bà Mina rung chuông, Oliver đứng sẵn', stop='Oliver đứng dưới người khách thứ năm trong tám người; năm tấm nhãn ghi 2, 4, 6, 8 và 10, ba tấm còn trống; Alice đứng nhìn',
               think='Alice nghĩ đến một chiếc khay hẹp có tám hàng, mỗi hàng hai quả trứng, mũi tên cho thấy khay bắt đầu xoay', two='Vẫn chiếc khay ấy sau khi xoay một phần tư vòng, có hai hàng, mỗi hàng tám quả; tám người khách đứng phía trên các cột',
               wrong='Hai người khách có giỏ đựng tám quả trứng, giỏ của sáu người kia trống không; sáu người ấy mặt buồn thiu, tất cả nhìn Oliver', nothing='Người khách cuối hàng cầm quai giơ ngược chiếc giỏ lên và ngó vào trong; giỏ trống không, mèo đen cũng ngước nhìn', right='Tám người khách, giỏ của ai cũng có hai quả trứng', home='Chín chiếc cốc trên khăn trải bàn, trong mỗi cốc có hai hạt đậu'),
}


def cloud(s, x, y, w, h, to):
    """A thought: a cloud with its middle at (x, y), and small bubbles that lead to the head at `to`."""
    s.add(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{min(w, h) * .42:.0f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    a, b = (x + (to[0] - x) * .3, y + h / 2), to
    for t, r in ((.35, 7), (.7, 4.5)):
        s.add(f'<circle cx="{a[0] + (b[0] - a[0]) * t:.1f}" cy="{a[1] + (b[1] - a[1]) * t:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')


def cup(s, x, y):
    """A cup into which one looks from above and in front; (x, y) is the middle of its opening."""
    s.add(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.2"><path d="M44 12 C74 4 72 48 38 46" fill="none" stroke-width="12"/><path d="M44 12 C74 4 72 48 38 46" fill="none" stroke="#9cc3cf" stroke-width="7.5"/><path d="M-50 0 L-40 60 Q0 78 40 60 L50 0 Z" fill="#9cc3cf"/><ellipse rx="50" ry="24" fill="#e9f3f4"/><ellipse rx="43" ry="19" fill="#c9dfe3" stroke-width="1.4"/></g>')


def draw(lang, t, num):
    at = lambda i: 180 + i * 67
    # 1: what they want
    s = Sheet(700, 400)
    hall(s, 290, posts=())
    for i in range(PEOPLE):
        x = at(i)
        s.add(customer(x, 380, i + 1, 1.05, -1, -62))
        cloud(s, x - 4, 178, 60, 48, (x - 4, 236))
        s.add(egg(x - 17, 179, .8), egg(x + 9, 179, .8))
    s.add(guest('mina', 54, 384, 1.35, 1, 60, True), kit.person('oliver', 116, 388, 1.2, 1, -62))
    s.save('01', lang, t['wish'])

    # 2: five steps, and the bell is silent
    s = Sheet(700, 450)
    hall(s, 196, posts=())
    at = lambda i: 62 + i * 82
    for i in range(PEOPLE):
        s.add(customer(at(i), 226, i + 1, 1.1, 1, -62))
        label(s, at(i), 250, STEPS[i] if i < len(STEPS) else '', 24, 62, string=False)
    s.add(kit.person('oliver', at(4), 438, 1.1, 1, 20), kit.person('alice', 150, 438, 1.15, 1, -62), guest('mina', 640, 438, 1.15, -1, -62, True))
    s.save('02', lang, t['stop'])

    # 3: the tray in Alice's head
    s = Sheet(700, 430)
    cloth(s, '#e3e0ee')
    s.add(kit.person('alice', 120, 408, 1.7, 1, -62))
    s.add(f'<rect x="250" y="26" width="410" height="376" rx="90" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="222" cy="176" r="11" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="188" cy="190" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    tray(s, 430, 214, PEOPLE, EACH, .9, True, 0)
    s.path('M510 72 Q596 110 596 208', stroke=RUST, width=7, extra='stroke-linecap="round"')
    s.poly([(596, 236), (580, 204), (612, 204)], fill=RUST)
    s.save('03', lang, t['think'])

    # 4: two rows of eight
    s = Sheet(700, 400)
    cloth(s, '#e3e0ee')
    k = 1.55
    place = tray(s, 350, 282, PEOPLE, EACH, k, True, 1)
    for i in range(PEOPLE):
        x, _ = place(i + 1, 1)
        s.add(customer(x, 186, i + 1, 1.0, 1, -62))
    s.save('04', lang, t['two'])

    # 5 and 6: the baskets
    for number, eggs, words in (('05', (8, 8, 0, 0, 0, 0, 0, 0), 'wrong'), ('06', (2,) * 8, 'right')):
        s = Sheet(700, 470)
        hall(s, 205, posts=())
        at = lambda i: 62 + i * 82
        for i in range(PEOPLE):
            sad = ('sad', 'oh')[i % 2] if number == '05' and eggs[i] == 0 else None
            s.add(customer(at(i), 232, i + 1, 1.15, 1 if number == '05' and i < 4 else -1 if number == '05' else 1, -62, sad))
        for i in range(PEOPLE):
            s.add(basket(at(i), 318, RIBBONS[i], eggs[i], .76))
        if number == '05':
            s.add(kit.person('oliver', 340, 464, 1.02, 1, 20), mouth(340, 464, 1.02, 1, 118, 'oh'), kit.cat(470, 460, .9, '#26241f'))
        else:
            s.add(kit.person('oliver', 340, 464, 1.02, 1, -62), guest('mina', 440, 464, 1.02, -1, -62, True))
        s.save(number, lang, t[words])

    # 8: the basket upside down. The hand holds the top of the handle, and the opening looks at her
    s = Sheet(700, 430)
    hall(s, 290, posts=())
    x, y, k, arm = 230, 410, 2.05, radians(38)
    s.add(customer(x, y, 8, k, 1, 38, 'oh'), customer(70, 400, 7, 1.7, 1, -62, 'oh'))
    hx, hy = x + k * (7 + 42 * cos(arm)), y + k * (-130 + 42 - 42 * sin(arm))      # her hand, as kit.person puts it
    b, turn = 1.25, radians(222)
    s.add(f'<g transform="translate({hx - 113 * b * sin(turn):.1f} {hy + 113 * b * cos(turn):.1f}) rotate(222)">{basket(0, 0, RIBBONS[7], 0, b)}</g><circle cx="{hx:.1f}" cy="{hy:.1f}" r="10" fill="{kit.SKIN}"/>')
    s.add(kit.cat(560, 408, 1.5, '#26241f', -1))
    s.save('08', lang, t['nothing'])

    # 7: at home
    s = Sheet(700, 400)
    cloth(s, '#cfe2e3')
    for i in range(CUPS):
        x, y = 102 + (i % 5) * 122 + (61 if i >= 5 else 0), 96 if i < 5 else 256
        cup(s, x, y)
        beans(s, [(x - 17, y + 2), (x + 17, y + 2)], .82)
    s.save('07', lang, t['home'])


both(draw, TEXT)
