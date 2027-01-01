"""The pictures of Seventeen Cups or Thirty-two?: loose cups, trays of four, and a tube through which one sees nothing."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, GOLD, INK, ROOMS, RUST, STONE, bubble, tag, tube
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import at, cook, cup, note, sitter, slate, table, tray, visitor  # noqa: E402

LOOSE, TRAYS, EACH = 5, 3, 4
GUESTS = LOOSE + TRAYS * EACH
SENT = (LOOSE + TRAYS) * EACH
assert (GUESTS, SENT, SENT - GUESTS) == (17, 32, 15)
LINE = f'{LOOSE} + {TRAYS} × {EACH}'

TEXT = {
    'en': dict(tube='The lighthouse cut open. At the top Alice stands before the horn of a brass tube. The tube goes down past the stairs, and at the bottom Tibor the cook listens at the other horn.',
               guests='The lamp room. Four visitors sit on each of three benches, and behind them five visitors stand at the railing before the window.',
               sent='Tibor stands beside eight trays on the floor, and on each tray there are four cups.',
               eight='Five loose cups and three trays with four cups each. Above them stands 5 + 3 = 8 and a question mark.',
               line='The line 5 + 3 × 4. Under the 5 stand five loose cups, and under 3 × 4 stand three trays with four cups each. Below stands 5 plus an empty box.',
               end='Tibor listens at the tube in his kitchen. On his slate a tray is drawn under 3 × 4. The tube says: Seventeen!',
               home='The line 2 + 4 × 3. Under it lie two loose beans and four empty saucers.', steps='1000 steps', say='Seventeen!'),
    'vi': dict(tube='Ngọn hải đăng bổ dọc. Trên đỉnh, Alice đứng trước miệng loa của ống đồng. Ống chạy xuống theo cầu thang, ở dưới cùng bác Tibor đang ghé tai nghe.',
               guests='Phòng đèn. Ba chiếc ghế dài, mỗi ghế có bốn người khách ngồi, còn năm người khách đứng ở lan can phía sau, trước cửa sổ.',
               sent='Bác Tibor đứng cạnh tám chiếc khay đặt dưới sàn, mỗi khay có bốn cái chén.',
               eight='Năm cái chén rời và ba chiếc khay, mỗi khay bốn chén. Phía trên ghi 5 + 3 = 8 và một dấu hỏi.',
               line='Dòng 5 + 3 × 4. Dưới số 5 là năm cái chén rời, dưới 3 × 4 là ba chiếc khay, mỗi khay bốn chén. Bên dưới ghi 5 cộng một ô trống.',
               end='Bác Tibor nghe ống nói trong bếp. Trên bảng đen của bác, dưới 3 × 4 có vẽ một chiếc khay. Ống nói vọng xuống: Mười bảy!',
               home='Dòng 2 + 4 × 3. Phía dưới là hai hạt đậu để rời và bốn chiếc đĩa nhỏ còn trống.', steps='1000 bậc', say='Mười bảy!'),
}


def two_ends(lang, t):
    s = Sheet(700, 470)
    s.rect(90, 6, 520, 458, '#fff', INK, 2.6)
    s.rect(100, 12, 500, 160, ROOMS[1000], DARK, 1.6)
    s.rect(100, 180, 500, 112, STONE, DARK, 1.6)
    s.rect(100, 300, 500, 158, ROOMS[0], DARK, 1.6)
    s.rect(440, 30, 120, 80, '#9dcbd8', DARK, 5)
    for i in range(14):                                                     # a piece of the stairs between the two rooms
        s.rect(220 + i * 24, 284 - i * 7, 26, 8 + i * 7, CREAM, DARK, 1.2)
    tag(s, 320, 246, t['steps'], -20, -34, 19)
    tube(s, [(262, 76), (150, 76), (150, 356), (262, 356)], .95)
    s.add(kit.person('alice', 362, 170, 1.15, -1, 35))
    s.add(cook(350, 456, .76, -1, 30))
    table(s, 500, 400, 150, 56)
    s.add(cup(460, 400), cup(500, 400), cup(540, 400))
    s.save('01', lang, t['tube'])


def lamp_room(lang, t):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, ROOMS[1000])
    s.rect(50, 14, 600, 96, '#dff0f4', DARK, 5)
    s.rect(53, 66, 594, 42, '#9dcbd8')
    for x in (200, 350, 500):
        s.line(x, 14, x, 110, DARK, 5)
    for i in range(LOOSE):
        s.add(visitor(150 + i * 100, 148, i, 1.0, 1 if i % 2 else -1))
    s.rect(60, 118, 580, 8, GOLD, DARK, 1.6)
    for x in range(70, 640, 20):
        s.line(x, 126, x, 162, DARK, 2.4)
    s.rect(0, 162, 700, 198, '#dcbb8c', DARK, 2)
    for b in range(TRAYS):
        x = 122 + b * 228
        for side in (-1, 1):                                                # the bench, and then the people who sit on it
            s.rect(x + side * 92 - 6, 290, 12, 40, '#b98a55', DARK, 2)
        s.rect(x - 106, 282, 212, 15, '#b98a55', DARK, 2, r=4)
        for i in range(EACH):
            s.add(sitter(x + (i - 1.5) * 47, 286, LOOSE + b * EACH + i, 1.02, 1 if (i + b) % 2 else -1))
    s.save('02', lang, t['guests'])


def eight_trays(lang, t):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, ROOMS[1000])
    s.rect(0, 110, 700, 290, '#dcbb8c', DARK, 2)
    s.add(cook(78, 372, 1.35, 1, -10))
    for i in range(SENT // EACH):
        s.add(tray(292 + (i % 2) * 236, 156 + (i // 2) * 72, EACH, 1.1))
    s.save('03', lang, t['sent'])


def eight_of_what(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.text(350, 62, f'{LOOSE} + {TRAYS} = {LOOSE + TRAYS}', size=42, bold=True)
    s.add(at(494, 50, 1, f'<circle r="27" fill="#ffe08a"/><text y="13" text-anchor="middle" font-size="38" font-weight="700" fill="{INK}" stroke="none">?</text>'))
    for i in range(LOOSE):
        s.add(cup(66 + (i % 3) * 66 + (33 if i > 2 else 0), 172 + (i // 3) * 74, 1.5))
    for i in range(TRAYS):
        s.add(tray(486, 146 + i * 76, EACH, 1.45))
    s.line(282, 96, 282, 310, '#b9a176', 2.5, '7 7')
    s.save('04', lang, t['eight'])


def one_amount(lang, t):
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#fbf3e2')
    s.text(118, 64, f'{LOOSE}', size=48, bold=True)
    s.text(236, 64, '+', size=48, bold=True)
    s.text(484, 64, f'{TRAYS} × {EACH}', size=48, bold=True)
    s.path('M340 82 L352 98 H616 L628 82', stroke=RUST, width=5)            # the tray under 3 x 4
    for i in range(LOOSE):
        s.add(cup(62 + (i % 3) * 56 + (28 if i > 2 else 0), 186 + (i // 3) * 66, 1.35))
    for i in range(TRAYS):
        s.add(tray(484, 158 + i * 60, EACH, 1.3))
    s.arrow(118, 276, 118, 326, INK, 3)
    s.arrow(484, 294, 484, 326, INK, 3)
    s.text(118, 384, f'{LOOSE}', size=48, bold=True)
    s.text(236, 384, '+', size=48, bold=True)
    s.rect(440, 338, 88, 62, '#fff', RUST, 4, r=8)
    s.save('05', lang, t['line'])


def next_call(lang, t):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, ROOMS[0])
    s.rect(0, 306, 700, 44, '#dcbb8c', DARK, 2)
    slate(s, 46, 74, 240, 124, (LINE,), 42)
    s.path('M151 158 L158 170 H244 L251 158', stroke='#ffd65c', width=4)
    tube(s, [(560, 0), (560, 150), (500, 150)], 1.0)
    s.add(cook(388, 336, 1.3, 1, 18))
    bubble(s, 470, 212, 200, 62, (478, 176), (t['say'],), 28)
    s.save('06', lang, t['end'])


def beans(lang, t):
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#eef3ee')
    note(s, 350, 52, 270, 72, '2 + 4 × 3', 46)
    bean = '<path d="M-15 1 C-16 -9 -6 -11 0 -8 C6 -11 16 -9 15 1 C14 10 5 10 0 8 C-6 11 -14 9 -15 1 Z" fill="#a5522c"/><path d="M-8 -3 q3 -3 6 -2" fill="none" stroke="#fff"/>'
    for i in range(2):
        s.add(at(62, 166 + i * 62, 1.25, bean, 20 - i * 50))
    for i in range(4):
        x = 190 + i * 136
        s.add(at(x, 200, 1, '<circle r="62" fill="#fff"/><circle r="45" fill="none" stroke="#9fb7c4"/>'))
    s.save('07', lang, t['home'])


def draw(lang, t, num):
    for picture in (two_ends, lamp_room, eight_trays, eight_of_what, one_amount, next_call, beans):
        picture(lang, t)


both(draw, TEXT)
