"""The pictures of S2 3.1: 47 red apples in the round basket and 8 yellow ones in the tall one. Three yellow ones fill the last small basket."""
import sys
from pathlib import Path

import kit
from lane import GOLD, INK, RUST, apple, basket, crate
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import child, flats, gilded, grass, grid, grove, jonas, nose, peg, plate, table_top, tag  # noqa: E402

ROUND, TALL = 47, 8
FREE = -ROUND % 10
FULL, LEFT = ROUND + FREE, TALL - FREE
assert (FREE, FULL, LEFT) == (3, 50, 5) and ROUND + TALL == FULL + LEFT == 55
assert FULL + TALL == 58  # the mistake: the three stay in the tall basket too
HOME = (17, 5)
assert -HOME[0] % 10 == 3 and sum(HOME) == 22

TEXT = {
    'en': dict(before='before', after='after', jonas='Jonas has a round basket with the number 47 on one arm and a tall basket with the number 8 on the other; Oliver and Alice look at him, and Euclid the cat sits on the foot of Alice', free='Four small baskets with ten red apples each, a fifth one with seven apples and three free places, and the tall basket with eight yellow apples',
               move='Alice sends three yellow apples from the tall basket to the free places of the fifth small basket', label='Oliver has written 50 for the round basket and 8 for the tall one, but five apples lie in the tall one; three yellow apples look out of the round one', same='Two rows with the same apples: before, 47 and 8; after, 50 and 5',
               itch='Jonas holds a handle with each hand; Oliver stands on a box and scratches his nose with a long stalk', home='Two papers with ten squares each, seventeen pegs on them, and five blue pegs on a plate'),
    'vi': dict(before='lúc đầu', after='bây giờ', jonas='Bác Jonas đeo một tay chiếc giỏ tròn ghi số 47, tay kia chiếc giỏ cao ghi số 8; Oliver và Alice đứng nhìn, mèo Euclid ngồi lên chân Alice', free='Bốn giỏ nhỏ, mỗi giỏ mười quả táo đỏ, giỏ nhỏ thứ năm có bảy quả và ba chỗ trống, bên cạnh là giỏ cao có tám quả táo vàng',
               move='Alice chuyển ba quả táo vàng từ giỏ cao sang ba chỗ trống của giỏ nhỏ thứ năm', label='Oliver ghi 50 cho giỏ tròn và 8 cho giỏ cao, nhưng trong giỏ cao chỉ có năm quả; ba quả táo vàng ló ra khỏi giỏ tròn', same='Hai hàng cùng những quả táo ấy: lúc đầu 47 và 8, bây giờ 50 và 5',
               itch='Bác Jonas hai tay nắm hai quai giỏ; Oliver đứng trên thùng gỗ, cầm cọng cỏ dài gãi mũi cho bác', home='Hai tờ giấy, mỗi tờ mười ô, trên đó có mười bảy cái kẹp; năm cái kẹp xanh nằm trong đĩa'),
}


def draw(lang, t, num):
    s = Sheet(700, 410)
    grove(s, 140)
    s.add(jonas(345, 372, 1.75, 1, (ROUND, TALL), mood='flat'), child('alice', 105, 372, 1.35, 1, 20, 'flat'), child('oliver', 575, 372, 1.35, -1, None, 'oh'), kit.cat(128, 386, 1.0, '#26241f', 1))
    s.save('01', lang, t['jonas'])

    def lay(s, n, tall, moved=0):
        place = flats(s, 20, 24, n, .98, 3, moved)
        s.add(basket(612, 246, 1.32, 'tall', tall, colour=GOLD))
        return place

    s = Sheet(700, 270)
    grass(s)
    lay(s, ROUND, TALL)
    s.save('02', lang, t['free'])

    s = Sheet(700, 300)
    grass(s)
    place = lay(s, ROUND, LEFT)
    s.add(child('alice', 470, 290, 1.15, -1, 12, 'flat'))
    for i in range(FREE):
        x, y = place(ROUND + 1 + i)
        a, b = 352 + 38 * i, 232 + 12 * (i % 2)
        s.add(apple(a, b, 1.05, GOLD))
    x, y = place(ROUND + 2)
    s.arrow(346, 214, x + 6, y + 26, RUST, 4, head=15)
    s.save('03', lang, t['move'])

    s = Sheet(700, 330)
    grass(s)
    s.add(gilded(basket(160, 290, 1.5, 'round', heaped=4, label=FULL), FREE), basket(420, 290, 1.5, 'tall', LEFT, colour=GOLD))
    tag(s, 508, 246, TALL, 44, 66)
    s.add(kit.person('oliver', 632, 300, 1.5, -1, 20))
    s.line(572, 190, 592, 172, GOLD, 7)
    s.line(569, 193, 573, 189, INK, 5)
    s.save('04', lang, t['label'])

    s = Sheet(700, 400)
    grass(s, False)
    for y, (a, b, moved, word) in zip((16, 210), ((ROUND, TALL, 0, t['before']), (FULL, LEFT, FREE, t['after'])), strict=True):
        s.rect(10, y, 680, 180, '#eef4df', r=12)
        s.text(28, y + 32, word, at='start', size=22, bold=True)
        flats(s, 26, y + 48, a, .62, 5, moved, (6, 0))
        s.add(basket(640, y + 166, .78, 'tall', b, colour=GOLD))
        tag(s, 290, y + 136, a, 46)
        tag(s, 556, y + 136, b, 46)
    s.save('05', lang, t['same'])

    s = Sheet(700, 400)
    grove(s, 140, ((70, 1.0),))
    s.add(jonas(290, 380, 1.8, 1, (FULL, LEFT), yellow=1), crate(500, 384, 1.5), kit.person('oliver', 534, 316, 1.35, -1, 28))
    x, y = nose(290, 380, 1.8)
    s.line(x + 3, y, 486, 193, '#6d9a4c', 5)
    s.add(kit.cat(640, 388, 1.15, '#26241f', -1))
    s.save('06', lang, t['itch'])

    s = Sheet(700, 290)
    table_top(s)
    first, second = 10, HOME[0] - 10
    grid(s, 30, 84, 40, filled=first)
    grid(s, 262, 84, 40, filled=second)
    s.add(plate(590, 142, 98))
    for i in range(HOME[1]):
        s.add(peg(530 + 30 * i, 142, .95, '#7fa8d8'))
    s.save('07', lang, t['home'])


both(draw, TEXT)
