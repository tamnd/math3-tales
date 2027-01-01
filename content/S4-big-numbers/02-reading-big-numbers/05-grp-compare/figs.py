import sys
from pathlib import Path

import kit
from lighthouse import DARK, guest, quay, strip
from sheet import Sheet, both
from sums import CAT, GREEN, GREEN_2, HOME, RED, RED_2, first_difference

sys.path.append(str(Path(__file__).parents[1]))
from labels import captain, crane, groups  # noqa: E402

TEXT = {
    'en': dict(quarrel='Two captains under a crane, each in front of a crate and with an arm in the air', labels='Two labels apart from each other, 98 765 and 102 345',
               under='The labels 102 345 and 98 765 under each other, ones under ones', after='The strip 99 999, and under it a strip with six empty fields', second='The labels 346 012 and 345 678 under each other',
               decides='The labels 346 012 and 345 678, and the thousands have a yellow ground', cat='The cat Euclid sits in a crate that hangs in the crane, with the label 4400', home='The numbers 704 912 and 704 291 under each other'),
    'vi': dict(quarrel='Hai thuyền trưởng đứng dưới cần cẩu, mỗi người đứng trước một chiếc thùng, tay giơ lên', labels='Hai chiếc nhãn nằm cách nhau, 98 765 và 102 345',
               under='Hai nhãn 102 345 và 98 765 xếp trên dưới nhau, hàng đơn vị thẳng hàng đơn vị', after='Băng giấy 99 999, bên dưới là băng giấy có sáu ô trống', second='Hai nhãn 346 012 và 345 678 xếp trên dưới nhau',
               decides='Hai nhãn 346 012 và 345 678, hàng nghìn được tô nền vàng', cat='Mèo Euclid ngồi trong chiếc thùng treo trên cần cẩu, nhãn ghi 4400', home='Hai số 704 912 và 704 291 xếp trên dưới nhau'),
}


def cargo(s, x, y, w, h, n=None, size=30):
    """A large plain crate with its label. (x, y) is the middle of the lower edge."""
    s.rect(x - w / 2, y - h, w, h, '#dcbb8c', DARK, 3, r=3)
    for i in (1, 2):
        s.line(x - w / 2, y - h * i / 3, x + w / 2, y - h * i / 3, DARK, 1.8)
    for u in (x - w / 2, x + w / 2 - 14):
        s.rect(u, y - h, 14, h, '#c79f68', DARK, 2)
    if n:
        parts = groups(str(n)) if n > 9999 else [str(n)]                    # four digits have no gap and no fold
        wide = len(str(n)) * size * .74 + size * .4 * len(parts)
        strip(s, x + wide / 2, y - h / 2 - size * .8, parts, size=size, folded=len(parts) > 1)


def pair(s, a, b, size, x, top=14, mark=()):
    strip(s, x, top, groups(str(a)), size=size, mark=mark)
    strip(s, x, top + size * 1.9, groups(str(b)), size=size, mark=mark)


def draw(lang, t, num):
    s = Sheet(700, 420)
    quay(s, 300, door_at=None)
    crane(s, 350, 330, high=300, reach=150, drop=70)
    cargo(s, 120, 392, 170, 120, RED, 30)
    cargo(s, 560, 392, 186, 120, GREEN, 30)
    s.add(captain('red', 262, 398, 1.45, 1, 30), captain('green', 425, 400, 1.4, -1, 24))
    s.save('01', lang, t['quarrel'])

    s = Sheet(700, 250)
    strip(s, 330, 14, groups(str(RED)), size=66)
    strip(s, 660, 134, groups(str(GREEN)), size=66)
    s.save('02', lang, t['labels'])

    s = Sheet(700, 300)
    pair(s, GREEN, RED, 76, 560)
    s.save('03', lang, t['under'])

    s = Sheet(700, 300)
    strip(s, 560, 14, groups('99999'), size=76)
    strip(s, 560, 158, ('   ', '   '), size=76)
    s.save('04', lang, t['after'])

    s = Sheet(700, 300)
    pair(s, RED_2, GREEN_2, 76, 560)
    s.save('05', lang, t['second'])

    s = Sheet(700, 300)
    pair(s, RED_2, GREEN_2, 76, 560, mark=(first_difference(RED_2, GREEN_2),))
    s.save('06', lang, t['decides'])

    s = Sheet(700, 430)
    quay(s, 320, door_at=None)
    x, y = crane(s, 250, 400, high=370, reach=190, drop=70)
    s.poly([(x - 72, y + 120), (x, y - 4), (x + 72, y + 120)], stroke='#6b6255', width=3)
    s.add(kit.cat(x, y + 150, 1.25))
    cargo(s, x, y + 210, 160, 84, CAT, 34)
    s.add(guest('ulla', 590, 410, 1.4, look=-1, arm=30), kit.person('oliver', 90, 410, 1.5, arm=40), kit.person('alice', 160, 414, 1.5, arm=40))
    s.save('07', lang, t['cat'])

    s = Sheet(700, 300)
    pair(s, *HOME, 76, 560)
    s.save('08', lang, t['home'])


both(draw, TEXT)
