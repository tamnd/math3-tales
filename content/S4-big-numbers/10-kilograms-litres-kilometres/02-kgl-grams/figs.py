"""The pictures of S4 10.2: Euclid on the scales, the face of the scales from near, and a pumpkin on other scales.

The needle is always drawn from a number of grams, and the asserts compare the lines with the words of the tale.
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from sheet import Sheet, both
from shop import EUCLID, TRAY, button, counter, flat_cat, inside, luggage, near, scales

CAT, BUTTON, LINE = 4400, 4, 100
assert CAT // 1000 == 4 and CAT % 1000 // LINE == 4 and CAT % LINE == 0                 # four large steps and four little ones
assert 1000 // LINE == 10 and BUTTON < LINE // 2                                        # the button cannot move the needle to a line
PUMPKIN, OTHER = 1600, 200
assert 1000 // OTHER == 5 and PUMPKIN % 1000 // OTHER == 3 and PUMPKIN % OTHER == 0

TEXT = {
    'en': dict(first="The black cat Euclid sits on the tray of large green scales. The needle stands a little after the 4. Alice stands at the left, Oliver beside her, and Edmund behind the counter at the right",
               face='A part of the face of the scales. The red needle stands at the fourth little line after 4 kg', kg='kg',
               tray='Euclid sits on the tray, and a brass button with four holes lies beside him. The face of the scales is not in the picture',
               count='The same part of the face. Ten jumps are drawn from 4 kg to 5 kg',
               flat='Euclid lies on the tray, flat as a rug. The needle stands at the fourth little line after the 4',
               label='Euclid lies on the tray with one eye open, and a label hangs beside him: 1 cat, 4 kg 400 g, weighed twice', tag=['1 cat', '4 kg 400 g', 'weighed twice'],
               home='Scales with a pumpkin. There are five steps from each number to the next, and the needle stands three steps after the 1'),
    'vi': dict(first='Mèo đen Euclid ngồi trên đĩa của chiếc cân lớn màu xanh lá. Kim đỏ đứng quá số 4 một chút. Alice đứng bên trái, Oliver cạnh bạn, ông Edmund đứng sau quầy bên phải',
               face='Một phần mặt cân. Kim đỏ chỉ vào vạch nhỏ thứ tư sau 4 kg', kg='kg',
               tray='Euclid ngồi trên đĩa cân, bên cạnh có một chiếc cúc đồng bốn lỗ. Trong tranh không thấy mặt cân',
               count='Vẫn phần mặt cân ấy. Có mười bước nhảy từ 4 kg đến 5 kg',
               flat='Euclid nằm bẹp trên đĩa cân như tấm thảm. Kim chỉ vào vạch nhỏ thứ tư sau số 4',
               label='Euclid nằm trên đĩa cân, một mắt mở, bên cạnh treo tấm nhãn: 1 con mèo, 4 kg 400 g, cân hai lần', tag=['1 con mèo', '4 kg 400 g', 'cân hai lần'],
               home='Chiếc cân có một quả bí ngô. Từ số này đến số kia có năm bước, kim đứng ở bước thứ ba sau số 1'),
}


def sun(s, x, y, half=105):
    """A broad ray of the sun from a window that we do not see, down to the tray."""
    s.path(f'M{x + 150} 0 H{x + 320} L{x + half} {y} H{x - half} Z', fill='#fff3b8', opacity=.6)


def first(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 275)
    sun(s, 375, 290 - TRAY * .78)
    s.add(kit.person('edmund', 590, 350, 1.55, -1, 10))
    counter(s, 290, x=222)
    s.add(scales(375, 290, .78, CAT), kit.cat(375, 290 - TRAY * .78, 1.35, EUCLID, -1))
    s.add(kit.person('alice', 62, 372, 1.45, 1), kit.person('oliver', 158, 380, 1.42, 1, 25))
    s.save('01', lang, t['first'])


def face(lang, t, num):
    s = Sheet(700, 356)
    near(s, CAT, top=60, size=40, unit=t['kg'])
    s.save('02', lang, t['face'])


def tray(lang, t, num):
    s = Sheet(700, 330)
    inside(s, 400, shelves=False)
    sun(s, 330, 262, 240)
    k = 2.2
    s.add(scales(330, 262 + TRAY * k, k, CAT), kit.cat(270, 262, 3.1, EUCLID, 1), f'<g transform="translate(462 247) scale(1 .34)">{button(0, 0, 1.25)}</g>')
    s.save('03', lang, t['tray'])


def count(lang, t, num):
    s = Sheet(700, 356)
    near(s, CAT, top=60, size=40, jumps=10, unit=t['kg'])
    s.save('04', lang, t['count'])


def flat(lang, t, num):
    s = Sheet(700, 360)
    inside(s, 275, shelves=False)
    sun(s, 350, 300 - TRAY)
    counter(s, 300)
    s.add(scales(350, 300, 1, CAT), flat_cat(345, 300 - TRAY, 1.35))
    s.save('05', lang, t['flat'])


def label(lang, t, num):
    s = Sheet(700, 300)
    inside(s, 400, shelves=False)
    sun(s, 300, 150, 220)
    k = 1.9
    s.add(scales(300, 150 + TRAY * k, k, CAT), flat_cat(300, 150, 2.3))
    s.add('<ellipse cx="494" cy="112" rx="15" ry="9" fill="#26241f"/><ellipse cx="494" cy="109" rx="9" ry="7" fill="#e7c65a"/><ellipse cx="496" cy="110" rx="2.6" ry="5.4" fill="#111"/>')
    s.add(luggage(560, 232, 200, t['tag'], 25, 3))
    s.save('06', lang, t['label'])


def home(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 420, shelves=False)
    counter(s, 366)
    s.add(scales(350, 366, 1.2, PUMPKIN, 3000, OTHER, unit_y=-118))
    y = 366 - TRAY * 1.2
    s.add(f'<g stroke="#8a4a1c" stroke-width="2.4"><ellipse cx="322" cy="{y - 33}" rx="30" ry="33" fill="#e58a35"/><ellipse cx="378" cy="{y - 33}" rx="30" ry="33" fill="#e58a35"/><ellipse cx="350" cy="{y - 34}" rx="26" ry="35" fill="#f09a44"/><path d="M344 {y - 68} Q342 {y - 84} 356 {y - 88} L360 {y - 80} Q354 {y - 78} 355 {y - 68} Z" fill="#5b8a4a"/></g>')
    s.save('07', lang, t['home'])


for picture in (first, face, tray, count, flat, label, home):
    both(picture, TEXT)
