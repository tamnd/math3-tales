"""The pictures of S1 5.5: a letter that says only 2 + 5 = 7, and the stories that fit it.

Each picture takes its crabs, ducks and spoons from the numbers of the letter, and the asserts say which story fits.
"""
import runpy
from pathlib import Path

import kit
from landing import DARK, INK, WOOD, bucket, duck, guest, harbour, waves
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
crab, bottle, letter, spoon = (A[n] for n in 'crab bottle letter spoon'.split())

TWO, FIVE, SEVEN = 2, 5, 7
assert TWO + FIVE == SEVEN
FRONT, BACK, REPLY = f'{TWO} + {FIVE} = {SEVEN}', f'{SEVEN} = {TWO} + {FIVE}', '3 + 1 = 4'
STONE = [(118, 176), (206, 170)]                                        # the crabs on the stone
SAND = [(352, 214), (452, 166), (470, 268), (566, 218), (640, 284)]      # the crabs in the sand
SWIM = [(450, 124), (566, 148)]
GRASS = [(210, 268), (316, 248), (400, 300), (508, 270), (616, 288)]
assert len(STONE) == len(SWIM) == TWO and len(SAND) == len(GRASS) == FIVE
MANY = [(330, 210), (424, 164), (432, 262), (526, 212), (622, 168), (624, 268)]
assert len(MANY) == 6 and len(STONE) + len(MANY) != SEVEN               # the story that does not fit
CREW = ['ebba', 'alice', 'oliver'] + ['euclid']
assert len(CREW) == 3 + 1 == 4


BONES = '<path d="M-26 0 H14 M-16 -8 V8 M-6 -10 V10 M4 -11 V11 M-26 0 L-38 -10 M-26 0 L-38 9"/>'                # the fish that was in the bucket


def beach(s, water=70):
    s.rect(0, 0, s.w, s.h, '#f0dcae')
    s.path(f'M-8 -8 H{s.w + 8} V{water} q-44 18 -88 0 t-88 0 t-88 0 t-88 0 t-88 0 t-88 0 t-88 0 t-88 0 t-88 0 Z', fill='#9dcbd8', stroke='#ffffff', width=4)
    for x, y in ((40, 250), (300, 120), (390, 110), (560, 130), (250, 300), (90, 300), (540, 320), (680, 200)):
        s.dot(x, y, '#d6bd86', 2.6)


def stone(s, x, y, k=1.0):
    """A flat grey stone; two crabs have room on it. (x, y) is the middle of its base."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2"><path d="M-112 0 Q-122 -44 -76 -58 Q-6 -78 66 -64 Q118 -46 108 0 Q0 16 -112 0 Z" fill="#a7adb0"/><path d="M-70 -20 q24 -8 46 2 M24 -12 q20 -6 36 2" fill="none" stroke="#7d868a"/></g>')


def tracks(s, x, y):
    """The way of a crab that has just come from the right."""
    s.line(x + 44, y - 4, x + 74, y - 2, '#c2a566', 4, '2 9')


TEXT = {
    'en': dict(net='Ebba stands on the landing with a net and a green bottle in it, and below lies the letter: 2 + 5 = 7', crabs='Two crabs sit on a stone, and five more crabs walk over the sand towards them',
               ducks='Two ducks swim on the water, and five ducks sit in the grass', many='Two crabs sit on the stone and six walk over the sand, and the letter 2 + 5 = 7 lies beside them',
               back='The back of the letter says 7 = 2 + 5. Over the 7 are seven crabs. Over the 2 and the 5 the same crabs are drawn again: two on a stone and five in the sand',
               catch='Professor Abel has a bottle on his line, and the letter in it says 3 + 1 = 4. Beside his bucket lie the bones of a fish, and the cat looks away', bed='Three spoons lie in a row under a small blanket, two more come from the right, and beside them lies a paper with 3 + 2 = 5'),
    'vi': dict(net='Bác Ebba đứng trên cầu tàu, trong lưới có một cái chai xanh, phía dưới là lá thư: 2 + 5 = 7', crabs='Hai con cua ngồi trên hòn đá, năm con cua nữa đang đi trên cát tới',
               ducks='Hai con vịt bơi dưới nước, năm con vịt ngồi trên cỏ', many='Hai con cua ngồi trên hòn đá, sáu con cua nữa ở trên cát, bên cạnh là lá thư 2 + 5 = 7',
               back='Mặt sau lá thư ghi 7 = 2 + 5. Phía trên số 7 có bảy con cua. Phía trên số 2 và số 5 vẽ lại đàn cua ấy: hai con ngồi trên đá, năm con trên cát',
               catch='Giáo sư Abel câu được một cái chai, lá thư trong chai ghi 3 + 1 = 4. Cạnh xô có một bộ xương cá, chú mèo nhìn đi chỗ khác', bed='Ba cái thìa nằm thành hàng dưới tấm chăn nhỏ, hai cái nữa đi từ bên phải tới, bên cạnh là tờ giấy ghi 3 + 2 = 5'),
}


def draw(lang, t, num):
    # 1: the catch
    s = Sheet(700, 430)
    harbour(s)
    s.path('M352 104 Q398 90 442 108 Q452 150 436 170 H360 Q344 140 352 104 Z', fill='#f3e6c4', stroke='#8a6238', width=2, opacity=.6)
    s.add(bottle(384, 160, .42, 28))
    s.path('M352 120 Q398 108 444 124 M350 140 Q398 130 446 144 M370 102 V170 M394 98 V170 M418 100 V170', stroke='#8a6238', width=1.4, opacity=0)
    s.add(guest('ebba', 318, 172, .82, 1, -24), kit.person('oliver', 500, 172, .82, -1, 5), kit.person('alice', 232, 172, .82, 1, 5), kit.cat(566, 172, .8, '#26241f', -1))
    waves(s, ((60, 240), (600, 236), (40, 350), (620, 360), (300, 226)))
    letter(s, 150, 262, 400, 132, FRONT, 76)
    s.save('01', lang, t['net'])

    # 2: crabs
    s = Sheet(700, 330)
    beach(s)
    stone(s, 162, 210)
    for x, y in STONE:
        s.add(crab(x, y))
    for x, y in SAND:
        tracks(s, x, y)
        s.add(crab(x, y))
    s.save('02', lang, t['crabs'])

    # 3: ducks
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#9dcbd8')
    waves(s, ((60, 40), (240, 30), (420, 52), (620, 60), (330, 92), (130, 84)))
    s.path('M0 176 Q160 132 340 176 T700 182 V330 H0 Z', fill='#bcd6a0', stroke='#8fb573', width=3)
    for x, y in ((60, 220), (150, 306), (440, 214), (300, 318), (560, 318), (660, 226)):
        s.path(f'M{x} {y} l-5 -14 M{x + 5} {y} l1 -17 M{x + 10} {y} l7 -13', stroke='#6f9a57', width=2.6, opacity=0)
    for x, y in SWIM:
        s.add(duck(x, y, 1, -1))
        s.path(f'M{x - 50} {y - 2} q13 -8 25 0 t25 0 t25 0 t25 0', stroke='#fff', width=3.4, opacity=0, extra='stroke-linecap="round"')
    for i, (x, y) in enumerate(GRASS):
        s.add(duck(x, y, 1, 1 if i % 2 else -1))
    s.add(kit.person('alice', 78, 300, 1.25, 1, -20))
    s.save('03', lang, t['ducks'])

    # 4: too many
    s = Sheet(700, 400)
    beach(s)
    stone(s, 162, 210)
    for x, y in STONE:
        s.add(crab(x, y))
    for x, y in MANY:
        s.add(crab(x, y))
    letter(s, 214, 306, 272, 76, FRONT, 48)
    s.save('04', lang, t['many'])

    # 5: the back
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f0dcae')
    heap = [(44 + 56 * i, 84) for i in range(4)] + [(72 + 56 * i, 142) for i in range(3)]
    five = [(536 + 56 * i, 84) for i in range(3)] + [(564 + 56 * i, 142) for i in range(2)]
    assert len(heap) == TWO + len(five) == SEVEN
    for x, y in heap + five:
        s.add(crab(x, y, .66))
    stone(s, 415, 142, .72)
    for x in (383, 447):
        s.add(crab(x, 112, .66))
    letter(s, 20, 182, 660, 122)
    for x, sign in ((128, SEVEN), (284, '='), (415, TWO), (504, '+'), (592, FIVE)):
        s.text(x, 269, str(sign), size=76, bold=True)
    s.save('05', lang, t['back'])

    # 6: the professor's catch
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fdeccb')
    s.dot(620, 60, '#f6b65c', 34)
    s.rect(0, 170, 700, 190, '#9dcbd8')
    waves(s, ((470, 210), (590, 236), (560, 290), (630, 330), (440, 336)), 2.6)
    s.rect(0, 272, 400, 20, WOOD)
    s.line(0, 272, 400, 272, DARK, 2.5)
    for x in (40, 160, 280, 384):
        s.rect(x - 8, 292, 16, 68, DARK)
    s.add(kit.person('abel', 330, 272, 1.35, 1, 12))
    s.line(394, 128, 520, 50, DARK, 5)
    s.line(520, 50, 520, 92, INK, 1.4)
    s.add(bottle(520, 182, .7), bucket(232, 272), kit.cat(70, 272, 1.35, '#26241f', -1))
    s.add(f'<g transform="translate(160 260)" stroke="{INK}" stroke-width="7" stroke-linecap="round" fill="none">{BONES}</g><g transform="translate(160 260)" stroke="#fffdf7" stroke-width="3.6" stroke-linecap="round" fill="none">{BONES}</g>',
          f'<g transform="translate(160 260)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M14 -11 Q34 -10 38 2 Q30 11 14 10 Z" fill="#fffdf7"/><circle cx="25" cy="-2" r="2" fill="{INK}"/></g>')
    for x, y in ((508, 196), (524, 208), (534, 194)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="4.4" fill="#e9f6fa"/>')
    letter(s, 428, 256, 250, 80, REPLY, 50)
    s.save('06', lang, t['catch'])

    # 7: now you
    s = Sheet(700, 390)
    A['table'](s)
    asleep, awake = [(160, 170), (222, 170), (284, 170)], [(462, 206, -62), (566, 250, -48)]
    assert (len(asleep), len(awake)) == (3, 2)
    s.rect(122, 128, 202, 176, '#fffdf7', DARK, 2, r=10)
    for x, y in asleep:
        s.add(spoon(x, y, .95, 90))
    A['cloth'](s, 114, 200, 218, 112, '#3f78b5')
    for x, y, turn in awake:
        s.add(spoon(x, y, .95, turn + 90))
    letter(s, 400, 62, 210, 66, '3 + 2 = 5', 42)
    s.save('07', lang, t['bed'])


both(draw, TEXT)
