"""The pictures of S3 11.5. Seven eggs, doubled (red string), and 6 more (blue string, on top): 20."""
import runpy
from pathlib import Path

import kit
from market import DARK, GOLD, INK, brace, cloth, hall, label, strip, table
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
RED, BLUE, calm, parcel, rufus, scissors, sheet = (P[n] for n in 'RED BLUE calm parcel rufus scissors sheet'.split())
guest = P['guest']
EGGS, MORE, WRONG = 7, 6, 4
TWO = EGGS * 2
WHOLE = TWO + MORE
NOTE, OTHER = '#f7dc8f', '#9fc6e0'
TEXT = {
    'en': dict(t1='A parcel with a red string and a blue string over it, and Rufus beside it. The label says: Think of the number of eggs. Double the number (red string). Add 6 (blue string). That is 20. Find the number, then open.',
               t2='Oliver pulls at the red string of the parcel. The blue string lies over the red one.',
               t3='The parcel has only the red string now. The blue string lies beside it with a label plus 6. A card says 14.',
               t4='A strip of 20: a part of 7, a part of 6 and another part of 7. Scissors cut it in its middle, and the middle lies in the part of 6.',
               t5='Two rows. The first begins with 7 and the second with 4. In each row a red string with the word double leads to a question mark, and a blue string with plus 6 leads to a second question mark.',
               t6='An open box with straw and seven painted eggs: Mina, Rufus, Nora, Pim, Quin, the goose with her blue ribbon, and a black cat.',
               t7='Rufus comes in at the door. Alice, Oliver and Mina look at him. On the counter stands the open parcel, and from under its straw hangs the label COME AGAIN.',
               t8='Above: a bare foot, a foot with a sock, and a foot with a sock and a shoe. Below: three cards, two empty ones and 24. A red string with the word double leads to the second card, and a blue string with plus 6 leads to the third.',
               note=('Think of the number of eggs.', 'Double the number.', 'Then add 6.', 'That is 20.', 'Find the number, then open.'),
               double='double', again='COME AGAIN'),
    'vi': dict(t1='Gói hàng buộc dây đỏ, bên trên là dây xanh dương, chú Rufus đứng cạnh. Nhãn ghi: Lấy số trứng trong gói. Gấp đôi số ấy lên (dây đỏ). Rồi thêm 6 (dây xanh dương). Được 20. Tìm ra rồi hãy mở.',
               t2='Oliver kéo sợi dây đỏ của gói hàng. Dây xanh dương nằm đè lên dây đỏ.',
               t3='Gói hàng chỉ còn dây đỏ. Dây xanh dương nằm bên cạnh, kèm nhãn cộng 6. Một tấm thẻ ghi 14.',
               t4='Một dải giấy dài 20: một phần 7, một khúc 6 rồi một phần 7 nữa. Cái kéo cắt ở chính giữa dải, chỗ ấy nằm trong khúc 6.',
               t5='Hai hàng. Hàng thứ nhất bắt đầu bằng số 7, hàng thứ hai bằng số 4. Ở mỗi hàng, dây đỏ ghi gấp đôi dẫn đến một dấu hỏi, rồi dây xanh dương ghi cộng 6 dẫn đến dấu hỏi thứ hai.',
               t6='Một cái hộp mở nắp, lót rơm, có bảy quả trứng được vẽ: bà Mina, chú Rufus, cô Nora, ông Pim, bác Quin, cô ngỗng đeo nơ xanh dương và một con mèo đen.',
               t7='Chú Rufus bước vào cửa. Alice, Oliver và bà Mina nhìn chú. Trên quầy là gói hàng đã mở, dưới lớp rơm thò ra cái nhãn NHỚ QUAY LẠI NHÉ.',
               t8='Bên trên: bàn chân trần, bàn chân đi tất, rồi bàn chân đi tất và đi giày. Bên dưới: ba tấm thẻ, hai tấm để trống và một tấm ghi 24. Dây đỏ ghi gấp đôi dẫn đến tấm thứ hai, dây xanh dương ghi cộng 6 dẫn đến tấm thứ ba.',
               note=('Lấy số trứng trong gói.', 'Gấp đôi số ấy lên.', 'Rồi thêm 6.', 'Được 20.', 'Tìm ra rồi hãy mở.'),
               double='gấp đôi', again='NHỚ QUAY LẠI NHÉ'),
}


def bow(x, y, colour, k=1.0):
    """The bow of a string, about 64 wide times k, with its knot at (x, y)."""
    loops = 'M0 0 C-30 -30 -40 2 0 0 C40 2 30 -30 0 0'
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" fill="none"><path d="{loops}" stroke="{INK}" stroke-width="8"/><path d="{loops} M0 0 l-13 17 M0 0 l13 17" stroke="{colour}" stroke-width="5"/>'
            f'<circle r="6.5" fill="{colour}" stroke="{INK}" stroke-width="1.8"/></g>')


def cord(s, d, colour):
    """A loose string along the path d."""
    s.path(d, stroke=INK, width=9, opacity=0)
    s.path(d, stroke=colour, width=6, opacity=0)


def card(s, x, y, words, w=92, h=72):
    s.rect(x - w / 2, y - h / 2, w, h, '#fffdf4', DARK, 2.4, r=6)
    if words != '':
        s.text(x, y + 15, words, size=42, bold=True)


def way(s, y, cards, t, xs=(96, 350, 604)):
    """Three cards in a row. The red string leads from the first to the second, and the blue one to the third."""
    for a, b, colour, words in ((xs[0], xs[1], RED, t['double']), (xs[1], xs[2], BLUE, f'+ {MORE}')):
        cord(s, f'M{a + 46} {y} H{b - 62}', colour)
        s.path(f'M{b - 68} {y - 12} L{b - 50} {y} L{b - 68} {y + 12} Z', fill=colour, stroke=INK, width=1.8)
        s.add(bow((a + b) / 2, y, colour, .9))
        s.text((a + b) / 2, y - 34, words, size=26, bold=True)
    for x, words in zip(xs, cards, strict=True):
        card(s, x, y, words)


def painted(x, y, who, k=2.4):
    """A painted egg, 65 x 84 at k = 2.4, with its middle at (x, y)."""
    shape = 'M0 -17.5 C8 -17.5 13.5 -4 13.5 4 C13.5 12 8 17.5 0 17.5 C-8 17.5 -13.5 12 -13.5 4 C-13.5 -4 -8 -17.5 0 -17.5 Z'
    fill = dict(nora='#a86f4a', goose='#ffffff', cat='#26241f', mina='#e6b68c', rufus='#eabf98').get(who, kit.SKIN)
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">'
    if who == 'cat':
        g += f'<path d="M-10 -9 L-10 -22 L-3 -15 Z M10 -9 L10 -22 L3 -15 Z" fill="{fill}" stroke="{INK}" stroke-width="1"/>'
    if who == 'mina':
        g += '<circle cy="-18" r="5" fill="#b9b4ad" stroke="#7d7870" stroke-width=".8"/>'
    g += f'<path d="{shape}" fill="{fill}" stroke="{INK}" stroke-width="1.1"/>'
    eye, mouth = INK, INK
    if who == 'cat':
        eye, mouth = '#f2d36b', '#f6efe0'
        g += f'<path d="M-4 3 L-15 1 M-4 5 L-15 7 M4 3 L15 1 M4 5 L15 7" stroke="{mouth}" stroke-width=".7"/><path d="M-1.6 2 h3.2 L0 4 Z" fill="#e58f8f"/>'
    if who == 'mina':
        g += f'<path d="M-12 -4 C-10 -15 -4 -17.5 0 -17.5 C4 -17.5 10 -15 12 -4 C6 -6 3 -10 0 -12 C-3 -10 -6 -6 -12 -4 Z" fill="#b9b4ad" stroke="#7d7870" stroke-width=".8"/><circle cx="12" cy="7" r="1.8" fill="{GOLD}" stroke="{INK}" stroke-width=".5"/>'
    if who == 'rufus':
        g += f'<path d="M-11.5 -5 C-9 -15 -4 -17.5 0 -17.5 C4 -17.5 9 -15 11.5 -5 Z" fill="#d23b2c" stroke="{INK}" stroke-width=".9"/><path d="M-5 -5.400 H14" stroke="#a82a1e" stroke-width="2.600"/><path d="M-7 7 Q0 2.500 7 7 Q0 10 -7 7 Z" fill="#8a4a22"/>'
    if who == 'nora':
        g += ''.join(f'<circle cx="{u}" cy="{v}" r="4" fill="#2a2120"/>' for u, v in ((-9, -8), (-5, -14), (1, -16), (6, -13), (9, -8)))
        g += f'<path d="M-13 -9 L10 -17" stroke="{INK}" stroke-width="3"/><path d="M-13 -9 L8 -16.300" stroke="{GOLD}" stroke-width="2"/>'
    if who == 'pim':
        g += ('<path d="M-12.500 -2 C-16 -12 -6 -20 0 -17 C7 -20 16 -12 12.500 -2 C8 -8 4 -10 0 -10 C-4 -10 -8 -8 -12.500 -2 Z" fill="#fbf9f2" stroke="#a9a394" stroke-width=".8"/>'
              '<path d="M-6 -15 L-13 -22 M2 -16 L4 -25 M8 -13 L15 -19" stroke="#d2a92f" stroke-width="1.600"/><path d="M-8 9 Q-4 5 0 7 Q4 5 8 9 Q4 10.500 0 9 Q-4 10.500 -8 9 Z" fill="#fbf9f2" stroke="#a9a394" stroke-width=".7"/>')
    if who == 'quin':
        g += ('<path d="M-12 -2 C-11 -15 -4 -17.500 0 -17.500 C4 -17.500 11 -15 12 -2 C7 -5 4 -8 0 -8 C-4 -8 -7 -5 -12 -2 Z" fill="#a5522c"/>'
              f'<path d="M-11 -7 C-8 -16 -4 -17.500 0 -17.500 C4 -17.500 8 -16 11 -7 Q0 -12 -11 -7 Z" fill="#f3e6c4" stroke="#8d6f26" stroke-width=".8"/><path d="M-5 -13 h.1 M1 -14.500 h.1 M6 -12 h.1" stroke="{RED}" stroke-width="2"/>')
    if who == 'goose':
        g += f'<path d="M-4 3 L0 1 L4 3 L0 8 Z" fill="#e58a2e" stroke="{INK}" stroke-width=".7"/><path d="M-11.500 11 Q0 16 11.500 11" stroke="{BLUE}" stroke-width="3" fill="none"/>'
    g += f'<circle cx="-4.500" cy="-1" r="1.400" fill="{eye}"/><circle cx="4.500" cy="-1" r="1.400" fill="{eye}"/>'
    if who in ('mina', 'nora', 'quin'):
        g += f'<path d="M-3 7 q3 2 6 0" fill="none" stroke="{INK}" stroke-width="1"/>'
    return g + '</g>'


def straw(x1, x2, y1, y2):
    """A bed of straw: short yellow lines, always the same ones."""
    lines = ''
    for i in range(90):
        x, y = x1 + (i * 67) % (x2 - x1 - 34), y1 + 8 + (i * 41) % (y2 - y1 - 16)
        lines += f'M{x} {y} l{30 - i % 3 * 4} {(i * 7) % 17 - 8} '
    return f'<path d="{lines}" stroke="#c99a2c" stroke-width="2.400" fill="none" stroke-linecap="round"/>'


def foot(x, y, on):
    """A leg and its foot from the side, 124 wide; the sole is at y and the heel near x - 36. on: 0 bare, 1 a sock, 2 a sock and a shoe."""
    g = f'<g transform="translate({x} {y})" stroke-linejoin="round" stroke-linecap="round" stroke-width="2.6">'
    g += f'<path d="M-30 -150 V-34 C-42 -18 -40 0 -24 0 H56 C72 -2 70 -22 54 -28 C34 -34 14 -40 12 -58 V-150 Z" fill="{kit.SKIN}" stroke="{INK}"/>'
    if on == 0:
        g += f'<path d="M44 -6 h.1 M54 -18 q8 2 8 8" fill="none" stroke="{INK}" stroke-width="2"/>'
    if on:
        g += f'<path d="M-32 -116 V-34 C-44 -18 -42 1 -24 1 H56 C74 -1 72 -24 54 -30 C34 -36 16 -42 14 -58 V-116 Z" fill="#f3ecd9" stroke="{INK}"/>' + ''.join(f'<path d="M-31 {v} H13" stroke="{RED}" stroke-width="7" stroke-linecap="butt"/>' for v in (-104, -88, -72))
    if on == 2:
        g += f'<path d="M-36 -46 C-48 -20 -46 4 -42 6 H76 C84 -20 66 -30 46 -34 C32 -38 22 -46 18 -56 C4 -44 -20 -42 -36 -46 Z" fill="{BLUE}" stroke="{INK}"/><path d="M-42 6 H76" stroke="{INK}" stroke-width="8"/><path d="M26 -46 l-10 10 M38 -38 l-10 10 M50 -32 l-9 10" stroke="#fff" stroke-width="4"/>'
    return g + '</g>'


def draw(lang, t, num):
    s = Sheet(700, 410)
    hall(s, 290)
    s.add(calm(rufus(66, 392, 1.5, 1, -40)))
    table(s, 405, 372, 560, 96)
    s.add(parcel(238, 204, .96))
    sheet(s, 366, 78, 318, 198, t['note'], size=22, gap=35)
    for i, colour in ((1, RED), (2, BLUE)):
        s.add(bow(650, 78 + 14 + 22 + i * 35 - 4, colour, .6))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 400)
    hall(s, 290)
    s.add(calm(kit.person('oliver', 118, 388, 2.3, 1, 12)))
    table(s, 450, 372, 470, 84)
    s.add(parcel(478, 184, 1.36))
    cord(s, 'M418 151 C370 118 300 160 216 186', RED)
    s.add(f'<circle cx="210" cy="188" r="11" fill="{kit.SKIN}"/>')
    s.save('02', lang, t['t2'])

    s = Sheet(700, 300)
    cloth(s)
    s.add(parcel(190, 150, 1.3, ('red',)))
    cord(s, 'M392 250 C420 190 470 268 510 228 C556 182 590 270 632 226 C652 204 640 176 610 186', BLUE)
    label(s, 404, 252, f'+ {MORE}', size=28)
    card(s, 500, 104, TWO, 130, 96)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 300)
    cloth(s)
    u, x = 30, 50
    brace(s, x, x + WHOLE * u, 82, WHOLE, size=28)
    strip(s, x, 94, [EGGS, MORE, EGGS], u, 60, [EGGS, '', EGGS], [NOTE, OTHER, NOTE])
    for i in range(1, MORE):
        s.line(x + (EGGS + i) * u, 96, x + (EGGS + i) * u, 152, INK, 1.2, '3 5')
    middle = x + WHOLE / 2 * u
    assert EGGS < WHOLE / 2 < EGGS + MORE
    s.line(middle, 88, middle, 162, RED, 5)
    s.add(scissors(middle, 176, 1.15))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 320)
    cloth(s)
    way(s, 100, (EGGS, '?', '?'), t)
    way(s, 240, (WRONG, '?', '?'), t)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 360)
    cloth(s)
    s.rect(60, 30, 580, 300, '#b98a52', DARK, 3, r=10)
    s.rect(84, 52, 532, 256, '#f0d68a', DARK, 2, r=6)
    s.add(straw(88, 612, 54, 306))
    for who, a, b in (('mina', 150, 122), ('rufus', 284, 118), ('nora', 418, 122), ('pim', 552, 120), ('quin', 216, 242), ('goose', 350, 242), ('cat', 484, 244)):
        s.add(painted(a, b, who))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 410)
    hall(s, 290)
    s.rect(496, 54, 204, 238, '#d8b27a', '#70451d', 3)
    for x in range(530, 700, 34):
        s.line(x, 56, x, 290, '#b98a52', 2)
    s.rect(560, 78, 124, 214, '#e9f3f3', '#70451d', 9)
    s.path('M560 78 L520 96 V318 L560 292 Z', fill='#b9814a', stroke='#70451d', width=3)
    s.add(f'<circle cx="532" cy="210" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>')
    for who, x, y, k in (('oliver', 210, 336, 1.75), ('alice', 316, 336, 1.75)):
        s.add(kit.person(who, x, y, k, 1, 40 if who == 'alice' else -62))
    table(s, 262, 360, 330, 96)
    for i, who in enumerate(('mina', 'rufus', 'pim', 'cat')):
        s.add(painted(196 + 44 * i, 206, who, 1.5))
    s.rect(138, 212, 248, 52, '#b98a52', DARK, 2.6, r=3)
    s.rect(146, 216, 232, 36, '#fffdf4', INK, 2.2, r=4)
    s.text(262, 243, t['again'], size=22, bold=True)
    s.path(''.join(f'M{x} {208 + x * 7 % 9} l{22 - x % 3 * 5} {x * 5 % 13 - 4} ' for x in range(142, 366, 7)), stroke='#c99a2c', width=2.6, opacity=0)
    s.add(guest('mina', 62, 390, 1.55, 1, 10))
    s.add(rufus(606, 384, 1.5, -1, 42))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 400)
    cloth(s)
    for i, x in enumerate((96, 350, 604)):
        s.add(foot(x - 14, 200, i))
    way(s, 316, ('', '', 24), t)
    s.save('08', lang, t['t8'])


if __name__ == '__main__':
    both(draw, TEXT)
