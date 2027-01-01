"""The pictures of S2 3.4: a board says 470 apples. With a thumb on the 0 it says 47, and that is the number of small baskets of ten. Five more baskets make 52, so 520 apples."""
import sys
from pathlib import Path

import kit
from lane import GOLD, INK, apple, basket, ten_basket
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import SKIN_EDGE, board, child, crate, flats, grass, grip, grove, jonas, table_top, thumb  # noqa: E402

APPLES, MORE = 470, 5
BASKETS = APPLES // 10
assert BASKETS == 47 and APPLES % 10 == 0 and BASKETS + MORE == 52 and APPLES + 10 * MORE == 520
SLIP = APPLES + MORE                                     # five baskets written as five apples
assert SLIP == 475
HOME = 320
assert HOME // 10 == 32 and HOME + 20 == 340 and HOME + 20 - 30 == 310 and 360 // 10 + 4 == 40 and 360 + 40 == 400
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(new='A board with the number 470 stands on a wooden crate; Jonas with his two baskets, Oliver and Alice stand beside it', covered='Jonas looks amazed and holds the board up with both hands; his right thumb lies on the 0, and one reads 47; his baskets stand on the ground',
               baskets='Small baskets with ten apples each, in rows of ten: four full rows and seven baskets', slip='The board says 475; above it five small baskets with ten yellow apples each, below it five single yellow apples',
               more='The small baskets once more, and the last five have yellow apples: three of them fill up the fifth row and two begin a new one', lifted='Jonas holds the board with 52 and his thumb after it; Oliver stands in front with a brush at the 2, and Alice points to the thumb',
               print='Jonas looks amazed at his own broad thumb; on its tip there is a dark 0 of wet paint', home='A paper with the number 320 and a thumb that lies on the 0'),
    'vi': dict(new='Tấm bảng ghi số 470 đặt trên một cái thùng gỗ; bác Jonas đeo hai giỏ, Oliver và Alice đứng cạnh', covered='Bác Jonas ngạc nhiên, hai tay giơ tấm bảng trước ngực; một ngón cái đè lên số 0, nên đọc thành 47; hai giỏ táo đặt dưới đất',
               baskets='Những giỏ nhỏ, mỗi giỏ mười quả táo, xếp thành hàng mười giỏ: bốn hàng đầy và bảy giỏ', slip='Tấm bảng ghi 475; phía trên có năm giỏ nhỏ, mỗi giỏ mười quả táo vàng, phía dưới có năm quả táo vàng lẻ',
               more='Vẫn những giỏ nhỏ ấy, năm giỏ cuối đựng táo vàng: ba giỏ lấp đầy hàng thứ năm, hai giỏ bắt đầu hàng mới', lifted='Bác Jonas cầm tấm bảng ghi 52, ngón cái nằm ngay cạnh; Oliver đứng phía trước, đưa cọ vào số 2, Alice chỉ vào ngón cái',
               print='Bác Jonas ngạc nhiên nhìn ngón cái to của mình; trên đầu ngón tay có in số 0 bằng sơn ướt', home='Tờ giấy ghi số 320, một ngón cái đè lên số 0'),
}


def held(s, x, y, words, mood='smile'):
    """Jonas behind the board: both hands hold it, one thumb lies at the left edge, and the other one on the last digit."""
    for side in (-1, 1):
        for colour, width in (('#ffffff', 27), ('#d29a2e', 21)):
            s.path(f'M{x + side * 30} {y - 176} L{x + side * 120} {y - 66} L{x + side * 178} {y - 108}', stroke=colour, width=width, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.add(jonas(x, y, 1.9, mood=mood, free=True))
    place = board(s, x - 160, y - 196, words, 320, shift=30)
    grip(s, x - 114, y - 138, x - 160, -1)
    grip(s, *place[-1], x + 160, 1)
    return place


def brush(x, y, k=1.0, turn=8):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="-4" y="-30" width="8" height="44" rx="3" fill="#a9713f" stroke="#5f3a1c" stroke-width="2"/><path d="M-6 -30 H6 L4 -50 Q0 -56 -4 -50 Z" fill="#2b2b2b"/></g>'


def many(s, n, moved=0):
    """n small baskets in rows of ten."""
    for row in range(-(-n // 10)):
        inside = min(10, n - 10 * row)
        late = max(0, min(inside, 10 * row + inside - (n - moved)))
        flats(s, 22, 26 + 42 * row, 10 * inside, .385, 10, 10 * late, (4, 0))


def draw(lang, t, num):
    s = Sheet(700, 390)
    grove(s, 130, ((120, 1.25), (650, .9)))
    crate(s, 46, 294)
    board(s, 12, 197, str(APPLES), 264, 97, 77, 24)
    s.add(jonas(425, 352, 1.5, -1), child('oliver', 575, 356, 1.3, -1, None, 'flat'), child('alice', 650, 356, 1.3, -1))
    s.save('01', lang, t['new'])

    s = Sheet(700, 430)
    grove(s, 130, TREES)
    held(s, 350, 410, str(APPLES), 'oh')
    s.add(child('oliver', 90, 412, 1.35, 1, None, 'oh'), basket(600, 372, .5, 'round', heaped=3), basket(662, 400, .5, 'tall', heaped=2, colour=GOLD), kit.cat(566, 418, 1.0, '#26241f', -1))
    s.save('02', lang, t['covered'])

    s = Sheet(700, 246)
    grass(s, False)
    many(s, BASKETS)
    s.save('03', lang, t['baskets'])

    s = Sheet(700, 310)
    grass(s, False)
    board(s, 26, 90, str(SLIP), 250, 124, 92)
    for i in range(5):
        s.add(ten_basket(372 + 128 * (i % 3) + (0 if i < 3 else 64), 52 + 70 * (i // 3), .74, 10, 10))
        s.add(apple(376 + 62 * i, 252, 1.7, GOLD))
    s.save('04', lang, t['slip'])

    s = Sheet(700, 290)
    grass(s, False)
    many(s, BASKETS + MORE, MORE)
    s.save('05', lang, t['more'])

    s = Sheet(700, 430)
    grove(s, 130, TREES)
    held(s, 350, 376, str(APPLES + 10 * MORE))
    s.add(brush(374, 300, .9, 6), kit.person('oliver', 345, 424, 1.2, 1, 72), kit.person('alice', 615, 412, 1.35, -1, 50),
          basket(70, 380, .5, 'round', heaped=3), basket(136, 400, .5, 'tall', heaped=2, colour=GOLD))
    s.save('06', lang, t['lifted'])

    s = Sheet(700, 330)
    grass(s, False)
    s.add(jonas(190, 470, 2.6, mood='oh', free=True))
    for colour, width in (('#ffffff', 66), ('#d29a2e', 56)):
        s.path('M214 262 L300 330 L470 336', stroke=colour, width=width, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.add(f'<g transform="translate(470 200)" stroke-linejoin="round" stroke-linecap="round"><path d="M-62 150 L-66 -40 Q-62 -150 4 -150 Q70 -150 72 -40 L70 150 Z" fill="{kit.SKIN}" stroke="{SKIN_EDGE}" stroke-width="5"/>'
          f'<path d="M-50 62 q56 16 108 0 M-46 78 q52 14 98 0" fill="none" stroke="{SKIN_EDGE}" stroke-width="4"/>'
          f'<ellipse cx="3" cy="-58" rx="30" ry="46" fill="none" stroke="{INK}" stroke-width="17"/></g>')
    s.save('07', lang, t['print'])

    s = Sheet(700, 250)
    table_top(s)
    s.rect(140, 40, 400, 170, '#fffdf7', '#9aa0a6', 3, r=4)
    for i, c in enumerate(str(HOME)):
        s.text(240 + 92 * i, 168, c, size=124, bold=True)
    thumb(s, 424, 125, 1.45, 1, 196)
    s.save('08', lang, t['home'])


both(draw, TEXT)
