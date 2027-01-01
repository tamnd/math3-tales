"""The pictures of S2 3.4: a board says 470 apples. With a thumb on the 0 it says 47, and that is the number of small baskets of ten. Five more baskets make 52, so 520 apples."""
import sys
from pathlib import Path

import kit
from lane import GOLD, apple, ten_basket
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import board, flats, grass, grove, jonas, table_top, thumb  # noqa: E402

APPLES, MORE = 470, 5
BASKETS = APPLES // 10
assert BASKETS == 47 and APPLES % 10 == 0 and BASKETS + MORE == 52 and APPLES + 10 * MORE == 520
SLIP = APPLES + MORE                                     # five baskets written as five apples
assert SLIP == 475
HOME = 360
assert HOME // 10 + 4 == 40 and HOME + 40 == 400
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(new='A board with the number 470 stands on two posts; Jonas with his two baskets, Oliver and Alice stand beside it', covered='Jonas holds the board up in front of him; his broad thumb lies on the 0, and one reads 47',
               baskets='Small baskets with ten apples each, in rows of ten: four full rows and seven baskets', slip='The board says 475; above it five small baskets with ten yellow apples each, below it five single yellow apples',
               more='The small baskets once more, and the last five have yellow apples: three of them fill up the fifth row and two begin a new one', lifted='Jonas holds the board with 52 and his thumb after it; Alice points to the thumb, and Oliver has a brush',
               home='A paper with the number 360 and a thumb that lies on the 0'),
    'vi': dict(new='Tấm bảng ghi số 470 đứng trên hai cọc gỗ; bác Jonas đeo hai giỏ, Oliver và Alice đứng cạnh', covered='Bác Jonas giơ tấm bảng trước ngực; ngón cái to của bác đè lên số 0, nên đọc thành 47',
               baskets='Những giỏ nhỏ, mỗi giỏ mười quả táo, xếp thành hàng mười giỏ: bốn hàng đầy và bảy giỏ', slip='Tấm bảng ghi 475; phía trên có năm giỏ nhỏ, mỗi giỏ mười quả táo vàng, phía dưới có năm quả táo vàng lẻ',
               more='Vẫn những giỏ nhỏ ấy, năm giỏ cuối đựng táo vàng: ba giỏ lấp đầy hàng thứ năm, hai giỏ bắt đầu hàng mới', lifted='Bác Jonas cầm tấm bảng ghi 52, ngón cái nằm ngay sau đó; Alice chỉ vào ngón cái, Oliver cầm cọ',
               home='Tờ giấy ghi số 360, một ngón cái đè lên số 0'),
}


def held(s, x, y, words):
    """Jonas behind the board: one thumb at the left edge, the other one on the last digit."""
    s.add(jonas(x, y, 1.9), f'<ellipse cx="{x - 100}" cy="{y - 210}" rx="24" ry="20" fill="#ecdcb4"/>')        # his own hand is behind the board
    place = board(s, x - 190, y - 196, words)
    thumb(s, x - 160, y - 138, .62, -1, 62)
    thumb(s, *place[-1], 1.0, 1, x + 196 - place[-1][0])


def brush(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) rotate(8) scale({k})"><rect x="-4" y="-30" width="8" height="44" rx="3" fill="#a9713f" stroke="#5f3a1c" stroke-width="2"/><path d="M-6 -30 H6 L4 -50 Q0 -56 -4 -50 Z" fill="#2b2b2b"/></g>'


def many(s, n, moved=0):
    """n small baskets in rows of ten."""
    for row in range(-(-n // 10)):
        inside = min(10, n - 10 * row)
        late = max(0, min(inside, 10 * row + inside - (n - moved)))
        flats(s, 22, 26 + 42 * row, 10 * inside, .385, 10, 10 * late, (4, 0))


def draw(lang, t, num):
    s = Sheet(700, 390)
    grove(s, 130, ((120, 1.25), (650, .9)))
    for x in (50, 214):
        s.rect(x, 280, 14, 66, '#a9713f', '#5f3a1c', 2)
    board(s, 22, 190, str(APPLES), 234, 110, 88)
    s.add(jonas(412, 352, 1.5), kit.person('oliver', 560, 356, 1.3, -1), kit.person('alice', 645, 356, 1.3, -1))
    s.save('01', lang, t['new'])

    s = Sheet(700, 430)
    grove(s, 130, TREES)
    held(s, 350, 410, str(APPLES))
    s.add(kit.person('oliver', 90, 412, 1.35, 1), kit.cat(630, 412, 1.2, '#26241f', -1))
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
    held(s, 350, 410, str(APPLES + 10 * MORE))
    s.add(kit.person('oliver', 90, 412, 1.35, 1, 20), brush(145, 292), kit.person('alice', 615, 412, 1.35, -1, 50))
    s.save('06', lang, t['lifted'])

    s = Sheet(700, 250)
    table_top(s)
    s.rect(140, 40, 400, 170, '#fffdf7', '#9aa0a6', 3, r=4)
    for i, c in enumerate(str(HOME)):
        s.text(240 + 92 * i, 168, c, size=124, bold=True)
    thumb(s, 424, 125, 1.45, 1, 196)
    s.save('07', lang, t['home'])


both(draw, TEXT)
