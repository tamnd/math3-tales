"""The pictures of S3 6.2: a note with the sign of division, and a professor who does just what the note says.

The sign is in TEXT, because English writes ÷ and Vietnamese writes a colon.
"""
import kit
from landing import CREAM, DARK, INK, RUST, bucket
from market import RIBBONS, STRAW, basket, cloth, egg, hall, hooks, market_goose, table
from sheet import Sheet, both

EGGS, BASKETS = 18, 6
EACH = EGGS // BASKETS
OTHERS = ['pot', 'pot', 'pot', 'pot', 'bucket', 'bucket', 'bucket', 'boot', 'boot', 'mug', 'mug', 'hat']

assert EACH * BASKETS == EGGS and EACH == 3
assert BASKETS + len(OTHERS) == EGGS and len(OTHERS) == 12 and EGGS - BASKETS == 12   # eighteen things, and twelve eggs stay in the straw
assert OTHERS.count('pot') == 4 and OTHERS.count('bucket') == 3 and OTHERS.count('boot') == OTHERS.count('mug') == 2

PLUM = '#55477a'


def straw(s, x, y, w, h):
    """A heap of straw from above, with its middle at (x, y)."""
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="{STRAW}" stroke="#8d6f26" stroke-width="2.4"/>')
    for i in range(70):
        a, b = ((i * 37) % 100 / 50 - 1) * .8, ((i * 61) % 100 / 50 - 1) * .8
        if a * a + b * b < .8:
            p, q, t = x + a * w / 2, y + b * h / 2, (i * 53) % 90 - 45
            s.add(f'<path d="M-14 0 H14" transform="translate({p:.1f} {q:.1f}) rotate({t})" stroke="{"#c29a3a" if i % 2 else "#f2dc94"}" stroke-width="2.6" stroke-linecap="round"/>')


def heap(s, x, y, n, k=.9, step=42):
    """n eggs in the straw, in rows that are not under each other, so that a child can count them and sees no groups."""
    rows = {18: (5, 4, 5, 4), 12: (4, 4, 4)}[n]
    assert sum(rows) == n
    for j, m in enumerate(rows):
        for i in range(m):
            s.add(egg(x + (i - (m - 1) / 2) * step + (10 if n == 12 and j % 2 else 0), y + (j - (len(rows) - 1) / 2) * step * .92, k, 'plain', (17 * i + 31 * j) % 50 - 25))


def thing(kind, x, y):
    """One of the other things that can hold an egg, about 56 wide; it stands at (x, y) and its opening is above."""
    o = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'
    if kind == 'pot':
        return f'<path d="M{x - 22} {y - 40} L{x - 15} {y} H{x + 15} L{x + 22} {y - 40} Z" fill="#c8683f" {o}/><ellipse cx="{x}" cy="{y - 44}" rx="27" ry="11" fill="#d98157" {o}/><ellipse cx="{x}" cy="{y - 45}" rx="20" ry="7" fill="#4d2415"/>'
    if kind == 'mug':
        return f'<path d="M{x + 18} {y - 36} q20 -2 18 14 q-2 14 -19 12" fill="none" stroke="{INK}" stroke-width="8"/><path d="M{x + 18} {y - 36} q20 -2 18 14 q-2 14 -19 12" fill="none" stroke="#f6f1e4" stroke-width="4"/><path d="M{x - 21} {y - 44} V{y - 6} Q{x} {y + 4} {x + 21} {y - 6} V{y - 44} Z" fill="#f6f1e4" {o}/><path d="M{x - 21} {y - 26} Q{x} {y - 16} {x + 21} {y - 26}" fill="none" stroke="#2f6fb3" stroke-width="5"/><ellipse cx="{x}" cy="{y - 44}" rx="21" ry="8.5" fill="#f6f1e4" {o}/><ellipse cx="{x}" cy="{y - 43.5}" rx="16.5" ry="5.5" fill="#4b443a"/>'
    if kind == 'boot':
        return f'<path d="M{x - 24} {y - 62} V{y - 2} H{x + 30} Q{x + 32} {y - 24} {x + 8} {y - 28} V{y - 62} Z" fill="#5c7a4a" {o}/><path d="M{x - 26} {y - 2} H{x + 32}" stroke="#2f3f26" stroke-width="7"/><ellipse cx="{x - 8}" cy="{y - 62}" rx="16" ry="7" fill="#26331e" {o}/>'
    if kind == 'hat':   # it stands on its crown, and one could lay an egg in it
        return f'<path d="M{x - 19} {y - 36} L{x - 16} {y - 2} H{x + 16} L{x + 19} {y - 36} Z" fill="{PLUM}" {o}/><path d="M{x - 18.5} {y - 27} H{x + 18.5}" stroke="{CREAM}" stroke-width="6"/><ellipse cx="{x}" cy="{y - 37}" rx="33" ry="11" fill="{PLUM}" {o}/><ellipse cx="{x}" cy="{y - 38}" rx="18" ry="6.5" fill="#2a2240"/>'
    return bucket(x, y, .95) + f'<ellipse cx="{x}" cy="{y - 54}" rx="23" ry="6.6" fill="#36444b"/>'   # empty, and one looks down into the dark


def paper(s, x, y, w, words, size=84, turn=-2):
    """The note: a sheet out of a book with a torn upper edge. (x, y) is its middle."""
    h = size * 1.9
    top = ' '.join(f'L{-w / 2 + w * i / 14:.1f} {-h / 2 + (6 if i % 2 else 0) + (i * 5) % 4}' for i in range(15))
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><path d="M{-w / 2} {h / 2} {top} L{w / 2} {h / 2} Z" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"/>'
          f'<text x="0" y="{size * .36:.1f}" text-anchor="middle" font-size="{size}" font-weight="600" fill="{INK}">{words}</text></g>')


def hat_on(x, y, s, look):
    """The same hat on the head of Professor Abel, who stands at (x, y)."""
    return (f'<g transform="translate({x} {y - 141 * s}) scale({s * look} {s}) rotate(-5)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-16 2 L-14 -27 Q0 -33 14 -27 L16 2 Z" fill="{PLUM}"/>'
            f'<path d="M-15 -6 H15" stroke="{CREAM}" stroke-width="5"/><ellipse cy="2" rx="29" ry="5.5" fill="{PLUM}"/></g>')


TEXT = {
    'en': dict(d='÷', start='Six empty baskets hang on their hooks, and eighteen eggs lie in straw on a table', note='A note on which one reads 6 ÷ 18', eighteen='Six baskets and twelve other things stand in two rows. One egg lies in each basket, and the other things are empty. Professor Abel looks at them, and the goose hisses at the first flower pot',
               turned='The note 18 ÷ 6. An arrow goes from 18 to the eggs in the straw, and another one from 6 to the six baskets', full='Six baskets on their hooks, with three eggs in each', back='The note 18 ÷ 6 = 3, and below it the eggs in the straw again, in threes', hat='Professor Abel stands beside the children with a hat on his head',
               home='Twelve beans, three cups, a pencil and a paper on which nothing is written'),
    'vi': dict(d=':', start='Trên móc treo sáu chiếc giỏ trống, trên bàn có mười tám quả trứng nằm trong rơm', note='Mẩu giấy ghi 6 : 18', eighteen='Sáu chiếc giỏ và mười hai món đồ khác xếp thành hai hàng. Mỗi giỏ có một quả trứng, những món đồ kia không có gì. Giáo sư Abel đứng nhìn, cô ngỗng vươn cổ kêu vào chiếc chậu hoa đầu tiên',
               turned='Mẩu giấy ghi 18 : 6. Một mũi tên đi từ số 18 đến đống trứng trong rơm, một mũi tên đi từ số 6 đến sáu chiếc giỏ', full='Sáu chiếc giỏ treo trên móc, mỗi giỏ có ba quả trứng', back='Mẩu giấy ghi 18 : 6 = 3, bên dưới là trứng nằm trong rơm như cũ, từng nhóm ba quả', hat='Giáo sư Abel đứng cạnh hai bạn nhỏ, đầu đội mũ',
               home='Mười hai hạt đậu, ba chiếc cốc, một cây bút chì và một mẩu giấy chưa viết gì'),
}


def draw(lang, t, num):
    wrong, right = f'{BASKETS} {t["d"]} {EGGS}', f'{EGGS} {t["d"]} {BASKETS}'

    # 1: what there is to share
    s = Sheet(700, 560)
    hall(s, 400, posts=(24,), behind=False)
    hooks(s, 372, 84, k=.98, gap=106)
    table(s, 300, 520, 400, 84)
    straw(s, 300, 352, 330, 176)
    heap(s, 300, 350, EGGS)
    s.add(kit.person('alice', 560, 486, 1.2, -1), kit.person('oliver', 644, 494, 1.2, -1, -10))
    s.save('01', lang, t['start'])

    # 2: the note
    s = Sheet(700, 260)
    cloth(s)
    paper(s, 350, 130, 440, wrong, 96)
    s.save('02', lang, t['note'])

    # 3: eighteen things for six eggs
    s = Sheet(700, 520)
    hall(s, 220, posts=(24,), behind=False)
    table(s, 300, 252, 240, 62)
    straw(s, 300, 152, 200, 104)
    heap(s, 300, 152, EGGS - BASKETS, .55, 33)
    s.add(kit.person('abel', 108, 268, 1.2, 1, -20), market_goose(430, 318, 1.15, 1, hiss=True))   # she has come to the first flower pot
    x = lambda i: 58 + 73 * i
    for i, ribbon in enumerate(RIBBONS):
        s.add(basket(x(i), 380, ribbon, 0, .64), egg(x(i), 380 - 50 * .64, .62))
    for i, kind in enumerate(OTHERS):
        s.add(thing(kind, x(i + 6) if i < 3 else x(i - 3), 378 if i < 3 else 490))
    s.save('03', lang, t['eighteen'])

    # 4: the right note, and what its numbers count
    s = Sheet(700, 500)
    cloth(s)
    paper(s, 350, 112, 400, right, 90, 0)
    s.arrow(258, 176, 210, 262, RUST, 5, head=18)
    s.arrow(470, 176, 510, 262, RUST, 5, head=18)
    straw(s, 190, 372, 316, 186)
    heap(s, 190, 370, EGGS, .86, 42)
    for i, ribbon in enumerate(RIBBONS):
        s.add(basket(430 + 100 * (i % 3), 370 + 106 * (i // 3), ribbon, 0, .8))
    s.save('04', lang, t['turned'])

    # 5: after the rounds
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#e4f1f2')
    hooks(s, 350, 34, (EACH,) * BASKETS, 1.08, 106)
    s.save('05', lang, t['full'])

    # 6: back again, basket by basket
    s = Sheet(700, 470)
    cloth(s)
    paper(s, 350, 72, 380, f'{right} = {EACH}', 62, 0)
    straw(s, 350, 304, 630, 300)
    for i in range(BASKETS):
        a, b = 190 + 160 * (i % 3), 242 + 122 * (i // 3)
        s.add(f'<ellipse cx="{a}" cy="{b}" rx="66" ry="52" fill="{CREAM}" fill-opacity=".62"/>')
        s.add(egg(a, b - 20, .95, 'plain', 8 * i - 20), egg(a - 24, b + 16, .95, 'plain', 14 - 6 * i), egg(a + 24, b + 16, .95, 'plain', 5 * i - 10))
    s.save('06', lang, t['back'])

    # 7: the twelfth thing
    s = Sheet(700, 360)
    hall(s, 250, posts=(24,), behind=False)
    s.add(kit.person('abel', 430, 330, 1.35, -1, 20), hat_on(430, 330, 1.35, -1), kit.person('alice', 220, 326, 1.25, 1), kit.person('oliver', 128, 326, 1.25, 1), market_goose(590, 334, 1.25, -1))
    s.save('07', lang, t['hat'])

    # 8: at home. The paper is empty, because the child writes the note
    s = Sheet(700, 300)
    cloth(s)
    for i, (a, b) in enumerate([(52, 70), (104, 84), (160, 62), (214, 80), (262, 66), (70, 150), (140, 134), (206, 152), (50, 228), (112, 214), (176, 232), (240, 216)]):
        s.add(f'<g transform="translate({a} {b}) rotate({(i * 47) % 90 - 45})"><path d="M-13 2 C-14 -9 -4 -11 1 -7 C6 -11 15 -7 13 3 C11 11 -11 12 -13 2 Z" fill="#8a3b2c" stroke="#4d1d14" stroke-width="2"/></g>')
    for i in range(3):
        a, b = 318 + 46 * (i % 2), 92 + 86 * i
        s.add(f'<g transform="translate({a} {b}) scale(1.5)">{thing("mug", 0, 0)}</g>')
    paper(s, 560, 128, 210, '', 88, 3)
    s.add(f'<g transform="translate(490 252) rotate(-8)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 -7 H110 L136 0 L110 7 H0 Z" fill="#e8b23a"/><path d="M110 -7 L136 0 L110 7 Z" fill="#f6e0b8"/><path d="M0 -7 h12 v14 h-12 Z" fill="#e58f8f"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
