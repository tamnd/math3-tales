"""The pictures of the workshop of S2, chapter 5. Each number that a picture shows is asserted against the puzzles and their answers."""
from landing import GOLD
from lane import BLUE, BLUE_EDGE, DARK, INK, RED, RED_EDGE, TINT, TRAY, bundle, euclid_asleep, heap, heap_width, lane, rod, wall
from sheet import Sheet, both

PLAY, WANTED = (0, 9, 2), (0, 7, 5)                      # 92 and 75, as in play.js
DICE = (4, 5)
ASK = ((70, 13, True), (38, 18, False), (54, 21, False))               # does a band have to open?
ALL, SEEN = 45, (2, 8)                                   # Euclid lies on the others
BEFORE, AFTER = (4, 3), (2, 8)                           # one band was opened, and some rods went


def number(places):
    n = 0
    for p in places:
        n = 10 * n + p
    return n


assert number(PLAY) == 92 and number(WANTED) == 75
for start, bands, left in ((92, 1, 17), (105, 1, 30), (132, 2, 57)):
    a, b, c = start // 100, start // 10 % 10, start % 10
    n = 0
    if c < 5:
        b, c, n = b - 1, c + 10, n + 1
    if b < 7:
        a, b, n = a - 1, b + 10, n + 1
    assert (n, 100 * a + 10 * (b - 7) + c - 5) == (bands, left) and a == 0 and start - 75 == left
assert 100 - sum(DICE) == 91
assert all((a % 10 < b % 10) is band for a, b, band in ASK) and [a - b for a, b, _ in ASK] == [57, 20, 33]
assert sorted((t, 32 - 10 * t) for t in range(4)) == [(0, 32), (1, 22), (2, 12), (3, 2)]
assert ALL - number(SEEN) == 17 and number(BEFORE) - number(AFTER) == 15
assert (BEFORE[0] - 1 - 1, BEFORE[1] + 10 - 5) == AFTER  # one band open, then one bundle and five loose rods go
assert (563 - 248, 302 - 296, 200 - 1, 421 - 158, 421 - 110, 71 - 7) == (315, 6, 199, 263, 311, 64)


def straw(x, y, size=100, turn=0):
    """A drinking straw with stripes, as in tales 1 and 2, with its lower end at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-5" y="{-size}" width="10" height="{size}" rx="2" fill="#fff" stroke="{INK}" stroke-width="2"/>' + ''.join(f'<path d="M-4 {-a} l8 -8" stroke="#e9a9a0" stroke-width="5"/>' for a in range(8, size - 10, 17)) + '</g>'


def pack(x, y, k=1.0):
    """Ten straws in a rubber band, 62 k wide, standing on (x, y)."""
    g = ''.join(straw(-22.5 + 11.2 * i, -9) for i in range(5)) + ''.join(straw(-22.5 + 11.2 * i, 0) for i in range(5))
    return f'<g transform="translate({x} {y}) scale({k})">{g}<rect x="-31" y="-58" width="62" height="10" rx="5" fill="#8d5f2e" stroke="{DARK}" stroke-width="2"/></g>'


def die(s, x, y, n, size=62):
    """A die that shows n."""
    s.rect(x, y, size, size, '#fffdf6', INK, 3, r=12)
    place = dict(a=(0, 0), b=(0, 1), c=(1, 1), e=(2, 0), g=(0, 2), h=(2, 1), i=(2, 2))
    names = ('c', 'ai', 'aci', 'aegi', 'aegic', 'abgehi')[n - 1]
    assert len(names) == n
    for name in names:
        a, b = place[name]
        s.add(f'<circle cx="{x + size * (.25 + .25 * a):.1f}" cy="{y + size * (.25 + .25 * b):.1f}" r="6" fill="{INK}"/>')


def flag(s, x, y, colour):
    """A flag on a pole that stands on (x, y)."""
    s.line(x, y, x, y - 52, INK, 4)
    s.poly([(x, y - 52), (x + 38, y - 41), (x, y - 30)], fill=colour, stroke=INK, width=2)


TEXT = {
    'en': dict(play='The number 92 stands on a piece of paper above three coloured parts. The blue part is empty, nine red bundles lie in the red part and two loose rods in the third part',
               game='Two dice show four and five. Beside them lie nine packs of straws, one loose straw and an open blue ribbon',
               strip='At the left a red strip of paper with the number 1 goes round ten straws and is closed with a clip. At the right the strip lies open and shows the number 10, and ten loose straws lie above it',
               ask='Three sums with their rods: 70 take away 13 with seven bundles, 38 take away 18 with three bundles and eight loose rods, 54 take away 21 with five bundles and four loose rods',
               cat='Two red bundles and eight loose rods, and beside them the cat sleeps on a cloth with something under it',
               gone='At the left four red bundles and three loose rods, then an arrow, and at the right two red bundles and eight loose rods',
               wall='The white line from 290 to 310 with one flag on 296 and one on 302'),
    'vi': dict(play='Tờ giấy có số 92 ở trên ba ô màu. Ô xanh trống, ô đỏ có chín bó đỏ, ô thứ ba có hai que lẻ',
               game='Hai con xúc xắc ra bốn và năm. Bên cạnh là chín bó ống hút, một ống lẻ và một sợi ruy băng xanh đã tháo',
               strip='Bên trái, một băng giấy đỏ có số 1 quấn quanh mười ống hút và cài bằng kẹp giấy. Bên phải, băng giấy mở ra, hiện số 10, phía trên là mười ống hút lẻ',
               ask='Ba phép trừ và các que: 70 trừ 13 với bảy bó, 38 trừ 18 với ba bó và tám que lẻ, 54 trừ 21 với năm bó và bốn que lẻ',
               cat='Hai bó đỏ và tám que lẻ, bên cạnh là mèo Euclid ngủ trên tấm khăn phủ lên thứ gì đó',
               gone='Bên trái là bốn bó đỏ và ba que lẻ, rồi đến mũi tên, bên phải là hai bó đỏ và tám que lẻ',
               wall='Vạch sơn trắng từ 290 đến 310, một lá cờ cắm ở 296, một lá cờ cắm ở 302'),
}


def draw(lang, t, num):
    # 1: the play, as it starts
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#c69a68')
    s.rect(276, 12, 148, 70, '#fffdf6', INK, 2.5, r=3)
    s.text(350, 67, str(number(PLAY)), size=56, bold=True)
    for name, x, wide in (('blue', 16, 150), ('red', 180, 330), ('plain', 524, 160)):
        s.rect(x, 96, wide, 290, TINT[name], TRAY[name][1], 4, r=12)
    s.add(''.join(bundle(219 + 63 * (i % 5), 234 + 138 * (i // 5), .96) for i in range(PLAY[1])), ''.join(rod(582 + 44 * i, 234, 1) for i in range(PLAY[2])))
    s.save('01', lang, t['play'])

    # 2: the game after the first throw
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dcb98a')
    for y in (110, 220):
        s.line(0, y, 700, y, '#c9a473', 2)
    die(s, 40, 60, DICE[0])
    die(s, 118, 92, DICE[1])
    for i in range(9):
        s.add(pack(290 + 80 * (i % 5), 148 + 142 * (i // 5), 1.05))
    s.add(straw(622, 290, 106))
    for c, w in ((BLUE_EDGE, 15), (BLUE, 10)):
        s.path('M36 262 C66 204 96 218 112 250 C128 284 158 300 188 236', stroke=c, width=w, opacity=0)
    assert 9 * 10 + 1 == 100 - sum(DICE)
    s.save('02', lang, t['game'])

    # 3: the strip of paper
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f3ead4')
    s.add(pack(170, 262, 2.05))
    s.rect(92, 128, 156, 62, RED, RED_EDGE, 3, r=4)
    s.text(160, 176, '1', '#fffdf6', size=46, bold=True)
    s.add('<path d="M206 150 h44 a9 9 0 0 1 0 18 h-36 a5.5 5.5 0 0 1 0 -11 h32" fill="none" stroke="#5d6a72" stroke-width="3.4"/>')
    s.arrow(284, 160, 348, 160, INK, 4)
    for i in range(10):
        s.add(straw(396 + 29 * i, 172, 132))
    s.rect(378, 202, 296, 62, '#fffdf6', RED_EDGE, 3, r=4)
    s.text(526, 250, '10', size=46, bold=True)
    s.save('03', lang, t['strip'])

    # 4: which one needs Boris?
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#f7ecd2')
    for i, (a, b, _) in enumerate(ASK):
        y = 146 + 156 * i
        s.text(40, y - 48, f'{a} − {b}', at='start', size=34, bold=True)
        s.add(heap(250, y, 0, a // 10, a % 10, .9))
        assert 250 + heap_width(0, a // 10, a % 10, .9) < 690
        if i:
            s.line(30, y - 124, 670, y - 124, '#d3bd8d', 2)
    s.save('04', lang, t['ask'])

    # 5: what lies under the cat?
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#dcb98a')
    s.add(heap(30, 190, 0, *SEEN, 1.05))
    s.path('M428 214 C434 150 470 128 548 128 C626 128 664 152 672 214 Q650 204 630 214 T588 214 T546 214 T504 214 T462 214 T428 214 Z', fill='#e9d7ef', stroke='#7d5a86', width=3, opacity=1)
    s.add(euclid_asleep(550, 136, 1.7))
    s.save('05', lang, t['cat'])

    # 6: before and after
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#c69a68')
    k = .76
    for x, wide, places in ((14, 300, BEFORE), (384, 302, AFTER)):
        s.rect(x, 24, wide, 202, '#f7ecd2', DARK, 3, r=12)
        assert heap_width(0, *places, k) < wide - 10
        s.add(heap(round(x + (wide - heap_width(0, *places, k)) / 2), 170, 0, *places, k))
    s.arrow(322, 125, 376, 125, INK, 7, head=22)
    s.save('06', lang, t['gone'])

    # 7: two numbers close together on the wall
    s = Sheet(700, 250)
    lane(s, 60, houses=False)
    at = wall(s, 50, 158, 600, 290, 310, numbers=[290, 296, 300, 302, 310], size=20)
    s.line(0, 158, 700, 158, '#ffffff', 5)
    flag(s, at(296), 144, GOLD)
    flag(s, at(302), 144, '#a9cbe9')
    s.save('07', lang, t['wall'])


both(draw, TEXT)
