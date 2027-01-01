"""The pictures of S3 1.3: six perches with four hens, and fingers that fold. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from market import DARK, INK, cloth, guest, hand, hen
from sheet import Sheet, both
from sums import ALICE, EACH, HOME, OLIVER, PERCHES

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import bubble, finger_top, fingers, inside, perch, spoon

NIGHT, FLOOR, RED = '#8f7860', '#a8935f', '#c2410c'
COLOURS = ['brown', 'white', 'grey', 'brown', 'white', 'brown']
LEFT, RIGHT = 62, 404                                       # where the perches of the two walls begin
BARS = [(LEFT, 112), (LEFT, 212), (LEFT, 312), (RIGHT, 112), (RIGHT, 212), (RIGHT, 312)]
assert len(BARS) == PERCHES


def window(s, x, y):
    s.rect(x, y, 92, 76, '#2c3e5c', DARK, 5)
    s.add(f'<path d="M{x + 52} {y + 14} a20 20 0 1 0 18 30 a17 17 0 0 1 -18 -30 Z" fill="#f6e7b0"/>')
    s.line(x + 46, y, x + 46, y + 76, DARK, 4)


def lantern(x, y, k=1.0):
    """A lantern that hangs from the hand at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle cy="38" r="54" fill="#ffe9a3" opacity=".3"/><g stroke="{INK}" stroke-width="2.2"><path d="M-12 20 Q0 -18 12 20" fill="none" stroke-width="3"/><rect x="-14" y="20" width="28" height="34" rx="4" fill="#ffe08a"/>'
            f'<path d="M0 46 q-9 -9 0 -19 q9 10 0 19 Z" fill="#f08a24" stroke="none"/><path d="M-17 20 h34 M-17 55 h34" stroke-width="6"/></g></g>')


def flock(s, bars, k=.68, step=64):
    for (x, y), colour in zip(bars, COLOURS, strict=False):
        perch(s, x, x + (EACH - 1) * step, y)
        for i in range(EACH):
            s.add(hen(x + i * step, y - 4, k, 1, colour, asleep=True, sit=True))


TEXT = {
    'en': dict(psst='Night in the hen house. Pim holds a lantern and a finger on his mouth. Alice and Oliver stand beside him', six='Six perches, and on each of them four hens sleep with the head under the wing',
               three='Three perches with the numbers 4, 8 and 12, and a hand with three folded fingers', oliver='Three hands of Oliver: open with the number 4, one folded finger with 8, two folded fingers with 12',
               hands='Two hands with six folded fingers, and the numbers 4, 8, 12, 16, 20 and a question mark', awake='All the hens are awake and walk about in the hen house', home='Five groups of four spoons on a table'),
    'vi': dict(psst='Đêm trong chuồng gà. Ông Pim xách đèn, đặt một ngón tay lên môi. Alice và Oliver đứng cạnh ông', six='Sáu thanh đậu, trên mỗi thanh có bốn cô gà rúc đầu vào cánh ngủ',
               three='Ba thanh đậu với các số 4, 8, 12, và một bàn tay gập ba ngón', oliver='Ba lần giơ tay của Oliver: chưa gập ngón nào đã có số 4, gập một ngón là số 8, gập hai ngón là số 12',
               hands='Hai bàn tay gập sáu ngón, với các số 4, 8, 12, 16, 20 và một dấu hỏi', awake='Các cô gà thức hết cả, đi lại khắp chuồng', home='Năm nhóm thìa trên bàn, mỗi nhóm bốn cái'),
}


def draw(lang, t, num):
    # 1: be quiet
    s = Sheet(700, 360)
    inside(s, 270, NIGHT, FLOOR)
    window(s, 70, 54)
    s.add(guest('pim', 330, 336, 1.95, 1, -74))
    s.add('<path d="M324 176 L376 204 L357 172" fill="none" stroke="#8d8266" stroke-width="21" stroke-linejoin="round" stroke-linecap="round"/><path d="M324 176 L376 204 L357 172" fill="none" stroke="#f4ecd8" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>')
    s.add(f'<path d="M352 166 L349 132" stroke="{INK}" stroke-width="12.5" stroke-linecap="round"/><path d="M352 168 L349 132" stroke="{kit.SKIN}" stroke-width="8.5" stroke-linecap="round"/><circle cx="353" cy="168" r="11" fill="{kit.SKIN}"/>')
    x, y = hand('pim', 330, 336, 1.95, 1, -74)
    s.add(lantern(x, y - 6, 1.15), kit.person('alice', 486, 338, 1.6, -1, -70), kit.person('oliver', 592, 338, 1.6, -1, -70))
    s.save('01', lang, t['psst'])

    # 2: six perches
    s = Sheet(700, 400)
    inside(s, 356, NIGHT, FLOOR)
    flock(s, BARS)
    s.save('02', lang, t['six'])

    # 3: Alice, one finger for each perch
    s = Sheet(700, 360)
    inside(s, 334, NIGHT, FLOOR)
    flock(s, [(LEFT, y) for y in (98, 196, 294)])
    for y, n in zip((74, 172, 270), ALICE, strict=False):
        bubble(s, 342, y, n, 32, width=78)
    s.add(fingers(540, 316, 1.95, 3))
    s.save('03', lang, t['three'])

    # 4: Oliver, a number before the first finger
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#dbe7ea')
    for i, x in enumerate((112, 340, 568)):
        s.add(fingers(x, 276, 1.35, i))
        bubble(s, x + 2, 48, OLIVER[i], 36, RED if i == 0 else INK, width=96)
    for x in (232, 460):
        s.arrow(x - 20, 180, x + 16, 180, DARK, 4)
    s.save('04', lang, t['oliver'])

    # 5: the sixth finger
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#dbe7ea')
    k = 2.4
    for x, closed, left, numbers in ((190, 5, False, ALICE[:5]), (520, 1, True, ['?'])):
        s.add(fingers(x, 336, k, closed, left))
        for i, n in enumerate(numbers):
            a, b = finger_top(x, 336, i, k, left, True)
            if i == 4:
                a, b = x + 118, 272
            if n == '?':
                a, b = a + 22, b - 2
            s.text(round(a, 1), round(b - 10, 1), n, RED, size=30, bold=True)
    s.save('05', lang, t['hands'])

    # 6: nobody sleeps any more
    s = Sheet(700, 400)
    inside(s, 250, '#a98e70', '#c4ab6c')
    for x, y in ((LEFT, 112), (RIGHT, 112), (LEFT, 206), (RIGHT, 206)):
        perch(s, x, x + 3 * 64, y)
    spots = [(70, 108, 1), (262, 108, -1), (410, 108, 1), (500, 108, -1), (590, 108, 1), (118, 202, -1), (200, 202, 1), (436, 202, 1), (588, 202, -1)]
    spots += [(50 + 85 * i, 306 + 9 * (i % 2), 1 if i % 3 else -1) for i in range(8)] + [(88 + 87 * i, 384 - 7 * (i % 2), -1 if i % 3 else 1) for i in range(7)]
    assert len(spots) == PERCHES * EACH == 24
    for i, (x, y, look) in enumerate(spots):
        s.add(hen(x, y, .68, look, COLOURS[i % 6]))
    s.save('06', lang, t['awake'])

    # 7: now you
    s = Sheet(700, 230)
    cloth(s)
    for g in range(HOME):
        x = 78 + 136 * g
        s.add(f'<rect x="{x - 56}" y="34" width="112" height="162" rx="12" fill="#c98f4e" opacity=".28"/>')
        for i in range(EACH):
            s.add(spoon(x - 39 + 26 * i, 116, 1.3, 90))
    s.save('07', lang, t['home'])


both(draw, TEXT)
