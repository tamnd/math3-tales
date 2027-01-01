import sys
from pathlib import Path

import kit
from lighthouse import crate, room, strip, tag
from sheet import Sheet, both
from sums import HOME, RICE, SECOND, THIRD, from_left, from_right

sys.path.append(str(Path(__file__).parents[1]))
from labels import ulla  # noqa: E402

TEXT = {
    'en': dict(ones='ones', thousand='thousand', million='million', long='A crate with the label 3040500, which sticks out on both sides, and around it Oliver, Alice and Ulla', wrong='The label with folds after 304 and after 050, and one single 0 at the end',
               start='The flat label with an arrow at the last digit on the right', right='The label with folds after the 3 and after 040', names='The folded label, with the word million at the left fold and thousand at the right fold',
               three='Three folded labels under each other, and the ones stand under the ones', done='The crate with the folded label 3 040 500, which is now shorter than the crate, and Oliver walks past it', home='A flat strip with the number 2405016 without gaps'),
    'vi': dict(ones='đơn vị', thousand='nghìn', million='triệu', long='Một cái thùng dán nhãn 3040500, nhãn thò ra cả hai bên, quanh thùng có Oliver, Alice và cô Ulla', wrong='Chiếc nhãn gấp sau 304 và sau 050, cuối nhãn còn một chữ số 0 đứng một mình',
               start='Chiếc nhãn phẳng, có mũi tên chỉ vào chữ số cuối cùng bên phải', right='Chiếc nhãn gấp sau chữ số 3 và sau 040', names='Chiếc nhãn đã gấp, nếp gấp bên trái ghi chữ triệu, nếp gấp bên phải ghi chữ nghìn',
               three='Ba chiếc nhãn đã gấp xếp trên dưới nhau, hàng đơn vị thẳng hàng đơn vị', done='Chiếc thùng dán nhãn 3 040 500 đã gấp, nhãn nằm gọn trên mặt thùng, Oliver đi ngang qua', home='Một băng giấy phẳng ghi số 2405016 viết liền'),
}


def sack_crate(x, y, k):
    """A crate without the peppermint sign, for rice."""
    return crate(x, y, k).split('<circle cy="-43.5"')[0] + '</g>'


def draw(lang, t, num):
    s = Sheet(700, 340)
    room(s, 100, floor=236, window=None)
    s.add(kit.person('oliver', 55, 306, 1.5), kit.person('alice', 140, 318, 1.5), ulla(632, 318, 1.5, look=-1, arm=-20), sack_crate(366, 322, 2.25))
    strip(s, 540, 180, [RICE], size=62, folded=False)
    s.save('01', lang, t['long'])

    s = Sheet(700, 250)
    room(s, 100, floor=200, window=None)
    s.add(kit.person('alice', 85, 238, 1.8, arm=-8))
    strip(s, 660, 66, from_left(RICE), size=78)
    s.save('02', lang, t['wrong'])

    s = Sheet(700, 210)
    at = strip(s, 590, 20, [RICE], size=82, folded=False)
    tag(s, *at(0, 1), t['ones'], dx=0, dy=48, size=24)
    s.save('03', lang, t['start'])

    s = Sheet(700, 250)
    room(s, 100, floor=200, window=None)
    s.add(ulla(634, 240, 1.5, look=-1, arm=12))
    strip(s, 540, 66, from_right(RICE), size=78)
    s.save('04', lang, t['right'])

    s = Sheet(700, 220)
    at = strip(s, 610, 76, from_right(RICE), size=80)
    for place, word in ((3, t['thousand']), (6, t['million'])):
        x = (at(place)[0] + at(place - 1)[0]) / 2
        tag(s, round(x, 1), at(place, -1)[1] + 6, word, dx=0, dy=-50, size=24)
    s.save('05', lang, t['names'])

    s = Sheet(700, 350)
    for y, n in ((10, RICE), (122, SECOND), (234, THIRD)):
        strip(s, 560, y, from_right(n), size=66)
    s.save('06', lang, t['three'])

    s = Sheet(700, 320)
    room(s, 100, floor=226, window=None)
    s.add(sack_crate(366, 306, 2.9), kit.person('oliver', 100, 304, 1.6), kit.person('alice', 590, 300, 1.5, look=-1))
    strip(s, 474, 154, from_right(RICE), size=36)
    s.save('07', lang, t['done'])

    s = Sheet(700, 150)
    strip(s, 570, 14, [HOME], size=80, folded=False)
    s.save('08', lang, t['home'])


both(draw, TEXT)
