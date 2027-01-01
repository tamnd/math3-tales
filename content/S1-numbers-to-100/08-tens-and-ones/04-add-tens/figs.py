"""The pictures of S1 8.4: 43 reeds in the shed, bundles that come and go, and a spider with her web on the right door.

DAY holds what the slates say after each event of the tale. The digit at the right is the same all day.
"""
import kit
from landing import CREAM, DARK, INK, WOOD, bundle, goose, guest, meadow, reed, shed
from sheet import Sheet, both

START, MOVES = (4, 3), (2, 2, -4)                         # bundles that come in and go out
DAY = [START]
for move in MOVES:
    DAY.append((DAY[-1][0] + move, DAY[-1][1]))
assert [10 * tens + ones for tens, ones in DAY] == [43, 63, 83, 43]
assert {ones for _, ones in DAY} == {3}                   # nobody opens the right door
HOME = (2, 6)
K = 1.15


def spider(x, y, k=1.0):
    g = f'<g transform="translate({x} {y}) scale({k})"><path d="M-6 -3 L-17 -13 L-23 -5 M-7 0 L-19 -3 L-25 6 M-7 3 L-18 7 L-21 17 M-5 6 L-12 15 L-12 24 M6 -3 L17 -13 L23 -5 M7 0 L19 -3 L25 6 M7 3 L18 7 L21 17 M5 6 L12 15 L12 24" '
    g += f'fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="0" cy="4" rx="10.5" ry="12" fill="{INK}"/><circle cx="0" cy="-9" r="7.5" fill="{INK}"/>'
    return g + '<circle cx="-3" cy="-10" r="2.3" fill="#fff"/><circle cx="3" cy="-10" r="2.3" fill="#fff"/><path d="M0 0 v8 M-4 4 h8" stroke="#cf4a3c" stroke-width="2.6" stroke-linecap="round"/></g>'


def fly(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="-8" cy="-7" rx="9" ry="5" fill="#fff" stroke="{INK}" stroke-width="1.4" transform="rotate(30 -8 -7)"/><ellipse cx="8" cy="-7" rx="9" ry="5" fill="#fff" stroke="{INK}" stroke-width="1.4" transform="rotate(-30 8 -7)"/>'
            f'<ellipse cx="0" cy="2" rx="5.5" ry="9" fill="#5a6672" stroke="{INK}" stroke-width="1.4"/><circle cx="-3" cy="-8" r="3" fill="#cf4a3c"/><circle cx="3" cy="-8" r="3" fill="#cf4a3c"/></g>')


def web(s, x, y, rings):
    """The web over the right door of a shed at (x, y). With rings it reaches from one side of the door to the other, and it has no hole."""
    cx, cy = x + K * 294, y - K * 66
    ends = [(x + K * a, y - K * b) for a, b in ((212, 184), (260, 184), (328, 184), (376, 184), (376, 110), (376, 50), (376, 0), (322, 0), (266, 0), (212, 0), (212, 50), (212, 110))]
    for a, b in ends:
        s.line(cx, cy, a, b, '#fffdf7', 1.9)
    for r in rings:
        s.poly([(cx + r * (a - cx), cy + r * (b - cy)) for a, b in ends], stroke='#fffdf7', width=1.7, opacity=0)
    return cx, cy


def sign(s, x, y, k):
    """The boards over the doors: a bundle at the left and one reed at the right. (x, y) and k are those of the shed."""
    for a, thing in ((106, bundle(x + 106 * k, y - 217 * k, .46 * k)), (294, reed(x + 294 * k, y - 220 * k, .56 * k))):
        s.rect(x + (a - 40) * k, y - 294 * k, 80 * k, 82 * k, CREAM, DARK, 2.5, r=6)
        s.add(thing)


def slates(s, x, y, tens, ones, rings=(), insect=False, sits=True):
    shed(s, x, y, tens, ones, k=K)
    sign(s, x, y, K)
    if rings:
        cx, cy = web(s, x, y, rings)
        if insect:
            s.add(fly(cx + 62, cy + 42, 1.25))
        if sits:
            s.add(spider(cx, cy + 4, 1.05))


def cart(s, x, y, n, k=.62):
    """A hand cart with n bundles that stand side by side. (x, y) is the ground under its left end."""
    wide = 54 * n * k / .62 + 16
    s.add(*(bundle(x + 8 + (wide - 16) * (i + .5) / n, y - 30, k) for i in range(n)))
    s.rect(x, y - 34, wide, 12, WOOD, DARK, 2, r=3)
    for a in (wide * .2, wide * .8):
        s.add(f'<circle cx="{x + a}" cy="{y - 13}" r="13" fill="#e9dcc2" stroke="{DARK}" stroke-width="4"/><circle cx="{x + a}" cy="{y - 13}" r="3" fill="{DARK}"/>')
    return wide


FULL = (.22, .4, .58, .76, .92)
TEXT = {
    'en': dict(breakfast='The reed shed with a 4 on the left slate and a 3 on the right slate. A spider hangs on a thread before the right door', two='Benno brings two bundles on a cart to the left door. The spider has pulled threads across the right door',
               chalk='Alice and Oliver stand before the right door, and Oliver holds up the chalk. The web covers the whole door, and the spider sits under the 3', more='Two more bundles stand on the cart. The left slate says 6, the right slate says 3, and a fly hangs in the web on the right door',
               leave='In the evening four bundles stand on the cart, and a goose walks behind it. The left slate says 8, and the right slate says 3', home='Two bundles of straws lie on a table, and beside them a sheet of paper with a drawn web and the number 6'),
    'vi': dict(breakfast='Kho sậy, bảng bên trái ghi số 4, bảng bên phải ghi số 3. Một cô nhện buông tơ trước cửa bên phải', two='Bác Benno đẩy xe chở hai bó sậy tới cửa trái. Nhện đã chăng mấy sợi tơ ngang cửa phải',
               chalk='Alice và Oliver đứng trước cửa phải, Oliver giơ viên phấn. Mạng nhện phủ kín cửa, nhện ngồi dưới số 3', more='Trên xe lại có hai bó sậy. Bảng bên trái ghi số 6, bảng bên phải ghi số 3, trên mạng nhện ở cửa phải có một con ruồi',
               leave='Buổi chiều, bốn bó sậy nằm trên xe, một cô ngỗng đi theo sau. Bảng bên trái ghi số 8, bảng bên phải ghi số 3', home='Hai bó ống hút nằm trên bàn, bên cạnh là tờ giấy vẽ mạng nhện và số 6'),
}


def draw(lang, t, num):
    x, y = 190, 388
    # 1: at breakfast
    s = Sheet(700, 430)
    meadow(s)
    slates(s, 120, y, *DAY[0])
    s.line(120 + K * 346, y - K * 208, 120 + K * 346, y - K * 62, '#fffdf7', 2.4)
    s.add(spider(120 + K * 346, y - K * 52, 1.05), kit.cat(64, 400, 1.3, '#26241f'))
    s.save('01', lang, t['breakfast'])

    # 2: two bundles
    s = Sheet(700, 430)
    meadow(s)
    slates(s, x + 34, y, *DAY[0], rings=(.3,))
    cart(s, 92, 414, MOVES[0], .68)
    s.add(guest('benno', 46, 414, 1.3, 1, -30))
    s.save('02', lang, t['two'])

    # 3: the chalk before the web
    s = Sheet(700, 430)
    meadow(s)
    slates(s, 30, y, *DAY[0], rings=FULL)
    s.add(kit.person('alice', 540, 408, 1.5, -1, 12), kit.person('oliver', 650, 408, 1.5, -1, 38))
    s.rect(596, 280, 6, 17, '#fffdf7', INK, 1, r=2)
    s.save('03', lang, t['chalk'])

    # 4: two more bundles, and the slates still show the first two
    s = Sheet(700, 430)
    meadow(s)
    slates(s, x + 34, y, *DAY[1], rings=FULL, insect=True)
    cart(s, 92, 414, MOVES[1], .68)
    s.add(guest('benno', 46, 414, 1.3, 1, -30))
    s.save('04', lang, t['more'])

    # 5: four bundles leave in the evening, before the chalk has come
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f7d9b0')
    s.dot(96, 96, '#f0a04b', 30)
    s.rect(0, 118, 700, 20, '#d9a98c')
    s.path('M0 128 Q175 106 350 126 T700 122 V430 H0 Z', fill='#a9b585')
    slates(s, x + 34, y, *DAY[2], rings=FULL, insect=True)
    wide = cart(s, 20, 422, -MOVES[2], .52)
    s.add(goose(20 + wide + 46, 426, 1.15, -1))
    s.save('05', lang, t['leave'])

    # 6: now you
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f0dfc2')
    s.rect(0, 322, 700, 38, WOOD)
    s.line(0, 322, 700, 322, DARK, 2.5)
    colours = ['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a']
    for b in range(HOME[0]):
        for i in range(10):
            a, top = 46 + 148 * b + 11 * i, 60 + 6 * (i % 2)
            s.add(f'<path d="M{a} {top} V{top + 220}" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{a} {top} V{top + 220}" stroke="{colours[(i + b) % 4]}" stroke-width="7.5" stroke-linecap="round"/>')
        s.rect(37 + 148 * b, 166, 118, 15, '#b5622d', DARK, 1.5, r=5)
    for i in range(HOME[1]):
        a = 410 + 42 * i
        s.add(f'<path d="M{a} 24 V310" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{a} 24 V310" stroke="{colours[i % 4]}" stroke-width="7.5" stroke-linecap="round"/>')
    s.rect(376, 52, 280, 230, '#fffdf7', INK, 2)
    cx, cy = 516, 190
    ends = [(376, 52), (470, 52), (562, 52), (656, 52), (656, 130), (656, 206), (656, 282), (562, 282), (470, 282), (376, 282), (376, 206), (376, 130)]
    for a, b in ends:
        s.line(cx, cy, a, b, '#9aa3a8', 2)
    for r in (.25, .5, .75):
        s.poly([(cx + r * (a - cx), cy + r * (b - cy)) for a, b in ends], stroke='#9aa3a8', width=2, opacity=0)
    s.add(spider(cx, cy + 4, 1.3))
    s.rect(484, 66, 64, 62, '#fff3c4', INK, 2, r=3)
    s.text(516, 112, HOME[1], size=46, bold=True)
    s.save('06', lang, t['home'])


both(draw, TEXT)
