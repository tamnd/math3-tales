"""Pictures of S3 5.1: nine carts, a second cart behind each one, and the wheels that nobody has oiled.

CARTS, WHEELS and the sets of oiled wheels are the data. A wheel is (row, cart, side), and row 1 is the front row.
"""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from market import LIGHT, cart, donkey, guest, label, yard
from sheet import Sheet, both

CARTS, WHEELS, ROWS = 9, 2, 2
FRONT = {(1, n, side) for n in range(1, CARTS + 1) for side in (-1, 1)}
BEHIND = {(2, n, side) for _, n, side in FRONT}
assert len(FRONT) == CARTS * WHEELS == 18 and len(FRONT | BEHIND) == CARTS * WHEELS * ROWS == 36
PITCH, FIRST = 74, 54
HOME, BEGUN = 9, 3


def from_above(s, x, y, oiled=(False, False), shafts=True):
    """One cart from above, 62 wide and 50 long: a bed of planks and one wheel at the left and one at the right. The way ahead is up."""
    if shafts:
        s.path(f'M{x - 9} {y - 24} V{y - 54} M{x + 9} {y - 24} V{y - 54}', stroke=DARK, width=5, opacity=0, extra='stroke-linecap="round"')
    s.line(x - 27, y, x + 27, y, DARK, 6)
    for side, oil in zip((-1, 1), oiled, strict=True):
        s.rect(x + side * 26 - 6, y - 22, 12, 44, '#4a3420', '#2f2013', 2, r=5)
        s.path(f'M{x + side * 26 - 4} {y - 13} h8 M{x + side * 26 - 4} {y} h8 M{x + side * 26 - 4} {y + 13} h8', stroke=LIGHT, width=2.4, opacity=0)
        if oil:
            s.add(f'<path d="M{x + side * 26} {y - 14} q7.5 11 7.5 16 a7.500 7.500 0 0 1 -15 0 q0 -5 7.500 -16 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/>')
    s.rect(x - 16, y - 25, 32, 50, WOOD, DARK, 2.6, r=3)
    s.path(f'M{x - 5} {y - 24} v48 M{x + 6} {y - 24} v48', stroke=DARK, width=1.4, opacity=0)


def row(s, y, number, oiled=frozenset(), carts=CARTS):
    """A row of carts side by side. Of a cart behind another one the shafts are hooked to the cart in front."""
    for n in range(1, carts + 1):
        from_above(s, FIRST + PITCH * (n - 1), y, tuple((number, n, side) in oiled for side in (-1, 1)))


def sand(s):
    s.rect(0, 0, s.w, s.h, '#e6d2a5')
    for x, y in ((90, 40), (380, 22), (610, 60), (250, s.h - 24), (520, s.h - 40)):
        if y < s.h:
            s.path(f'M{x} {y} h16 m10 5 h8', stroke='#c3a970', width=2.6, opacity=0, extra='stroke-linecap="round"')


def roof(s, h=46):
    """The edge of the red roof at the bottom, on which the cat lies."""
    y = s.h - h
    s.rect(0, y, s.w, h, '#c9503f')
    for r in range(3):
        for i in range(25):
            a = 30 * i - 15 * (r % 2)
            s.path(f'M{a} {y + 15 * r} q15 16 30 0', stroke='#93331f', width=1.8, opacity=0)
    s.line(0, y, s.w, y, DARK, 3)


def beans(s, x, y, colour='#b5452f'):
    for d in (-11, 11):
        s.add(f'<ellipse cx="{x + d}" cy="{y}" rx="9" ry="14" fill="{colour}" stroke="{INK}" stroke-width="2"/><path d="M{x + d - 3} {y - 5} q-2 5 0 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>')


def can(x, y, k=1.0, turn=0):
    """An oil can with a long spout at the right; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M14 -18 L46 -44" stroke-width="7"/><path d="M14 -18 L46 -44" stroke="#9fb0b5" stroke-width="3"/>'
            '<path d="M-20 0 V-22 Q-20 -34 0 -38 Q20 -34 20 -22 V0 Z" fill="#9fb0b5"/><path d="M-20 -26 Q-40 -24 -20 -6" fill="none" stroke-width="5"/></g>')


def wagon(s, x, y, k, back=0):
    """Carts from the side, the first one at x and a second one at back. The far wheel looks out behind the near one."""
    for a in (x, back):
        if a:
            s.add(''.join(f'<circle cx="{a + 17 * k:.1f}" cy="{y - 37 * k:.1f}" r="{26 * k:.1f}" fill="none" stroke="{colour}" stroke-width="{w * k:.1f}"/>' for colour, w in ((DARK, 8), ('#8f7a5c', 5))))
            s.add(cart(a, y, k))


TEXT = {
    'en': dict(eeek='Eeek!', times2='9 × 2 = 18', times4='9 × 4 = 36', front='in front', behind='behind',
               t1='Nine carts in a row from above, each with a wheel at the left and a wheel at the right. The cat watches from the roof',
               t2='Quin and her donkey in the yard. A second cart hangs behind the first one',
               t3='The donkey pulls two carts, and Oliver stands beside the front one with his oil can. A sound comes from the wheel of the cart behind, and the cat sits there',
               t4='Two rows of nine carts from above. The wheels of the front row have yellow drops of oil, and the wheels behind have none',
               t5='The two rows again, now with all drops. 18 wheels in front, 18 wheels behind, 36 wheels together. Alice points at one pair of carts that has a frame round it',
               t6='The cat sits in front of a wheel and waits', t7='Nine pairs of beans in a row, and below them three pairs'),
    'vi': dict(eeek='Kííít!', times2='2 × 9 = 18', times4='4 × 9 = 36', front='hàng trước', behind='hàng sau',
               t1='Chín chiếc xe xếp một hàng, nhìn từ trên xuống, mỗi xe có một bánh bên trái và một bánh bên phải. Mèo ngồi trên mái nhìn xuống',
               t2='Bác Quin và con lừa trong sân. Sau chiếc xe thứ nhất có thêm một chiếc xe nữa',
               t3='Con lừa kéo hai chiếc xe, Oliver đứng cạnh xe trước, tay cầm bình dầu. Tiếng kêu phát ra từ bánh của chiếc xe sau, mèo ngồi ngay ở đó',
               t4='Hai hàng xe, mỗi hàng chín chiếc, nhìn từ trên xuống. Bánh xe hàng trước có giọt dầu vàng, bánh xe hàng sau chưa có',
               t5='Vẫn hai hàng xe ấy, bánh nào cũng có dầu. Hàng trước 18 bánh, hàng sau 18 bánh, tất cả 36 bánh. Alice chỉ vào hai chiếc xe nối nhau trong khung đỏ',
               t6='Mèo ngồi chờ trước một bánh xe', t7='Chín đôi hạt đậu xếp thành một hàng, bên dưới mới có ba đôi'),
}


def draw(lang, t, num):
    s = Sheet(700, 270)
    sand(s)
    row(s, 90, 1)
    roof(s, 62)
    s.add(kit.cat(345, 232, 1.5, '#26241f', 1))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 360)
    yard(s, 220)
    wagon(s, 385, 330, .95, 160)
    s.add(donkey(560, 330, 1), guest('quin', 278, 346, 1.25, -1, -30))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 360)
    yard(s, 220, False)
    wagon(s, 400, 318, .95, 190)
    s.add(donkey(575, 318, 1), kit.person('oliver', 312, 346, 1.35, 1, -50), can(352, 300, .8))
    s.add(f'<path d="M196 250 L198 222 M222 256 L236 232 M170 254 L158 230" fill="none" stroke="{RUST}" stroke-width="5" stroke-linecap="round"/>')
    s.text(198, 206, t['eeek'], RUST, size=38, bold=True)
    s.add(kit.cat(104, 348, 1.15, '#26241f', 1))
    s.save('03', lang, t['t3'])

    for name, oiled in (('04', FRONT), ('05', FRONT | BEHIND)):
        s = Sheet(700, 222 if name == '04' else 392)
        sand(s)
        top = 0 if name == '04' else 48
        row(s, top + 168, 2, oiled)
        row(s, top + 89, 1, oiled)
        if name == '05':
            label(s, 110, 30, t['times2'], 26)
            label(s, 110, 300, t['times2'], 26)
            s.text(300, 39, t['front'], size=24)
            s.text(110, 352, t['behind'], size=24)
            label(s, 560, 300, t['times4'], 32)
            n = 5
            x = FIRST + PITCH * (n - 1)
            s.rect(x - 37, top + 30, 74, 176, 'none', CREAM, 7.5, r=14)
            s.rect(x - 37, top + 30, 74, 176, 'none', RUST, 4, r=14)
            s.add(kit.person('alice', x - 44, 384, 1, 1, 48))
        s.save(name, lang, t['t4' if name == '04' else 't5'])

    s = Sheet(700, 300)
    yard(s, 150, False)
    wagon(s, 430, 262, 1.5)
    s.add(kit.cat(250, 276, 1.9, '#26241f', 1))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#cfe2e3')
    s.rect(9, 9, 682, 182, 'none', '#fff', 3, r=10)
    for n in range(HOME):
        beans(s, FIRST + PITCH * n, 60)
        if n < BEGUN:
            beans(s, FIRST + PITCH * n, 138)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
