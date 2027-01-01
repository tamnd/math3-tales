"""The pictures of S3 6.5: eight eggs and one basket, eight bags, no egg, and no basket at all."""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD
from market import RIBBONS, basket, cloth, egg, guest, hall, market_goose, table
from sheet import Sheet, both

EGGS, BAGS, TIED = 8, 8, 14
CUPS = [6, 3, 2, 1, 0]                       # the cups at home, for six beans
assert EGGS // 1 == EGGS and EGGS // BAGS == 1 and 0 // BAGS == 0 and TIED * 0 == 0 and all(6 % c == 0 for c in CUPS if c)
STRINGS = ['#cf4a3c', '#3f78b5', '#4f8a5b', '#8161ab']


def rail(s, x, y, full=(), k=1.0, gap=106):
    """The rail of the market with its six hooks. full has the numbers 1 to 6 of the baskets that still hang there."""
    s.rect(x - 2.5 * gap * k - 54 * k, y - 7 * k, (5 * gap + 108) * k, 14 * k, WOOD, DARK, 2.2 * k, r=3)
    for i, ribbon in enumerate(RIBBONS, 1):
        a = x + (i - 3.5) * gap * k
        if i in full:
            s.add(basket(round(a, 1), round(y + 134 * k, 1), ribbon, 0, k))
        s.path(f'M{a:.1f} {y} v{9 * k:.1f} q0 {12 * k:.1f} {-9 * k:.1f} {9 * k:.1f}', stroke=INK, width=round(4 * k, 1), opacity=0, extra='stroke-linecap="round"')


def bag(x, y, k=1.0, string=None, turn=0):
    """A bag of brown paper, 56 x 74 times k; (x, y) is the middle of its base. It is open, or a string closes it."""
    o = 'stroke="#8a6238" stroke-width="2.4" stroke-linejoin="round"'
    g = f'<g transform="translate({x} {y}) rotate({turn}) scale({k})">'
    if string:
        return g + (f'<path d="M-10 -52 L-20 -76 L-10 -70 L-3 -78 L4 -70 L12 -78 L20 -72 L10 -52 Z" fill="#d9b382" {o}/><path d="M-26 0 L-29 -34 Q-22 -48 -9 -52 H9 Q22 -48 29 -34 L26 0 Z" fill="#dfbd8e" {o}/>'
                    f'<path d="M-11 -52 H11 M0 -52 q-15 -9 -17 2 q3 8 17 -2 q15 -9 17 2 q-3 8 -17 -2 M0 -52 l-7 15 M0 -52 l8 14" fill="none" stroke="{string}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return g + (f'<path d="M-28 -66 L-20 -84 H21 L28 -66 Z" fill="#6e4f2c" {o}/><path d="M-20 -84 L-15 -61 H16 L21 -84" fill="#8d6a40" stroke="none"/><path d="M-26 0 L-28 -66 l7 5 l7 -5 l7 5 l7 -5 l7 5 l7 -5 l7 5 l7 -5 L26 0 Z" fill="#dfbd8e" {o}/>'
                '<path d="M-17 -8 V-48 M17 -8 V-48" fill="none" stroke="#c29c68" stroke-width="2"/></g>')


def cup(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M19 -36 q20 0 15 14 q-4 9 -17 9" fill="none" stroke="#2f5f96" stroke-width="5"/>'
            '<path d="M-22 -44 H22 L17 0 H-17 Z" fill="#7fb0d8" stroke="#2f5f96" stroke-width="2.6" stroke-linejoin="round"/></g>')


def bean(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-13 2 C-14 -9 -4 -11 1 -7 C6 -11 15 -7 13 3 C11 11 -11 12 -13 2 Z" fill="#8a3b2c" stroke="#4d1d14" stroke-width="2"/>'
            '<path d="M-7 -3 q4 -3 7 -1" fill="none" stroke="#d99a86" stroke-width="2.4" stroke-linecap="round"/></g>')


def lying(s, x, y, k=1.0, gap=34):
    """The eight eggs on a table whose top is at y. They always lie in the same way: five in front and three behind."""
    for i in range(3):
        s.add(egg(x + (i - 1) * gap * k, y - 36 * k, k, 'plain', (-8, 6, 10)[i]))
    for i in range(5):
        s.add(egg(x + (i - 2) * gap * k, y - 15 * k, k, 'plain', (8, -10, 4, 12, -6)[i]))


TEXT = {
    'en': dict(one='One red basket hangs on the rail, the other five hooks are empty, and eight eggs lie on the table', bags='Eight open paper bags stand in a row, and eight eggs lie before them',
               none='The goose walks along eight open bags, and all of them are empty. Alice stands beside a small table with the eight eggs', hooks='Six empty hooks on the rail. Oliver holds an egg and looks up at them. Seven eggs lie on the table',
               tied='Fourteen bags are tied up with string, Alice ties, and eight eggs lie on the table', note='A note with 8 ÷ 0 = and nothing after it', note_words='8 ÷ 0 =',
               home='Six beans, and below them rows with six cups, three cups, two cups, one cup and no cup'),
    'vi': dict(one='Trên thanh treo chỉ còn một chiếc giỏ đỏ, năm cái móc kia trống, trên bàn có tám quả trứng', bags='Tám chiếc túi giấy mở miệng đứng thành hàng, trước túi có tám quả trứng',
               none='Cô ngỗng đi dọc tám chiếc túi mở miệng, túi nào cũng rỗng. Alice đứng cạnh chiếc bàn nhỏ có tám quả trứng', hooks='Sáu cái móc trống trên thanh treo. Oliver cầm một quả trứng, ngước lên nhìn. Trên bàn có bảy quả trứng',
               tied='Mười bốn chiếc túi buộc dây, Alice đang buộc, trên bàn có tám quả trứng', note='Mẩu giấy ghi 8 : 0 = và sau đó không có gì', note_words='8 : 0 =',
               home='Sáu hạt đậu, bên dưới là các hàng có sáu cốc, ba cốc, hai cốc, một cốc và không có cốc nào'),
}


def draw(lang, t, num):
    # 1: one basket is left
    s = Sheet(700, 440)
    hall(s, 330, posts=(24,), behind=False)
    rail(s, 380, 62, (1,), .95)
    table(s, 290, 424, 330, 84)
    lying(s, 290, 340, 1.1)
    s.add(guest('rufus', 480, 372, 1.15, 1, 20), kit.person('alice', 590, 392, 1.15, -1), kit.person('oliver', 656, 392, 1.15, -1))
    s.save('01', lang, t['one'])

    # 2: as many bags as eggs
    s = Sheet(700, 250)
    cloth(s)
    x = lambda i: 91 + 74 * i
    for i in range(BAGS):
        s.add(bag(x(i), 130, 1.05), egg(x(i) + (6, -8, 4, 9, -5, 7, -9, 3)[i], 190 + (i * 5) % 9, 1.05, 'plain', (i * 37) % 50 - 25))
    s.save('02', lang, t['bags'])

    # 3: the bags, and nothing to put in
    s = Sheet(700, 440)
    hall(s, 214, posts=(24,), behind=False)
    table(s, 372, 310, 530, 74)
    for i in range(BAGS):
        s.add(bag(150 + 63 * i, 238, 1))
    s.add(market_goose(64, 314, 1.5, 1))
    table(s, 560, 426, 200, 62)   # the eggs are not gone: they only pretend
    lying(s, 560, 364, .95)
    s.add(kit.person('alice', 410, 428, 1.25, 1))
    s.save('03', lang, t['none'])

    # 4: no basket at all
    s = Sheet(700, 440)
    hall(s, 330, posts=(24,), behind=False)
    rail(s, 380, 62, (), .95)
    table(s, 200, 424, 290, 84)
    for i in range(3):
        s.add(egg(200 + (i - 1) * 37, 300, 1.1, 'plain', (-8, 6, 10)[i]))
    for i in range(4):
        s.add(egg(182 + (i - 1) * 37, 323, 1.1, 'plain', (8, -10, 4, 12)[i]))
    s.add(kit.person('oliver', 440, 400, 1.55, 1, 52), egg(493, 237, 1.1, 'plain', 8), kit.person('alice', 600, 404, 1.4, -1))
    s.save('04', lang, t['hooks'])

    # 5: fourteen bags with nothing in them
    s = Sheet(700, 470)
    hall(s, 200, posts=(24,), behind=False)
    table(s, 190, 414, 300, 84)
    lying(s, 190, 330, 1.1)
    s.add(kit.person('alice', 400, 402, 1.5, 1, -6), market_goose(70, 222, 1.1, 1))
    for i in range(5):
        s.add(bag(250 + 84 * i, 214, .96, STRINGS[i % 4], (i % 3) * 2 - 2))
    for i in range(9):
        s.add(bag(506 + 70 * (i % 3) + (8 if i // 3 == 1 else 0), 298 + 78 * (i // 3), .96, STRINGS[(i + 1) % 4], (i % 4) * 2 - 3))
    s.save('05', lang, t['tied'])

    # 6: the note that stays as it is
    s = Sheet(700, 220)
    cloth(s)
    s.add(f'<g transform="rotate(-2 350 110)"><rect x="150" y="34" width="400" height="152" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4"/>'
          f'<text x="186" y="142" font-size="84" font-weight="600" fill="{INK}">{t["note_words"]}</text></g>')
    s.save('06', lang, t['note'])

    # 7: at home
    s = Sheet(700, 470)
    cloth(s)
    for i in range(6):
        s.add(bean(190 + 62 * i, 62 + (0, 7, -5, 6, -3, 5)[i], 1.2, (-20, 40, 10, -50, 25, -5)[i]))
    for r, n in enumerate(CUPS):
        for i in range(n):
            s.add(cup(190 + 64 * i, 158 + 70 * r, 1))
    s.add(f'<rect x="156" y="394" width="398" height="52" rx="10" fill="none" stroke="{RUST}" stroke-width="3" stroke-dasharray="9 8"/>')
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
